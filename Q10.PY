# Accepting a two-digit number from the user

num = int(input("Enter a two-digit number: "))

# Extracting the digits

first_digit = abs(num) // 10
second_digit = abs(num) % 10

# Calculating the sum of digits

total = first_digit + second_digit

# Displaying the result

print("First Digit:", first_digit)
print("Second Digit:", second_digit)
print("Sum of Digits:", total)