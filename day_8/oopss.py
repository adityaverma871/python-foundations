#with function
balance = 10000

def deposit(amount):
    global balance
    balance += amount
def withdraw(amount):
    global balance
    balance -= amount

#with oops
class BankAccount:
    def __init__(self,balance):
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount


