class BankAccount:

    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transactions.append(
            f"Deposited ₹{amount}"
        )
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.__balance:
            print("Insufficient balance.")
            return
        self.__balance -= amount
        self.transactions.append(
            f"Withdrawn ₹{amount}"
        )
        print("Withdrawal successful.")

    def get_balance(self):
        return self.__balance

    def display_account(self):
        print("\n------ ACCOUNT DETAILS ------")
        print(f"Account Number: {self.account_number}")
        print(f"Holder Name: {self.holder_name}")
        print(f"Balance: ₹{self.__balance:.2f}")

    def show_transactions(self):
        print("\n------ TRANSACTION HISTORY ------")
        if not self.transactions:
            print("No transactions available.")
        else:
            for transaction in self.transactions:
                print(transaction)