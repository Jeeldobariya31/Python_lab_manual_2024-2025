# Taking input from the user
units = float(input("Enter the number of units consumed: "))

# Calculating the bill based on the units consumed
if units <= 50:
    bill = units * 2
elif units <= 100:
    bill = (50 * 2) + ((units - 50) * 3.5)
elif units <= 200:
    bill = (50 * 2) + (50 * 3.5) + ((units - 100) * 5.5)
else:
    bill = (50 * 2) + (50 * 3.5) + (100 * 5.5) + ((units - 200) * 8)

print(f"The electricity bill is: Rs. {bill}")
