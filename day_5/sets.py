numbers = {10,20,30,40,20,30}

print(numbers)


#empty set
digits = set()

print(set)

#numbers = {}
#Creates an empty dictionary, not a set.

#adding elements

numbers.add(40)
print()

#removing
numbers.remove(30)
print(numbers)

#remove() raises a KeyError if the value does not exist.
#discard() does not raise an error if the value is missing.

#set operations 
a = {88,99,110,120}
b = {77,66,55,44}

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))


#removing duplicates
unique_numbers = list(set(numbers))
print(unique_numbers)

#to preserve the original order
unique_number = list(dict.fromkeys(numbers))
print(unique_number)