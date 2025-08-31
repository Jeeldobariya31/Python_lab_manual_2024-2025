list=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        list.append(el)

print(f"small element is : {min(list)}")
print(f"big element is : {max(list)}")

