a = 23
attempts = 0

while True:
    i = int(input("Guess the number: "))
    attempts +=1
    
    if a>i:
        print("Too low! try again")
    elif a<i:
        print("Too high! try again")
    elif a==i:
        print("Great!! you got it")
    break

print(f"Attempts: {attempts}")
