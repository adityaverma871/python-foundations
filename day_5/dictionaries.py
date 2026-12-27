student = {
    "name": "Aditya",
    "age": 21,
    "course": "BTech",
    "marks": 85
}

print(student)

print(student["name"])
print(student["age"])



21


#Using a missing key with square brackets raises a KeyError. get() provides a safer alternative.
print(student.get("marks"))
print(student.get("city", "Not available"))

#updating values
student["city"]= "lucknow" #The first statement adds a new key-value pair.
student['marks'] = 90 #The second updates an existing value.
print(student)


#removing element
student.pop("age")
print(student)


print(student.keys()) #returns the dictionary's keys.
print(student.values()) #return the dictionary's values
print(student.items()) # return the pair.

