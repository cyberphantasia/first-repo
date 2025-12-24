import os
import random

run = True
menu = True
play = False
rules = False
key = False
fight = False
safe = True
buy = False
speak = False
boss = False

HP = 10
HPMAX = HP
ATK = 3
pot = 1
elix = 0
gold = 0
x = 0
y = 0
# x 0       x 1         x 2          x 3       x 4        x 5         x 6
tilemap = [
    ["plains", "plains", "forest", "hills", "hills", "mountain", "cave"],  # y 0
    ["forest", "forest", "forest", "forest", "hills", "hills", "mountain"],  # y 1
    ["forest", "plains", "forest", "plains", "forest", "hills", "hills"],  # y 2
    ["forest", "plains", "shop", "town", "keep", "plains", "hills"],  # y 3
    ["forest", "plains", "plains", "plains", "hills", "hills", "mountain"]  # y 4
]

y_len = len(tilemap) - 1
x_len = len(tilemap[0]) - 1

biome = {
    "plains": {
        "name": "PLAINS",
        "enemy": True},
    "forest": {
        "name": "FOREST",
        "enemy": True},
    "hills": {
        "name": "HILLS",
        "enemy": True},
    "mountain": {
        "name": "MOUNTAIN",
        "enemy": True},
    "cave": {
        "name": "CAVE",
        "enemy": False},
    "shop": {
        "name": "SHOP",
        "enemy": False},
    "town": {
        "name": "TOWN",
        "enemy": False},
    "keep": {
        "name": "KEEP",
        "enemy": False}
}

enemy_list = ["Rascal", "Brute", "Beast"]

monsters = {
    "Rascal": {
        "life": 5,
        "dmg": 1,
        "cash": 6
    },
    "Brute": {
        "life": 15,
        "dmg": 2,
        "cash": 18
    },
    "Beast": {
        "life": 10,
        "dmg": 1,
        "cash": 12
    },
    "Demon": {
        "life": 50,
        "dmg": 4,
        "cash": 64
    }
}

current_tile = tilemap[y][x]
tile_name = biome[current_tile]["name"]
enemy_tile = biome[current_tile]["enemy"]


def draw():
    print("XxX ----------------------------- XxX")


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def save():
    list = [
        name,
        str(HP),
        str(ATK),
        str(pot),
        str(elix),
        str(gold),
        str(x),
        str(y),
        str(key)
    ]

    f = open("load.txt", "w")

    for item in list:
        f.write(item + "\n")
    f.close()


def heal(amount):
    global HP
    if HP + amount < HPMAX:
        HP += amount
    else:
        HP = HPMAX
    print(name, "'s HP refilled to ", str(HP), "!")


def battle():
    global fight, play, run, HP, pot, elix, gold, boss

    if not boss:
        enemy = random.choice(enemy_list)
    else:
        enemy = "Demon"
    life = monsters[enemy]["life"]
    lifemax = life
    dmg = monsters[enemy]["dmg"]
    cash = monsters[enemy]["cash"]

    while fight:
        clear()
        draw()
        print("Defeat the ", enemy, "!")
        draw()
        print(enemy, " HP: ", str(life), "/", str(lifemax))
        print(name, "HP: ", str(HP), "/", str(HPMAX))
        print("POTIONS: ", str(pot))
        print("ELIXIR: ", str(elix))
        draw()
        print("1 - ATTACK")
        if pot > 0:
            print("2 - USE POTION (6HP)")
        if elix > 0:
            print("3 - USE ELIXIR (10HP)")
        draw()

        choice = input("# ")

        if choice == "1":
            life -= ATK
            print(name, " hit ", enemy, " for ", str(ATK), " damage.")
            if life > 0:
                HP -= dmg
                print(enemy, " hit ", name, " for ", str(dmg), " damage.")
            input("> ")
        elif choice == "2":
            if pot > 0:
                pot -= 1
                heal(6)
                HP -= dmg
                print(enemy, " hit ", name, " for ", str(dmg), " damage.")
                input("> ")
            else:
                print("No potions!")
                input("> ")

        elif choice == "3":
            if elix > 0:
                elix -= 1
                heal(10)
                HP -= dmg
                print(enemy, " hit ", name, " for ", str(dmg), " damage.")
                input("> ")
            else:
                print("No elixir!")
                input("> ")

        if HP <= 0:
            print(enemy, " defeated ", name, "...")
            draw()
            fight = False
            play = False
            run = False
            print("GAME OVER")
            input("> ")

        if life <= 0:
            print(name, " defeated the ", enemy, "!")
            draw()
            fight = False
            gold += cash
            print(name, " found ", str(cash), " gold!")
            if random.randint(0, 100) < 30:
                pot += 1
                print(name, " found a potion!")
            if enemy == "Demon":
                draw()
                print("Congratulations, you finished the game!")
                boss = False
                play = False
                run = False
            input("> ")
            clear()


