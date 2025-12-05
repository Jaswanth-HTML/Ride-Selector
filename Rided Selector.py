print("Select your ride: ")
print("1. Bike")
print("2. Car")

choice = int(input("Enter choice number: "))

if (choice == 1):
    print("What type of bike do you want: ")
    print("1. Scooty\n")
    print("2. Scooter\n")

    choice2 = int(input("Enter choice number: "))

    if (choice2 == 1):
        print("You have selected scooty")
    else:
        print("You have selected scooter")
elif (choice == 2):
    print("What type of car do you want: ")
    print("1. Sedan")
    print("2. XUV")

    choice3 = int(input("Enter choice number: "))

    if (choice3 == 1):
        print("You have selected Sedan")
    else:
        print("You have selected XUV")
else:
    print("There is only choice 1 and 2 :(")