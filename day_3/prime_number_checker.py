a = int(input("Enter a number: "))

if a <= 1:
    print("It is not prime.")
else:
    for i in range(2,a):
        if a % i == 0:
            print("It's not a prime number.")

            break
        else:
            print("It's a prime number.")       
            break