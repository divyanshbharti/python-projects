import random


CHOICES = ["rock", "paper", "scissors"]


def winner(player, computer):
    if player == computer:
        return "tie"
    winning_pairs = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }
    return "player" if winning_pairs[player] == computer else "computer"


def main():
    print("Rock Paper Scissors")
    while True:
        player = input("Choose rock, paper, scissors or q to quit: ").lower().strip()
        if player == "q":
            break
        if player not in CHOICES:
            print("Invalid choice.")
            continue

        computer = random.choice(CHOICES)
        result = winner(player, computer)
        print(f"Computer chose: {computer}")

        if result == "tie":
            print("It's a tie.")
        elif result == "player":
            print("You win!")
        else:
            print("Computer wins.")


if __name__ == "__main__":
    main()
