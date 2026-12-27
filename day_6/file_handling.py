file = open("abc.txt","w") #creating a file
file.write("Learning python") # writing a file
file.close()

#reading
file = open("abc.txt", "r")
content= file.read()
print(content)
file.close()

#readline() .  
# readline() reads one line at a time.
file = open("abc.txt", "r")
line = file.readline()
print(line)
file.close()


#readlines().
# readlines() returns the file's lines as a list.
file = open("abc.txt", "r")
lines = file.readlines()
print(lines)
file.close()

#loop reading
file = open("abc.txt", "r")
for line in file:
    print(line)
file.close()

#writing files
file = open("abc.txt", "r+")
file.write("python fundamentals. \n")
file.write(" Data stuctures. \n")
file.write(" file handling. \n")
file.close()

#reading the above modified value. 
file= open("abc.txt", "r")
content= file.read()
print(content)
file.close()

#appending content . This adds a new line to the end of the existing file.
file = open("day_6/abc.txt", "a")
file.write("machine learning \n ")
file.close()

#The difference between write and append
#open("notes.txt", "w")#Replaces existing contents.
#open("notes.txt", "a") #Preserves existing contents and adds new data.

#with statement. 
#It automatically closes the file when the block finishes, even if an exception occurs.
with open("day_6/abc.txt", "w")as file:
    file.write("we are at day 6 of learning python\n")

#reading "with "file
with open("day_6/abc.txt", "r") as file:
    content = file.read()
    print(content)
#You do not need to call file.close() manually.
#Best practice: Use with open() instead of opening and closing files manually.    


#Relative path
with open("notes.txt", "r") as file:
    print(file.read())


#This refers to notes.txt relative to the program's current working directory. 
#Absolute path
with open(r"G:\C drivee\pyt\day_6\notes.txt", "r") as file:
    print(file.read())

#The r prefix makes this a raw string, which is convenient for Windows paths containing backslashes.