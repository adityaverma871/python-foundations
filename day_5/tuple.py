student= ("aditya", 22, "computer science")

print(student)
print(student[1])


#Tuple immutability
numbers = (10, 20, 30)

numbers[1] = 50


#This raises: TypeError: 'tuple' object does not support item assignment

#single element tuple
age = (10,) 
print(type(age))  #without comma it's a int type

#more operations 
print(len(numbers))
print(numbers.count(20))
print(numbers.index(30))
print(numbers[1:3])

#Output:
#4
#2
#2
#(20, 30)



#tuple unpacking, or assigning category
students = ("aman",12, " delhi")

name, age, city = students

print(city)
print(age)

