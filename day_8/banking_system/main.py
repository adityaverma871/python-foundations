from transactions import Bank


def main():
    bank = Bank()
    while True:
        print("\n------ BANKING SYSTEM ------")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Display Account")
        print("6. Transaction History")
        print("7. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            account_number = input("Enter account number: ")
            holder_name = input("Enter holder name: ")
            try:
                balance = float(
                    input("Enter initial balance: ")
                )
            except ValueError:
                print("Invalid balance.")
                continue

            bank.create_account(
                account_number,
                holder_name,
                balance
            )

        elif choice in ["2", "3", "4", "5", "6"]:
            account_number = input("Enter account number: ")
            account = bank.get_account(account_number)
            if account is None:
                print("Account not found.")
                continue
            if choice == "2":
                try:
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)
                except ValueError:
                    print("Invalid amount.")

            elif choice == "3":
                try:
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)
                except ValueError:
                    print("Invalid amount.")

            elif choice == "4":
                print(f"Balance: ₹{account.get_balance():.2f}")

            elif choice == "5":
                account.display_account()

            elif choice == "6":
                account.show_transactions()

        elif choice == "7":
            print("Exiting Banking System.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":

    main()