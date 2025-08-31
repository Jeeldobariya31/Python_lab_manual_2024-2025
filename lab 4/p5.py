
s = input("Enter a string: ")
set = range(1,len(s),2)

for i in range(0,len(s)):
    if i in set:
        print(s[i])

