class Developer:

    def work(self):
        print("Writing code")

class Designer:
    def work(self):
        print("Designing UI")

class Manager:
    def work(self):
        print("Managing team")

employees = [
    Developer(),
    Designer(),
    Manager()
]

for employee in employees:
    employee.work()

'''Imagine a company HR department making a list of three employees.
- Developer() creates a Developer object.
- Designer() creates a Designer object.
- Manager() creates a Manager object.
Each object belongs to a different class, but all three are stored in the same list.
#!Important : Developer() is not just the class name. The parentheses create an actual object (instance) of that class.'''    

#composition : building class from another object
class Engine:
    def start(self,):
        print("Engine started")

class Car:
    def __init__(self):
        self.engine = Engine() 

    def start_car(self):
        self.engine.start() 
        print("car started")

car = Car()
car.start_car()

#* Composition is a HAS-A relationship. - Car HAS-A Engine.
'''Inheritance	                                                    Composition
Represents an “is-a” relationship	                                Represents a “has-a” relationship
Child inherits parent behavior	                                    Class contains another object
Example: Manager is an Employee	                                    Example: Employee has a Department
Can create tight coupling	                                        Often gives more flexible designs'''
