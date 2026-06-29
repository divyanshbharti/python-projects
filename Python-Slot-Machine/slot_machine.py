import random


SYMBOLS = ["Cherry", "Lemon", "Bell", "Star", "Seven"]


def spin():
    return [random.choice(SYMBOLS) for _ in range(3)]


def main():
    balance = 100
    print("Python Slot Machine")

    while balance > 0:
        print(f"\nBalance: Rs.{balance}")
        command = input("Press Enter to spin or type q to quit: ").lower().strip()
        if command == "q":
            break

        balance -= 10
        result = spin()
        print(" | ".join(result))

        if result[0] == result[1] == result[2]:
            print("Jackpot! You won Rs.100")
            balance += 100
        elif len(set(result)) == 2:
            print("Nice! You won Rs.20")
            balance += 20
        else:
            print("No win this time.")

    print(f"Game over. Final balance: Rs.{balance}")


if __name__ == "__main__":
    main()
