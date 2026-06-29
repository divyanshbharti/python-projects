import random


WORDS = ["python", "computer", "program", "hangman", "keyboard", "developer"]


def main():
    word = random.choice(WORDS)
    guessed_letters = set()
    attempts = 6

    print("Hangman Game")
    while attempts > 0:
        display = " ".join(letter if letter in guessed_letters else "_" for letter in word)
        print(f"\nWord: {display}")
        print(f"Attempts left: {attempts}")

        if all(letter in guessed_letters for letter in word):
            print("You won!")
            return

        guess = input("Guess a letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Enter one alphabet letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)
        if guess not in word:
            attempts -= 1
            print("Wrong guess.")

    print(f"You lost. The word was '{word}'.")


if __name__ == "__main__":
    main()
