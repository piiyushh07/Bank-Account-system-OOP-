import re

class Account:
    def __init__(self, account_number, balance):
        if not re.fullmatch(r"\d{10}", account_number):
            print("Invalid Account Number")
            exit()

        self.account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Amount Deposited Successfully")

    def get_balance(self):
        return self.__balance

    def _set_balance(self, amount):
        self.__balance = amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")


class SavingsAccount(Account):
    def withdraw(self, amount):
        if amount > 10000:
            print("Savings Account: Maximum withdrawal is ₹10000")
        else:
            super().withdraw(amount)


class CurrentAccount(Account):
    def withdraw(self, amount):
        if amount <= self.get_balance() + 5000:
            self._set_balance(self.get_balance() - amount)
            print("Withdrawal Successful (Overdraft Allowed)")
        else:
            print("Overdraft Limit Exceeded")


acc_no = input("Enter 10-digit Account Number: ")

print("\n1. Savings Account")
print("2. Current Account")

choice = input("Enter Choice: ")

balance = float(input("Enter Initial Balance: "))

if choice == "1":
    account = SavingsAccount(acc_no, balance)
elif choice == "2":
    account = CurrentAccount(acc_no, balance)
else:
    print("Invalid Choice")
    exit()

while True:
    print("\n===== Bank Menu =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    ch = input("Enter Choice: ")

    if ch == "1":
        amount = float(input("Enter Amount: "))
        account.deposit(amount)

    elif ch == "2":
        amount = float(input("Enter Amount: "))
        account.withdraw(amount)

    elif ch == "3":
        print("Current Balance: ₹", account.get_balance())

    elif ch == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
