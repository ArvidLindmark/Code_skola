bag = []
run = True


while run == True:
    print( " \n [V] Contents in the bag\n [S] Save in bag\n [F] Search in bag\n [R] Remove from bag\n [Q] Quit program\n")
    choice = input("Choose one: \n")

    if choice.lower() == "v":
        print(bag)

    elif choice.lower() == "s":
        new_things = input("Put a thing i the bag: ")
        bag.append(new_things)

    elif choice.lower() == "f":
        search = input("Search in the bag: ")

        for item in bag:
            if item == search:
                print("Item was found")

    elif choice.lower() == "r":
        remove = input("Choose an item to remove: ")

        for item in bag:
            if item == remove:
                print(f"Item {item} was removed")
                bag.remove(item)

    elif choice.lower() == "q":
        break 

    else:
        pass
