def calculate(a, b, operator):
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    raise ValueError("Unsupported operator.")


def main():
    print("Python Calculator")
    while True:
        try:
            first = float(input("Enter first number: "))
            operator = input("Choose operator (+, -, *, /): ").strip()
            second = float(input("Enter second number: "))
            print("Result:", calculate(first, second, operator))
        except ValueError as error:
            print(error)
        except ZeroDivisionError as error:
            print(error)

        if input("Calculate again? (y/n): ").lower() != "y":
            break


if __name__ == "__main__":
    main()
