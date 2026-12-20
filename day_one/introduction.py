name = input("Enter your name : ")
age = int(input(" Enter your age: "))
city = input("where you live: ")
college = input("where you study ?: ")

print("\n---------Personal Introduction----------")

#1st method

print(f"My name is {name}")
print(f" I am {age} years old")
print(f" i live in {city}")
print(f" I study in {college}")

#2nd method 

print(f" My name is {name }, and i am {age} years old. I live in (city). I study in {college}.")