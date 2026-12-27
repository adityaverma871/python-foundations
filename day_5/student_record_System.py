students = []

while True:

    print("\n ------- Student Record System ----------")
    print(" 1. Add new student detials")
    print("2. View Record")
    print("3. Calculate Average")
    print("4. Find Topper ")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter the choice: ").strip()

    if choice == "1":
        name = input("Enter the student name : ").strip()
        roll = input("Enter the roll no : ").strip()
        marks = float(input(" Enter the marks : "))

        student = {
            "name": name,
            "roll number": roll,
            "marks": marks 
        }

        students.append(student)
        print("Student added successfully")

    elif choice == 2:
        for student in students:
            print(student)

    elif choice == 3:
        if students:
            total = sum(student["marks"] for student in students)
            average = total /len(students)
            print(f"Average Marks : {average:.2f}")
        else: 
            print("No student record found")

    elif choice == 4:
        if students:

            topper = max(students, key=lambda s: s["marks"])

            print(f"Topper: {topper['name']}")
            print(f"Marks: {topper['marks']}")

        else:
            print("No student records available.")

    elif choice == "5":

        roll = input("Enter roll number: ").strip()

        found = False

        for student in students:

            if student["roll"] == roll:
                print(student)
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "6":

        break

    else:

        print("Invalid choice.")   