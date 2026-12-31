#encapsulation: Encapsulation groups data and behavior together and provides controlled ways to interact with internal state.
class BankAccount:
    def __init__(self,balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount> 0:
            self.__balance += amount
    def get_balance(self):
        return self.__balance

account = BankAccount(10000) 
account.deposit(2000)
print(account.get_balance())            

'''here, __balance represents internal data, while the deposit method provides a controlled way to modify it.'''
#! Important: Python's __ does not create a secure vault. It makes direct access less straightforward through name mangling.
'''You write:
self.__marks
But Python internally transforms that attribute name to something like:
self._Student__marks
Without name mangling, both classes might accidentally use the same attribute name __data and overwrite each other's data.
Python stored the attribute under the mangled name _Student__marks, not the original __marks. '''

'''Python	                 Real-life analogy
   salary	                 Public notice on the reception desk
   _salary	                 "Internal document marked ""Staff use"""
   __salary	                 Document with a class-specific internal label to reduce accidental clashes'''


'''Naming	                 Meaning
   name	                     Public attribute
   _name	                 Internal-use convention
   __name	                 Name-mangled attribute'''

#!The concept: These names communicate intended access and help avoid accidental interference. They are not security permissions.
class Employee:
    def __init__(self,name,salary):
        self.name = name
        self._department = "IT"
        self.__salary = salary

    def get_salary(self):
        return self.__salary

e1= Employee("aditya",300000)
print(e1.name)
print(e1._department)
print(e1.get_salary())       


''' Getter method:
def get_balance(self):
    return self.__balance


    setter method :
def set_balance(self,amount):
    if amount> 0:
        self.__balance = amount
    else:
        print("balance cannot be negative")       


- Getter: Student can view their marks.
- Setter: Authorized staff can update marks after checking the rules.
- Direct access: Someone tries to edit the database without permission or validation.        
'''