num1 = float(input(" Enter number 1 :"))
num2 = float(input(" Enter number 2 :"))

substraction = num1- num2
addition = num1+num2
multiplication = num1 * num2
division = num1 / num2


print("\n---------Calculator----------")

print(f"Addition: {addition}")
print(f" Substraction : {substraction}")
print(f" Multiplication : {multiplication}")

if num2 != 0:
    print(f" Division :{division} ")
else: 
    print("The number is not divisible")

print("--------------------------")    
