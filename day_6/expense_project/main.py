from expense_manager import add_expense, view_expenses, show_total


def main():

    while True:

        print("\n------ EXPENSE SYSTEM ------")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            show_total()

        elif choice == "4":

            break

        else:

            print("Invalid choice.")


if __name__ == "__main__":
    main()