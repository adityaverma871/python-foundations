''''9.) Multiple objects and lists of objects
OOP becomes more useful when you create many objects.
'''

class student:
    def __init__(self, name, marks):
        self.name = name 
        self.marks = marks

Students = [
    student("aditya",85),
    student("rahul", 90),
    student("aman",65)
]    
for student in Students:
    print(student.name, student.marks)
#*This is similar to a list of dictionaries, but each record is now represented by a custom object.


