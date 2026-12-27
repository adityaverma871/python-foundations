students = [
    {"name":"Aditya", "marks": 85},
    {"name":"Rohan", "marks": 65},
    {"name":"Deepak","marks": 42}
]
print(students[0]["name"])
print(students[2]["marks"])

#adding a record
students.append({
    "name":"arnav", "marks":36
})
print(students)

#updating and modifying 
students[0]["marks"] = 95
print(students[0])

#looping through records
for student in students:
    print(f"Name:{student['name']}")
    print(f"Marks: {student['marks']}")


#8. Choosing the right data structure
#Structure	    Ordered	             Mutable	Duplicates	      Typical use
#List	          Yes	               Yes	        Yes	         Collection of records
#Tuple	          Yes	               No	        Yes	         Fixed grouped values
#Dictionary	    Insertion order	       Yes	     Keys unique	  Key-value records
#Set	      No positional order	   Yes	         No	           Unique elements    