# Accepting an integer from the user

num = int(input("Enter an integer: "))

# Initializing digit count

count = 0

# Counting digits using while loop

num = abs(num)

if num == 0:
    count = 1
else:
    while num > 0:
        num = num // 10
        count = count + 1

# Displaying the result

print("Number of Digits:", count)