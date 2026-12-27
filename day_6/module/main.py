#importing module...

import calculator
print(calculator.add(10,50))
print(calculator.multiply(50,10))

#importing special parts
from calculator import add, multiply
print(add(10,20))
print(multiply(56,23))

#using alices
import calculator as calc
print(calc.add(63,56))
print(calc.substract(45,13))

#Standard library modules
#Python includes many built-in modules.
import math
print(math.sqrt(25))
print(math.factorial(5))

