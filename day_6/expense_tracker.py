import json
from pathlib import Path

FILE_PATH = Path("expenses.json")


def load_expenses():

    if FILE_PATH.exists():

        try:

            with open(FILE_PATH, "r", encoding="utf-8") as file:
                return json.load(file)

        except json.JSONDecodeError:

            print("Expense file is corrupted. Starting with empty records.")

    return []


def save_expenses(expenses):

    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):

    category = input("Enter category: ").strip()

    try:

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be positive.")
            return

    except ValueError:

        print("Enter a valid amount.")
        return

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("Expense saved successfully.")


def view_expenses(expenses):

    if not expenses:
        print("No expenses available.")
        return

    for expense in expenses:

        print(
            f"{expense['category']}: "
            f"₹{expense['amount']:.2f}"
        )


def calculate_total(expenses):

    total = sum(expense["amount"] for expense in expenses)

    print(f"Total expenses: ₹{total:.2f}")


def main():

    expenses = load_expenses()

    while True:

        print("\n------ EXPENSE TRACKER ------")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            add_expense(expenses)

        elif choice == "2":

            view_expenses(expenses)

        elif choice == "3":

            calculate_total(expenses)

        elif choice == "4":

            print("Exiting Expense Tracker.")
            break

        else:

            print("Invalid choice.")


if __name__ == "__main__":
    main()