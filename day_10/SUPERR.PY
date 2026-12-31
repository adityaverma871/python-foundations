'''SUPER FUNCTION():
super() allows a child class to call methods from its parent class, commonly the parent's initializer.'''
class Employee:
    def __init__(self,name , salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary,team_size):
        super().__init__(name, salary)        
        self.team_size = team_size

m1 = Manager("Aditya", 50000, 10)
print(m1.team_size)
print(m1.name)
print(m1.salary) 

#*  The child class reuses the parent's initialization logic and adds its own attribute.

'''Method overriding occurs when a child class provides its own implementation of a method inherited from the parent class.'''

class Employeee:

    def work(self):
        print("Employee is working")

class Developer(Employeee):
    def work(self):
        print("Developer is writing code")

e1 = Employee()
d1 = Developer()
e1.work()
d1.work()