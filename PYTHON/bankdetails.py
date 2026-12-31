#Bank Account
class Bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amount):
        self.balance-=amount
    def __str__(self):
        return f"Account holder: {self.name}, Balance: {self.balance}"

name=input("Enter your name: ")
balance=int(input("Enter your initial balance: "))
account=Bank(name,balance)
print(account)
account.deposit(1000)
print(account)
account.withdraw(500)
print(account)