lst=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        lst.append(el)

input_set = set(lst)
set_size = len(input_set)

print("Set created from the list:", input_set)
print("Size of the set:", set_size)
