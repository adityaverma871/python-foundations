
from finance_manager import FinanceManager
from functions import get_amount, get_category, get_date


manager = FinanceManager()


def add_income():

    print("\n========== ADD INCOME ==========")

    amount = get_amount()

    category = get_category("income")

    description = input("Enter description: ").strip()

    if not description:
        description = category

    date = get_date()

    manager.add_transaction(
        "income",
        amount,
        category,
        description,
        date
    )


def add_expense():

    print("\n========== ADD EXPENSE ==========")

    amount = get_amount()

    category = get_category("expense")

    description = input("Enter description: ").strip()

    if not description:
        description = category

    date = get_date()

    manager.add_transaction(
        "expense",
        amount,
        category,
        description,
        date
    )


def search_transaction():

    keyword = input("\nEnter search keyword: ").strip()

    results = manager.search_transactions(keyword)

    manager.show_transactions(results)


def filter_category():

    category = input("\nEnter category: ").strip().lower()

    results = manager.filter_by_category(category)

    manager.show_transactions(results)


def filter_type():

    print("\n1. Income")
    print("2. Expense")

    choice = input("Choose transaction type: ")

    if choice == "1":
        results = manager.filter_by_type("income")

    elif choice == "2":
        results = manager.filter_by_type("expense")

    else:
        print("Invalid choice.")
        return

    manager.show_transactions(results)


def filter_date():

    date = input("Enter date (YYYY-MM-DD): ").strip()

    results = manager.filter_by_date(date)

    manager.show_transactions(results)


def main():

    while True:

        print("\n========== PERSONAL FINANCE MANAGER ==========")

        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Financial Summary")
        print("4. View All Transactions")
        print("5. Search Transactions")
        print("6. Filter by Category")
        print("7. Filter by Type")
        print("8. Filter by Date")
        print("9. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            manager.show_summary()

        elif choice == "4":
            manager.show_transactions()

        elif choice == "5":
            search_transaction()

        elif choice == "6":
            filter_category()

        elif choice == "7":
            filter_type()

        elif choice == "8":
            filter_date()

        elif choice == "9":
            print("\nThank you for using Finance Manager!")
            break

        else:
            print("\nInvalid choice. Try again.")


if __name__ == "__main__":
    main()
