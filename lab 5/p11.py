lst=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        lst.append(el)

for m in range(0,len(lst)) :
        if lst[m]%2!=0 :
                print(lst[m])