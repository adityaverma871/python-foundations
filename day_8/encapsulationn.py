#?10. Encapsulation basics
'''Encapsulation means grouping data and behavior together and controlling access to the internal state of an object.
Python does not enforce private attributes in the same way as Java.
A common convention is to use a single underscore for internal attributes.'''

class BankAccount:
    def __init__(self, balance):
        self._balance = balance                  #Here, _balance signals that it is intended for internal use.
    def get_balance(self):
        return self._balance

class BankAccountt:
    def __init__(self, balance):
        self.__balance = balance                                     #A double underscore triggers name mangling:    