# Accepting a year from the user

year = int(input("Enter a year: "))

# Checking whether the year is a leap year

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("The year is a Leap Year.")
else:
    print("The year is not a Leap Year.")