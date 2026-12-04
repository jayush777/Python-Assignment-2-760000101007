# Accepting two numbers from the user

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Finding the greatest number

if a > b:
    print("The greatest number is:", a)
elif b > a:
    print("The greatest number is:", b)
else:
    print("Both numbers are equal.")