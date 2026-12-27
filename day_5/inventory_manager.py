inventory = {}

while True:

    print("\n------ INVENTORY MANAGER ------")
    print("1. Add Product")
    print("2. Update Quantity")
    print("3. Remove Product")
    print("4. View Inventory")
    print("5. Total Quantity")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        product = input("Enter product name: ").strip()
        quantity = int(input("Enter quantity: "))

        if quantity < 0:
            print("Quantity cannot be negative.")

        elif product in inventory:
            inventory[product] += quantity
            print("Existing stock updated.")

        else:
            inventory[product] = quantity
            print("Product added.")

    elif choice == "2":

        product = input("Enter product name: ").strip()

        if product in inventory:

            quantity = int(input("Enter new quantity: "))

            if quantity >= 0:
                inventory[product] = quantity
                print("Quantity updated.")
            else:
                print("Quantity cannot be negative.")

        else:
            print("Product not found.")

    elif choice == "3":

        product = input("Enter product name: ").strip()

        if product in inventory:
            del inventory[product]
            print("Product removed.")
        else:
            print("Product not found.")

    elif choice == "4":

        for product, quantity in inventory.items():
            print(f"{product}: {quantity}")

    elif choice == "5":

        total = sum(inventory.values())

        print(f"Total inventory quantity: {total}")

    elif choice == "6":

        break

    else:

        print("Invalid choice.")