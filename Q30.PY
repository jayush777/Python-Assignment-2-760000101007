# Accepting electricity units from the user

units = int(input("Enter electricity units consumed: "))

# Calculating electricity charges using nested if

if units <= 100:
    if units >= 0:
        bill = units * 1.5
    else:
        bill = 0
        print("Invalid units")

elif units <= 200:
    bill = (100 * 1.5) + (units - 100) * 2.5

elif units <= 300:
    bill = (100 * 1.5) + (100 * 2.5) + (units - 200) * 4

else:
    bill = (100 * 1.5) + (100 * 2.5) + (100 * 4) + (units - 300) * 5

# Displaying the electricity bill

if units >= 0:
    print("Electricity Units:", units)
    print("Total Electricity Bill: Rs.", bill)