name = input("Enter the student name : ")

subject_one_marks = int(input("Enter the marks of subject 1 :"))
subject_two_marks = int(input("Enter the marks of subject 2 :"))
subject_three_marks = int(input("Enter the marks of subject 3: "))

if not (0<= subject_one_marks <= 100 and
        0<= subject_two_marks <= 100 and
        0<= subject_three_marks <= 100):

    print("The marks should be between 0 to 100")

else: 
    total = subject_one_marks + subject_two_marks + subject_three_marks
    percentage = total /3

    print("\n ------ calculator----------")  
    print(f"Student : {name}")
    print(f"Total : {total}")
    print(f"perecentage: {percentage:.2f}.")

    if subject_one_marks < 40 or subject_two_marks < 40 or subject_three_marks < 40:
        grade = "F"
        result = "Fail"
    elif percentage >= 90:
        grade = "A"
        result = "Pass"
    elif percentage >= 75:
        grade = "B"
        result = "Pass"
    elif percentage >= 60:
        grade = "C"
        result = "Pass"
    elif percentage >= 35:
        grade = "D"
        result = "Pass" 
    print(f" Grade: {grade}")
    print(f" Result: {result}")
    print("\n---------------")                         

