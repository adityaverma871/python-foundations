#JSON ====> Javascript Object notation.
#It is a structured data format commonly used for:
#- Configuration files.
#- API requests and responses.
#- Application data storage.
#- User profiles.
#- Nested records.


import json
student = {
    "name": "Aditya",
    "age": 21,
    "course": "BTech",
    "skills": ["Python", "Java", "ML"]
}
#writing in json
with open("students.json", "w", encoding = "utf-8") as file:
    json.dump(student,file, indent=4)

#reading in json
with open("students.json","r",encoding= "utf-8") as file:
    student=json.load(file)

print(student)
print(student["name"])
print(student["skills"])

#dump() vs dumps()
import json
data = {"name": "Aditya", "age": 21}
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)


#Writes JSON into a file.
import json
data = {"name": "Aditya", "age": 21}
json_string = json.dumps(data, indent=4)
print(json_string)
print(type(json_string))