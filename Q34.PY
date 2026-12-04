# Accepting a number from the user

num = int(input("Enter a number: "))

# Initializing factorial

fact = 1

# Calculating factorial using for loop

for i in range(1, num + 1):
    fact = fact * i

# Displaying the result

print("Factorial of", num, "is:", fact)