# Accepting a number from the user

num = int(input("Enter a number: "))

# Checking even or odd using bitwise AND operator

if num & 1 == 0:
    print("The number is Even.")
else:
    print("The number is Odd.")