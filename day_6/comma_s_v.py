import csv
students = [
    ["Aditya",23,85],
    ["Rohan",26,68],
]

with open("day_6/students.scv","w",newline="", encoding= "utf-8")as file:
    writer = csv.writer(file)
    writer.writerow(["Name","Age","Marks"])
    writer.writerows(students)

#Using DictReader
#DictReader reads CSV rows as dictionaries using the header names as keys.
import csv

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for student in reader:

        print(student["Name"])
        print(student["Marks"])


#Writing using DictWriter
import csv

students = [
    {"Name": "Aditya", "Age": 21, "Marks": 85},
    {"Name": "Rahul", "Age": 22, "Marks": 90}
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["Name", "Age", "Marks"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(students)
    