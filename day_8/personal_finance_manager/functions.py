
from datetime import datetime

INCOME_CATEGORIES = [
    "salary",
    "business",
    "freelance",
    "investment",
    "other"
]

EXPENSE_CATEGORIES = [
    "food",
    "travel",
    "shopping",
    "education",
    "bills",
    "entertainment",
    "health",
    "other"
]


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: ₹"))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            return round(amount, 2)

        except ValueError:
            print("Please enter a valid number.")


def get_category(transaction_type):
    if transaction_type == "income":
        categories = INCOME_CATEGORIES
    else:
        categories = EXPENSE_CATEGORIES

    print("\nAvailable Categories:")

    for category in categories:
        print("-", category)

    while True:
        category = input("Enter category: ").strip().lower()

        if category in categories:
            return category

        print("Invalid category. Please try again.")


def get_date():
    while True:
        date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()

        if date == "":
            return datetime.now().strftime("%Y-%m-%d")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date

        except ValueError:
            print("Invalid date format.")


def format_money(amount):
    return f"₹{amount:,.2f}"
