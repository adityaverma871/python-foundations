

class student:
    #attributes
    def __init__(self,name,age,marks):
        self.name = name
        self.age= age
        self.marks = marks
        self.dress = "black"          
#You can create your own instance attributes using self.attribute_name.
#However, self must refer to the current object, usually inside an instance method. You cannot simply write self.dress = "Black" 
#anywhere outside a method and expect Python to know which object self refers to.        

    #methods
    def show_details(self):
        print(f"student name: {self.name}")
        print(f"student age: {self.age}")
        print(f"student marks : {self.marks}")

    #methods
    def check_result(self):
        if self.marks >= 40:
            print(self.name," Passed")
        else:
            print(self.name, " has failed")

#second class " students"
class Students:

    #attributes
    def __init__(self):
        self.student_list = []

    #method
    def  add_student(self, students):
        self.student_list.append(student)
    #method
    def show_all_students(self, student):
        for student in self.student_list:
            student.show_details()
            print("----------------------")

#creating student object
s1 = student("aditya",95,23)
s2 = student("Bobby",76,20)
s3 = student("charles", 65,21) 

#creating students objects
classroom = Students()
#adding student object to students
classroom.add_student(s1)
classroom.add_student(s2)
classroom.add_student(s3)

#diplaying all students
classroom.show_all_students

#check individual details
s1.check_result()
s2.check_result()
#Can we call methods directly without a print statement? Yes. Absolutely.


#^ 4) The __init__() constructor
#__init__() is a special method that initializes an object when it is created.

#^ 5)The self parameter allows a method to access the attributes belonging to that specific object.
#Important: self is a conventional parameter name, not a reserved keyword, but you should always use it in normal instance methods.