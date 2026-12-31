
class BankAccount:
    def __init__(self,holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        self.balance+=amount
        
    def display_balance(self):
        print(self.balance)


'''2. __init__() — Initializing an object
Story: Hotel check-in
A hotel has a standard check-in process.
Every time a guest arrives, the receptionist asks for:
- Name
- Room number
- Number of nights
The process remains the same, but the details change for every guest.'''

class Guest:
    def __init__(self, name, room):
        self.name = name
        self.room = room

g1 = Guest("Aditya", 101)
g2 = Guest("Angel", 205)

'''Think of __init__() as the hotel's reusable check-in procedure.
The concept: One initialization process, different starting values for different objects.'''

#Instance attributes ...
class person:
    def __init__(self,name , color):
        self.name = name
        self.color = color
        
p1= person("aditya","blue")
p2 = person("angel","brown")    

#Class attributes...
class Employee:
    company = "anytime work done"

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

#instance methods....An instance method operates on the current object's data.        
#*def increase_salary(self, amount):
#*    self.salary += amount

"""Object state means the current values stored in its attributes. Methods can read and modify this state."""