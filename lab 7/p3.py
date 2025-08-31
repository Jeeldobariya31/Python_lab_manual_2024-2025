lst=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        lst.append(el)

sets=set(lst)
el=int(input("Enter element for remove : "))
sets.remove(el)
print(sets)