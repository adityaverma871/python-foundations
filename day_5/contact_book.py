contacts ={}
while True:

    print("\n -------contact book---------")
    print("1. Add contact")
    print("2. Search Contact")
    print("3, Update contact")
    print("4. Delete contact")
    print("5. View contact")
    print("6. EXIT")

    Choice = input("Enter your choice : ")

    if Choice == "1":

        name = input("Enter the name").strip()
        phone = input("Enter the phone number").strip()

        contacts[name]=phone

        print("Contact added successfully")

    elif Choice =="2":

        name = input("search the name:").strip()

        if name in contacts:
            print(f"Name: {name}, Phone number: {contacts[name]}")

        else:
            print("No name found")

    elif Choice =="3":

        name = input("Enter name to update:").strip()

        if name in contacts:
            phone = (input("Enter a new number: ")).strip()
            contacts[name] = phone
            print("Contact updated")

        else : 
            print("Contact not found")
    elif Choice =="4":
        name = input("Enter a name to delete").strip()

        if name in contacts:
            del contacts[name]
            print("Contact deleted")
        else: 
            print("Contact not found")

    elif Choice =="5":
        for name, phone in contacts.items():
            print(f"name: {name}, phone: {phone}")

    elif Choice == "6":
        print("Exiting the contact book")
        break

    else:
        print("Invalid Choice")                   