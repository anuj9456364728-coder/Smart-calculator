
print("==============================")
print("       SMART CALCULATOR")
print("==============================")

while True:

    print("\nSelect an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Percentage")
    print("6. Square")
    print("7. Square Root")
    print("8. Power")
    print("9. Exit")

    choice = input("\nEnter your choice (1-9): ")

    if choice == "9":
        print("Thank you for using Smart Calculator!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        print("Invalid choice! Please try again.")
        continue

    try:
        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", a + b)

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", a - b)

        elif choice == "3":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", a * b)

        elif choice == "4":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if b == 0:
                print("Error! Cannot divide by zero.")
            else:
                print("Result =", a / b)

        elif choice == "5":
            a = float(input("Enter the number: "))
            b = float(input("Enter percentage: "))
            print("Result =", (a * b) / 100)

        elif choice == "6":
            a = float(input("Enter the number: "))
            print("Square =", a ** 2)

        elif choice == "7":
            a = float(input("Enter the number: "))

            if a < 0:
                print("Error! Negative number not allowed.")
            else:
                print("Square Root =", a ** 0.5)

        elif choice == "8":
            a = float(input("Enter base number: "))
            b = float(input("Enter power: "))
            print("Result =", a ** b)

    except ValueError:
        print("Invalid input! Please enter numbers only.")
