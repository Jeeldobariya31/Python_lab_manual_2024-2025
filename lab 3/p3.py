# Factoriyal of  numbers using while loop

N = int(input("Enter a number (N): "))
total = 1
i = 1

while i <= N:
    total *= i
    i += 1

print("factoriyal using while loop:", total)
