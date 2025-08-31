nums = int(input("Enter Start number: "))
nume = int(input("Enter End number: "))

for j in range(nums, nume + 1):
    count = 0
    for i in range(1, j + 1):
        if j % i == 0:
            count += 1
    if count == 2:
        print(j)
