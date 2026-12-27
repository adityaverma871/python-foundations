from storage import load_data, save_data


def add_expense():

    expenses = load_data()

    category = input("Enter category: ").strip()

    try:

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be positive.")
            return

    except ValueError:

        print("Invalid amount.")
        return

    expenses.append({
        "category": category,
        "amount": amount
    })

    save_data(expenses)

    print("Expense added.")


def view_expenses():

    expenses = load_data()

    for expense in expenses:

        print(expense)


def show_total():

    expenses = load_data()

    total = sum(expense["amount"] for expense in expenses)

    print(f"Total: ₹{total:.2f}")