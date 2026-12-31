#Inheritance allows a class to reuse and extend the behavior of another class.
class Employee:
    def __init__(self,name , salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)

class manager(Employee):
    def manage_team(self):
        print("managing team")

m1 = manager("Aditya", 50000)
m1.display()
m1.manage_team()    #The Manager class inherits the display() method from Employee.


