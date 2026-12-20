age = int(input(" Enter the age: "))

has_id = input("Do you have a id : yes / no ").strip.lower

if age <=18 and has_id == "yes":
    print("you are eligible")
else: 
    print(" you are not eligible")    