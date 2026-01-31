# Bank Account OOP Program

class BankAccount:
    def __init__(self, holder_name, account_number, balance):
        self.holder_name = holder_name
        self.account_number = account_number
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited ₹{amount}. Balance: ₹{self.__balance}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn ₹{amount}. Balance: ₹{self.__balance}")
        else:
            print("Insufficient balance")


class SavingsAccount(BankAccount):
    def __init__(self, holder_name, account_number, balance, interest_rate):
        super().__init__(holder_name, account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        self.deposit(interest)


# Object creation
acc1 = BankAccount("Rahul", "ACC101", 3000)
acc2 = SavingsAccount("Anita", "ACC202", 5000, 5)

# Operations
acc1.deposit(1000)
acc1.withdraw(500)

acc2.deposit(2000)
acc2.add_interest()
