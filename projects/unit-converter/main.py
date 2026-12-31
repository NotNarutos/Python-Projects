def main():
    while True:
        print("\n=== Unit Converter ===")
        print("1. Kilometres to miles\n2. Miles to kilometres")
        print("3. Kilograms to pounds\n4. Pounds to kilograms")
        print("5. Celsius to Fahrenheit\n6. Fahrenheit to Celsius\n7. Exit")
        choice = input("Choose a conversion: ").strip()

        if choice == "7":
            print("Goodbye!")
            break

        try:
            value = float(input("Enter the value: "))
        except ValueError:
            print("Please enter a number.")
            continue

        if choice == "1":
            result = value * 0.621371
            unit = "miles"
        elif choice == "2":
            result = value / 0.621371
            unit = "kilometres"
        elif choice == "3":
            result = value * 2.20462
            unit = "pounds"
        elif choice == "4":
            result = value / 2.20462
            unit = "kilograms"
        elif choice == "5":
            result = (value * 9 / 5) + 32
            unit = "degrees Fahrenheit"
        elif choice == "6":
            result = (value - 32) * 5 / 9
            unit = "degrees Celsius"
        else:
            print("Choose a number from 1 to 7.")
            continue

        print("Result:", round(result, 2), unit)


if __name__ == "__main__":
    main()
