import csv


def read_students():

    students = []

    with open("students.csv", "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            student = {
                "name": row["Name"],
                "marks": float(row["Marks"])
            }

            students.append(student)

    return students


def calculate_average(students):

    total = sum(student["marks"] for student in students)

    return total / len(students)


def find_topper(students):

    return max(students, key=lambda student: student["marks"])


def generate_report(students):

    average = calculate_average(students)

    topper = find_topper(students)

    with open("report.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])

        writer.writerow(["Average Marks", average])

        writer.writerow(["Topper", topper["name"]])

        writer.writerow(["Topper Marks", topper["marks"]])


def main():

    students = read_students()

    if not students:
        print("No student records.")
        return

    average = calculate_average(students)

    topper = find_topper(students)

    print(f"Average marks: {average:.2f}")

    print(f"Topper: {topper['name']}")

    generate_report(students)

    print("Report generated successfully.")


if __name__ == "__main__":
    main()