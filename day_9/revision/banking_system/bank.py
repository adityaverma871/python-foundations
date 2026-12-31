from bank_account import BankAccount


class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, holder_name, balance=0):
        if account_number in self.accounts:
            print("Account already exists.")
            return

        if balance < 0:
            print("Initial balance cannot be negative.")
            return

        account = BankAccount(
            account_number,
            holder_name,
            balance
        )

        self.accounts[account_number] = account
        print("Account created successfully.")

    def find_account(self, account_number):
        return self.accounts.get(account_number)