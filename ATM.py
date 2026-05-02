import sys

class ATM:
    def __init__(self):
        self.balance = 0.0
        self.transactions = []

    def display_balance(self):
        print(f"\nYour current balance is: ₹{self.balance:.2f}")

    def deposit(self):
        try:
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                self.balance += amount
                self.transactions.append(f"Deposited ₹{amount:.2f}")
                print("Deposit successful!")
            else:
                print("Invalid amount.")
        except ValueError:
            print("Please enter a valid number.")

    def withdraw(self):
        try:
            amount = float(input("Enter amount to withdraw: "))
            if 0 < amount <= self.balance:
                self.balance -= amount
                self.transactions.append(f"Withdrew ₹{amount:.2f}")
                print("Withdrawal successful!")
            else:
                print("Insufficient balance or invalid amount.")
        except ValueError:
            print("Please enter a valid number.")

    def statement(self):
        print("\nTransaction Statement:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for t in self.transactions:
                print("-", t)


def main():
    atm = ATM()
    while True:
        print("\n===== ATM Menu =====")
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            atm.display_balance()
        elif choice == "2":
            atm.deposit()
        elif choice == "3":
            atm.withdraw()
        elif choice == "4":
            atm.statement()
        elif choice == "5":
            print("Thank you for using the ATM. Goodbye!")
            sys.exit()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()