# Accepting a number from the user

num = int(input("Enter a number: "))

# Checking whether the number is prime

if num <= 1:
    print("The number is not Prime.")
else:
    for i in range(2, num):
        if num % i == 0:
            print("The number is not Prime.")
            break
    else:
        print("The number is Prime.")