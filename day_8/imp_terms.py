
#^ 6)Instance attributes
#Instance attributes belong to individual objects.
class Student:
    def __init__(self, name):
        self.name = name
s1 = Student("Aditya")
s2 = Student("Rahul")

#Class attributes
#Class attributes are defined directly inside the class and are shared through the class unless overridden by an instance attribute.
class Students:
    school = "ABC College"                                     #class attributes
    def __init__(self, name):
        self.name = name
s1 = Students("Aditya")
s2 = Students("Rahul")

print(s1.school)
print(s2.school)

#^ 7)Instance methods
#An instance method is a method that operates on a particular object.
#^class Student:
#^    def __init__(self, name, marks):
#^        self.name = name
#^        self.marks = marks
#^    def display(self):
#^        print(f"Name: {self.name}")
#^        print(f"Marks: {self.marks}")
#^ s1 = Student("Aditya", 85)
#^ s1.display()

'''! MODIFYING OBJECT DATA 
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
   #! def update_marks(self, new_marks):
    #!    self.marks = new_marks
s1 = Student("Aditya", 85)
s1.update_marks(95)
print(s1.marks)'''

