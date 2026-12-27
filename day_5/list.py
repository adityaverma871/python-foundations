students= ["aditya"," rohan","aman"]

age = [22,36,39]

mixed_data = [10, "Python", 3.14, True]

print(f" the selected students name are {students}. Their ages are{age}. ")
print(mixed_data)
print(students[0])
print(age[1])


#negative indexing
print(mixed_data[-1])

#modifying list elements, it removes the element of the index which is written. 
students[1] = "Rohit"
print(students)

#append() adds an element to the end of a list.

age.append(40)
print(age)

#insert() adds an element at a specific position.
mixed_data.insert(2, "sumit")

print(mixed_data)

#extend() adds multiple elements from another iterable.
age.extend([24,36,51])
print(age)

#Removing elements. remove() removes the first occurrence of a specified value.
age.remove(24)
print(age)


#pop() removes and returns an element.
removed = age.pop()

print(removed)
print(age)

#pop(index) removes an element at a particular index.

remove = age.pop(1)
print(remove)
print(age)


#clear() removes all elements.
numbers = [10, 20, 30]

numbers.clear()
print(numbers)

#other useful list operation 
numbers = [10, 20, 30, 40, 50]

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(30 in numbers)

#sort 
numbers.sort()

print(numbers)

#descending order

numbers.sort(reverse=True)
print(numbers)

#reverse() reverses the existing order.
numbers.reverse()
print(numbers)

#Important distinction:
numbers.sort() #Changes the original list.

#Returns a new sorted list without changing the original.
sorted(numbers)
print(numbers)


#slicing
print(numbers[0:4])


#More slicing examples
print(numbers[:3])
print(numbers[2:])
print(numbers[::2])
print(numbers[::-1])

#slicing with strings
name = "Python"


print(name[0:2])
print(name[0])
print(name[1:4])
print(name[::-1])