class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Deposited Rs.{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print("Insufficient balance.")
            return
        self.balance -= amount
        print(f"Withdrawn Rs.{amount:.2f}")

    def show_balance(self):
        print(f"{self.owner}'s balance: Rs.{self.balance:.2f}")


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Please enter a valid number.")
        return 0


def main():
    print("Python Banking System")
    name = input("Enter account holder name: ").strip() or "Customer"
    account = BankAccount(name)

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Check Balance\n4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            account.deposit(read_amount("Enter deposit amount: Rs."))
        elif choice == "2":
            account.withdraw(read_amount("Enter withdrawal amount: Rs."))
        elif choice == "3":
            account.show_balance()
        elif choice == "4":
            print("Thank you for banking with us.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
