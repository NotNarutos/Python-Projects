def calculate(first, operator, second):
    if operator == "+":
        return first + second
    elif operator == "-":
        return first - second
    elif operator == "*":
        return first * second
    elif operator == "/":
        if second == 0:
            return "Cannot divide by zero."
        return first / second
    elif operator == "//":
        if second == 0:
            return "Cannot divide by zero."
        return first // second
    elif operator == "%":
        if second == 0:
            return "Cannot divide by zero."
        return first % second
    elif operator == "**":
        return first ** second
    else:
        return "Invalid operator."


def main():
    print("=== Simple Calculator ===")
    print("Operators: +  -  *  /  //  %  **")

    while True:
        try:
            first = float(input("First number: "))
            operator = input("Operator: ").strip()
            second = float(input("Second number: "))
            print("Result:", calculate(first, operator, second))
        except ValueError:
            print("Please enter valid numbers.")

        again = input("Calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
