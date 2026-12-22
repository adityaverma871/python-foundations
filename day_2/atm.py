
balance = 10000.0

print("------ WELCOME TO ATM ------")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")

choice = int(input("Enter your choice: "))

if choice == 1:
    print(f"Your current balance is ₹{balance:.2f}")

elif choice == 2:
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance = balance + amount

        print("Deposit successful.")
        print(f"Updated balance: ₹{balance:.2f}")

    else:
        print("Deposit amount must be positive.")

elif choice == 3:
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Withdrawal amount must be positive.")

    elif amount > balance:
        print("Insufficient balance.")

    else:
        balance = balance - amount

        print("Withdrawal successful.")
        print(f"Updated balance: ₹{balance:.2f}")

else:
    print("Invalid choice.")

print("---------------------------")
