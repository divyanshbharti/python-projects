import random


def main():
    print("Dice Rolling Simulator")
    while True:
        input("Press Enter to roll the dice...")
        print(f"You rolled: {random.randint(1, 6)}")
        if input("Roll again? (y/n): ").lower().strip() != "y":
            break


if __name__ == "__main__":
    main()
