lst=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        lst.append(el)

 #Find the middle index
mid = len(lst) // 2

# Split the list into two parts
first_half = lst[:mid]
second_half = lst[mid:]

# Append the first half to the end of the second half
new_list = second_half + first_half

# Output the result
print("Modified list:", new_list)
