class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    def display_balance(self):
        print("Account Holder:", self.owner)
        print("Balance:", self.__balance)


account = BankAccount("Marwa", 10000)
account.deposit(2000)
account.withdraw(3000)
account.display_balance()