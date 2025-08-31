# Taking input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Using the ternary operator to find the largest number
largest = num1 if num1 > num2 else num2

print(f"The largest number is {largest}")
