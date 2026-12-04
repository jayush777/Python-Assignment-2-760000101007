# Accepting an integer from the user

num = int(input("Enter an integer: "))

# Initializing reverse

reverse = 0

# Reversing the number using while loop

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

# Displaying the reversed number

print("Reversed Number:", reverse)