
N = int(input("Enter the value of N: "))
total = 0

for i in range(1, N + 1):
    if i%2!=0 :
        total=total+i
    else :
        total=total-i
        

print("Sum of the series:", total)
