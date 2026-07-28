print("----------- Welcome to Simple Calculator ------------")
print()

while True:
    # First number
    num1 = input("Enter first number or the command 'q' to quit: ")
    print("\t")
    if num1.lower() == "q":
        break
    num1 = int(num1)

    # Second number
    num2 = input("Enter second number or the command 'q' to quit: ")
    print("\t")
    if num2.lower() == "q":
        break
    num2 = int(num2)

    # Menu
    print("1) is for addition")
    print("2) is for subtraction")
    print("3) is for multiplication")
    print("4) is for division")
    print("\t")

    # Choice
    choice = input("Enter your choice or the command 'q' to quit: ")
    print("\t")
    if choice.lower() == "q":
        break
    choice = int(choice)
    print("\t")

    # Operations
    if choice == 1:
        result = num1 + num2
        print("Result:", result)
    elif choice == 2:
        result = num1 - num2
        print("Result:", result)
    elif choice == 3:
        result = num1 * num2
        print("Result:", result)
    elif choice == 4:
        if num2 != 0:
            result = num1 / num2
            print("Result:", result)
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Invalid choice!")
        print("\t")

print("------ Thank you for using the Simple Calculator! ------")