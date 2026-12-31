class BankAccount:
    bank_name = " Python National Bank"

    def __init__(self,account_number, holder_name, balance = 0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance
        self.transaction = []

    def deposit(self, amount):
        if amount <=0:
            print("Ammount must be positive.") 
            return
        self.balance += amount
        self.transaction.append(f"Deposited ₹{amount}") 

        print("Deposti successfull") 

    def withdraw(self, amount):
        if amount<=0:
            print("Amount must be positive. ")
            return
        if amount> self.balance:
            print("Insufficient balance. ")
            return
        self.balance -= amount
        self.transactions.append(
            f"Withdrawn ₹{amount}")

    def get_balance(self,):
        return self.balance
    
    def display_account(self):

        print("\n------ ACCOUNT DETAILS ------")
        print(f"Bank: {self.bank_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Holder: {self.holder_name}")
        print(f"Balance: ₹{self.balance:.2f}")    

    def show_transaction(self):
        if not self.transactions:
            print("No transactions available.")
        else:
            for transaction in self.transactions:
                print(transaction)    