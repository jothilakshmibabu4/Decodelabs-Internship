def calculator():
    while True:
        print("\n--- INTERACTIVE CALCULATOR ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. KM to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "7":
            print("Thank you!")
            break

        if choice in ["1", "2", "3", "4"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                print("Result:", a + b)
            elif choice == "2":
                print("Result:", a - b)
            elif choice == "3":
                print("Result:", a * b)
            elif choice == "4":
                if b != 0:
                    print("Result:", a / b)
                else:
                    print("Cannot divide by zero!")

        elif choice == "5":
            km = float(input("Enter kilometers: "))
            miles = km * 0.621371
            print("Miles:", miles)

        elif choice == "6":
            celsius = float(input("Enter Celsius: "))
            fahrenheit = (celsius * 9/5) + 32
            print("Fahrenheit:", fahrenheit)

        else:
            print("Invalid choice! Try again.")

calculator()