# Simple RPG Game

player_hp = 100
enemy_hp = 50

print("Welcome to the RPG Game!")

while player_hp > 0 and enemy_hp > 0:

    print("\nYour HP:", player_hp)
    print("Enemy HP:", enemy_hp)

    print("\nChoose an action:")
    print("1. Attack")
    print("2. Heal")

    choice = input("Enter choice: ")

    if choice == "1":
        damage = 10
        enemy_hp = enemy_hp - damage
        print("You attacked the enemy for", damage, "damage!")

    elif choice == "2":
        heal = 15
        player_hp = player_hp + heal

        if player_hp > 100:
            player_hp = 100

        print("You healed for", heal, "HP!")

    else:
        print("Invalid choice!")
        continue

    if enemy_hp > 0:
        enemy_damage = 8
        player_hp = player_hp - enemy_damage
        print("Enemy attacked you for", enemy_damage, "damage!")

if player_hp > 0:
    print("\nYou defeated the enemy!")
else:
    print("\nGame Over!")