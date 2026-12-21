#4. Reverse a number
# Input 12345 and produce 54321 using arithmetic and a loop, not string slicing.


a = int(input("Enter the number: "))
rev = 0

while a>0:
    digit = a%10
    rev = rev *10 + digit
    a = a//10

print(f" the reverese number of {a} will be {rev}")