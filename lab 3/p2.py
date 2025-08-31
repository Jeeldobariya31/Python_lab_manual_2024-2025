# Sum of N numbers using for loop

N = int(input("Enter a number (N): "))
total = 0

for i in range(1, N + 1):
    total += i

print("Sum using for loop:", total)
