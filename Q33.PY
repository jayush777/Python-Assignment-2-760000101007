# Accepting the value of N from the user

n = int(input("Enter the value of N: "))

# Initializing sum

total = 0

# Calculating sum of first N natural numbers

for i in range(1, n + 1):
    total = total + i

# Displaying the result

print("Sum of first", n, "natural numbers is:", total)