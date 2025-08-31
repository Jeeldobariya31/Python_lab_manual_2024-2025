# Sum of N numbers using while loop

N = int(input("Enter a number (N): "))
total = 0
i = 1

while i <= N:
    total += i
    i += 1

print("Sum using while loop:", total)
