#sum of all natural numbers
a = int(input("Enter a number: "))
add= 0

for i in range(1,a+1):
    add = add+i

print(f"Sum of all natural number till number {a} is : {add}")


#printing all the even values till number a 
a = int(input(" Enter a number: "))

for i in range(0,a+1,2):
    print(i)

#printing all the odd values till number a 
a = int(input(" Enter a number: "))

for i in range(1,a+1,2):
    print(i)    

#factorial calculator 
a = int(input("Enter the number:"))
factorial = 1
for i in range(1,a+1):
    factorial = factorial* i

print(f"Factorial of {a} is {factorial}")   

#4. Reverse a number
# Input 12345 and produce 54321 using arithmetic and a loop, not string slicing.


a = int(input("Enter the number: "))
rev = 0

while a>0:                                                                          #Repeats until all digits are processed
    digit = a%10                                                                    #Extracts the last digit
    rev = rev *10 + digit                                                           #Appends that digit to the reversed number
    a = a//10                                                                       #Removes the last digit

print(f" the reverese number of {a} will be {rev}")