#try catch exception handling....
try:
    number= int(input("Enter the number: "))
    print(number)
except ValueError:
    print("Enter a valid integer")


#multiple exceptions...
try:
    num1 = float(input("Enter the number: "))
    num2 = float(input("Enter the second number:"))

    result = num1/num2
    print(result)
except ValueError:
    print("Enter valid number")
except ZeroDivisionError:
    print("the second number must be greater than zero")
else:
    print(f" the first number is : {num1}, and the second number is : {num2}")   #else....The else block executes when no exception occurs in the try block.
finally:
    print("the program is completed.")           #The finally block executes whether an exception occurs or not.


#Raise exception.... raise allows a program to explicitly generate an exception when a condition is invalid.(self defining errors).
amount = float(input("Enter the number. "))
if amount<=0:
    raise ValueError(" the amount must be positive. ")
print("the number is ", amount)
