import math


def main():
    print("Geometry Calculator")
    while True:
        print("\n1. Area of Circle\n2. Area of Rectangle\n3. Area of Triangle\n4. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                radius = float(input("Radius: "))
                print(f"Area: {math.pi * radius ** 2:.2f}")
            elif choice == "2":
                length = float(input("Length: "))
                width = float(input("Width: "))
                print(f"Area: {length * width:.2f}")
            elif choice == "3":
                base = float(input("Base: "))
                height = float(input("Height: "))
                print(f"Area: {0.5 * base * height:.2f}")
            elif choice == "4":
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Enter valid numeric values.")


if __name__ == "__main__":
    main()
