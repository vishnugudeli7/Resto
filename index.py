# 92R Restaurant Menu

print("Welcome to 92R Restaurant")
print("1. Veg")
print("2. Non-Veg")
print("3. Sea Food")

menu_type = int(input("Select Menu Type: "))

if menu_type == 1:
    print("\nVeg Menu")
    print("1. Gobi Manchuriya")
    print("2. Veg Biryani")
    print("3. Veg Pulav")

    item = int(input("Select Item: "))

    if item == 1:
        print("You selected Gobi Manchuriya")
    elif item == 2:
        print("You selected Veg Biryani")
    elif item == 3:
        print("You selected Veg Pulav")
    else:
        print("Invalid Item")

    print("Please wait 5 minutes.")

elif menu_type == 2:
    print("\nNon-Veg Menu")
    print("1. Chicken Biryani")
    print("2. Mutton Biryani")
    print("3. Chicken Pulav")

    item = int(input("Select Item: "))

    if item == 1:
        print("You selected Chicken Biryani")
    elif item == 2:
        print("You selected Mutton Biryani")
    elif item == 3:
        print("You selected Chicken Pulav")
    else:
        print("Invalid Item")

    print("Please wait 10 minutes.")

elif menu_type == 3:
    print("\nSea Food Menu")
    print("1. Fish Fry")
    print("2. Prawns Biryani")
    print("3. Crab Curry")

    item = int(input("Select Item: "))

    if item == 1:
        print("You selected Fish Fry")
    elif item == 2:
        print("You selected Prawns Biryani")
    elif item == 3:
        print("You selected Crab Curry")
    else:
        print("Invalid Item")

    print("Please wait 15 minutes.")

else:
    print("Invalid Menu Selection")