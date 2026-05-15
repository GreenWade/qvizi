import random
import math

rooms = ["forest", "cave", "river", "tower", "treasure_room"]
items = [["map"], ["sword"], ["coin"], ["key"], []]

current_room = "forest"
inventory = []

score = 0
energy = 100
moves = 0

print("Treasure Hunt")

while True:

    if energy <= 0:
        print("წააგე თამაში")
        break

    print("ახლა ხარ:", current_room)

    room_index = 0
    for i in range(len(rooms)):
        if rooms[i] == current_room:
            room_index = i

    if len(items[room_index]) > 0:
        print("ნივთები:")
        for i in items[room_index]:
            print(i)

    action = input("move / take / inventory / status / quit: ")

    if action == "move":

        room = input("სად გინდა წასვლა?: ")

        if room in rooms:

            if room == "treasure_room":

                if "key" in inventory:
                    current_room = room
                    print("გილოცავთ თქვენ მოიგეთ თამაში")
                    break
                else:
                    print("გჭირდება key")
            else:
                current_room = room

            lose = random.randint(5, 15)
            energy = energy - lose

            moves += 1

            if moves % 3 == 0:
                bonus = math.ceil(score / 10)
                energy += bonus

        else:
            print("არ არსებობს")

    elif action == "take":

        if len(items[room_index]) == 0:
            print("აქ არაფერია")

        else:
            item = items[room_index][0]

            inventory.append(item)
            items[room_index].remove(item)

            if item == "key":
                score += 10

            elif item == "map":
                score += 8

            elif item == "sword":
                score += 7

            elif item == "coin":
                score += 5

            print(item, "აიღე")

    elif action == "inventory":

        print("--- Inventory ---")
        for x in inventory:
            print(x)

    elif action == "status":
        print("--- სტატუსის გვერდი ---")
        print("ოთახი: {}".format(current_room))
        print("ქულა: {}".format(score))
        print("ენერგია: {}".format(energy))
        print("ინვენტარი: {} ნივთი".format(len(inventory)))

    elif action == "quit":
        print("თამაში დასრულდა")
        break

    else:
        print("არასწორია")