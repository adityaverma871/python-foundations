
import json
from pathlib import Path

from functions import format_money


class FinanceManager:

    def __init__(self, filename="transactions.json"):

        self.filename = Path(__file__).parent / filename

        self.transactions = []

        self.load_data()

    # Load saved transactions

    def load_data(self):

        try:
            with open(self.filename, "r") as file:
                self.transactions = json.load(file)

            if not isinstance(self.transactions, list):
                self.transactions = []

        except (FileNotFoundError, json.JSONDecodeError):
            self.transactions = []

    # Save transactions permanently

    def save_data(self):

        with open(self.filename, "w") as file:
            json.dump(self.transactions, file, indent=4)

    # Add income or expense

    def add_transaction(self, transaction_type, amount, category, description, date):

        transaction = {
            "id": len(self.transactions) + 1,
            "type": transaction_type,
            "amount": amount,
            "category": category,
            "description": description,
            "date": date
        }

        self.transactions.append(transaction)

        self.save_data()

        print("\nTransaction added successfully!")

    # Calculate total income

    def get_total_income(self):

        total = 0

        for transaction in self.transactions:

            if transaction["type"] == "income":
                total += transaction["amount"]

        return total

    # Calculate total expenses

    def get_total_expenses(self):

        total = 0

        for transaction in self.transactions:

            if transaction["type"] == "expense":
                total += transaction["amount"]

        return total

    # Calculate current balance

    def get_balance(self):

        return self.get_total_income() - self.get_total_expenses()

    # Display financial summary

    def show_summary(self):

        income = self.get_total_income()
        expenses = self.get_total_expenses()
        balance = self.get_balance()

        print("\n========== FINANCIAL SUMMARY ==========")

        print("Total Income:", format_money(income))
        print("Total Expenses:", format_money(expenses))
        print("Current Balance:", format_money(balance))

        print("======================================")

    # Display transaction history

    def show_transactions(self, transactions=None):

        if transactions is None:
            transactions = self.transactions

        if not transactions:
            print("\nNo transactions found.")
            return

        print("\n========== TRANSACTION HISTORY ==========")

        for transaction in transactions:

            print("\nID:", transaction["id"])
            print("Date:", transaction["date"])
            print("Type:", transaction["type"])
            print("Category:", transaction["category"])
            print("Description:", transaction["description"])
            print("Amount:", format_money(transaction["amount"]))

        print("\n========================================")

    # Search transactions by description

    def search_transactions(self, keyword):

        results = []

        for transaction in self.transactions:

            if keyword.lower() in transaction["description"].lower():
                results.append(transaction)

        return results

    # Filter transactions by category

    def filter_by_category(self, category):

        results = []

        for transaction in self.transactions:

            if transaction["category"] == category.lower():
                results.append(transaction)

        return results

    # Filter transactions by type

    def filter_by_type(self, transaction_type):

        results = []

        for transaction in self.transactions:

            if transaction["type"] == transaction_type:
                results.append(transaction)

        return results

    # Filter transactions by date

    def filter_by_date(self, date):

        results = []

        for transaction in self.transactions:

            if transaction["date"] == date:
                results.append(transaction)

        return results