def shop():
    global buy, gold, pot, elix, ATK

    while buy:
        clear()
        draw()
        print("Welcome to the shop!")
        draw()
        print("GOLD: ", str(gold))
        print("POTIONS: ", str(pot))
        print("ELIXIRS: ", str(elix))
        print("ATK: ", str(ATK))
        draw()
        print("1 - BUY POTION - 5 GOLD")
        print("2 - BUY ELIXIR - 10 GOLD")
        print("3 - UPGRADE WEAPON(+2 ATK) - 10 GOLD")
        print("4 - EXIT")
        draw()

        choice = input("# ")

        if choice == "1":
            if gold >= 5:
                pot += 1
                gold -= 5
                print("Purchased a potion.")
            else:
                print("Not enough GOLD.")
            input("> ")
        elif choice == "2":
            if gold >= 10:
                elix += 1
                gold -= 10
                print("Purchased an elixir.")
            else:
                print("Not enough GOLD.")
            input("> ")
        elif choice == "3":
            if gold >= 10:
                ATK += 2
                gold -= 10
                print("Upgraded weapon.")
            else:
                print("Not enough GOLD.")
            input("> ")
        elif choice == "4":
            buy = False


def baron():
    global speak, key

    while speak:
        clear()
        draw()
        print("Greetings, ", name, ".")
        if ATK < 10:
            print("You're not strong enough to fight the demon yet. Keep training and come back later.")
            key = False
        else:
            print("You are strong enough to face the demon now. Take this key to the CAVE, but be careful.")
            key = True

        draw()
        print("1 - LEAVE")
        draw()

        choice = input("# ")

        if choice == "1":
            speak = False


def bossfight():
    global boss, key, fight

    while boss:
        clear()
        draw()
        print("Here is the demon's cave. What will you do?")
        draw()
        if key:
            print("1 - USE KEY")
        print("2 - RETREAT")
        draw()

        choice = input("# ")

        if choice == "1":
            if key:
                fight = True
                battle()
        if choice == "2":
            boss = False


while run:
    while menu:
        draw()
        print("1. NEW GAME")
        print("2. LOAD GAME")
        print("3. RULES")
        print("4. QUIT GAME")
        draw()

        if rules:
            print("Beat the game!")
            rules = False
            choice = ""
            input("# ")
        else:
            choice = input("# ")

        if choice == "1":
            name = input("What is your name, adventurer? ")
            menu = False
            play = True
        if choice == "2":
            try:
                f = open("load.txt", "r")
                load_list = f.readlines()
                if len(load_list) == 9:
                    name = load_list[0][:-1]
                    HP = int(load_list[1][:-1])
                    ATK = int(load_list[2][:-1])
                    pot = int(load_list[3][:-1])
                    elix = int(load_list[4][:-1])
                    gold = int(load_list[5][:-1])
                    x = int(load_list[6][:-1])
                    y = int(load_list[7][:-1])
                    key = bool(load_list[8][:-1])
                    print("Welcome back, ", name + ".")
                    input("> ")
                    menu = False
                    play = True
                else:
                    print("Corrupt save file.")
                    input("> ")
            except OSError:
                print("No loadable save file.")
                input("> ")
        if choice == "3":
            rules = True
        if choice == "4":
            quit()

    while play:
        clear()

        if not safe:
            if biome[tilemap[y][x]]["enemy"]:
                if random.randint(0, 100) <= 30:
                    fight = True
                    battle()

        if play:
            draw()
            print("LOCATION: " + biome[tilemap[y][x]]["name"])
            draw()
            print("NAME: ", name)
            print("HP: ", str(HP), "/", str(HPMAX))
            print("ATK: ", str(ATK), " ")
            print("POTIONS: ", str(pot), " ")
            print("ELIXIRS: ", str(elix), " ")
            print("GOLD: ", str(gold))
            draw()

            draw()
            print("0 - SAVE & QUIT")
            if y > 0:
                print("1 - NORTH")
            if x < x_len:
                print("2 - EAST")
            if y < y_len:
                print("3 - SOUTH")
            if x > 0:
                print("4 - WEST")
            if pot > 0:
                print("5 - USE POTION(6HP)")
            if elix > 0:
                print("6 - USE ELIXIR(10HP)")
            if tilemap[y][x] == "shop" or tilemap[y][x] == "keep" or tilemap[y][x] == "cave":
                print("7 - ENTER")
            draw()

            dest = input("> ")

            if dest == "0":
                play = False
                menu = True
                save()
            elif dest == "1":
                if y > 0:
                    clear()
                    y -= 1
                    safe = False
            elif dest == "2":
                if x < x_len:
                    clear()
                    x += 1
                    safe = False
            elif dest == "3":
                if y < y_len:
                    clear()
                    y += 1
                    safe = False
            elif dest == "4":
                clear()
                if x > 0:
                    x -= 1
                    safe = False
            elif dest == "5":
                if pot > 0:
                    pot -= 1
                    heal(6)
                else:
                    print("No potions!")
                input("> ")
                safe = True
            elif dest == "6":
                if elix > 0:
                    elix -= 1
                    heal(10)
                else:
                    print("No elixir!")
                input("> ")
                safe = True
            elif dest == "7":
                if tilemap[y][x] == "shop":
                    buy = True
                    shop()
                if tilemap[y][x] == "keep":
                    speak = True
                    baron()
                if tilemap[y][x] == "cave":
                    boss = True
                    bossfight()
            else:
                safe = True