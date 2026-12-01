import sqlite3

# DATABASE CONNECTION
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# CREATE TABLES
def create_tables():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        gender TEXT,
        course TEXT,
        contact TEXT
    )
    """)

    conn.commit()

# USER REGISTRATION
def register():

    print("\n=== USER REGISTRATION ===")

    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    print("1. Admin")
    print("2. Staff")

    choice = input("Select Role: ")

    if choice == "1":
        role = "Admin"
    elif choice == "2":
        role = "Staff"
    else:
        print("Invalid Role")
        return

    try:
        cursor.execute(
            "INSERT INTO users(username,password,role) VALUES(?,?,?)",
            (username, password, role)
        )

        conn.commit()

        print("Registration Successful")

    except sqlite3.IntegrityError:
        print("Username already exists")

# USER LOGIN
def login():

    print("\n=== LOGIN ===")

    username = input("Username: ")
    password = input("Password: ")

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()

    if user:
        print("\nLogin Successful")
        return user
    else:
        print("Invalid Credentials")
        return None

# ADD STUDENT
def add_student():

    print("\n=== ADD STUDENT ===")

    name = input("Name: ")

    try:
        age = int(input("Age: "))
    except:
        print("Invalid Age")
        return

    gender = input("Gender: ")
    course = input("Course: ")
    contact = input("Contact: ")

    cursor.execute("""
    INSERT INTO students(name,age,gender,course,contact)
    VALUES(?,?,?,?,?)
    """, (name, age, gender, course, contact))

    conn.commit()

    print("Student Added Successfully")

# VIEW STUDENTS
def view_students():

    print("\n=== STUDENT LIST ===")

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    if not students:
        print("No Records Found")
        return

    print("-" * 70)

    for student in students:
        print(student)

    print("-" * 70)

# UPDATE STUDENT
def update_student():

    student_id = input("Enter Student ID: ")

    cursor.execute(
        "SELECT * FROM students WHERE student_id=?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student Not Found")
        return

    name = input("New Name: ")

    try:
        age = int(input("New Age: "))
    except:
        print("Invalid Age")
        return

    gender = input("New Gender: ")
    course = input("New Course: ")
    contact = input("New Contact: ")

    cursor.execute("""
    UPDATE students
    SET name=?, age=?, gender=?, course=?, contact=?
    WHERE student_id=?
    """,
    (name, age, gender, course, contact, student_id))

    conn.commit()

    print("Student Updated Successfully")

# DELETE STUDENT
def delete_student():

    student_id = input("Enter Student ID: ")

    cursor.execute(
        "SELECT * FROM students WHERE student_id=?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student Not Found")
        return

    cursor.execute(
        "DELETE FROM students WHERE student_id=?",
        (student_id,)
    )

    conn.commit()

    print("Student Deleted Successfully")

# SEARCH STUDENT
def search_student():

    keyword = input("Enter Student Name: ")

    cursor.execute("""
    SELECT * FROM students
    WHERE name LIKE ?
    """, ('%' + keyword + '%',))

    students = cursor.fetchall()

    if not students:
        print("No Student Found")
        return

    for student in students:
        print(student)

# ADMIN MENU
def admin_menu():

    while True:

        print("\n===== ADMIN MENU =====")

        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Logout")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            update_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            search_student()

        elif choice == "6":
            break

        else:
            print("Invalid Choice")

# STAFF MENU
def staff_menu():

    while True:

        print("\n===== STAFF MENU =====")

        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Search Student")
        print("5. Logout")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            update_student()

        elif choice == "4":
            search_student()

        elif choice == "5":
            break

        else:
            print("Invalid Choice")

# MAIN PROGRAM
def main():

    create_tables()

    while True:

        print("\n==========================")
        print(" STUDENT MANAGEMENT SYSTEM ")
        print("==========================")

        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            register()

        elif choice == "2":

            user = login()

            if user:

                role = user[3]

                if role == "Admin":
                    admin_menu()

                elif role == "Staff":
                    staff_menu()

        elif choice == "3":
            print("Thank You")
            break

        else:
            print("Invalid Choice")

# START PROGRAM
main()

conn.close()