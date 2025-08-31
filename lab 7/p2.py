lst=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        lst.append(el)

sets=set(lst)
max_element = max(sets)
min_element = min(sets)

print("Maximum element:", max_element)
print("Minimum element:", min_element)