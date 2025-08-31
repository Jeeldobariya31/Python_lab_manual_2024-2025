nums = int(input("Enter Start  number: "))
sum=0
while nums>0 :
        dig=nums%10
        sum+=dig
        nums=nums//10

print(f"sum is = {sum}")