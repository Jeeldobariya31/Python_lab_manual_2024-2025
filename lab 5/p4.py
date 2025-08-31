lst=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        lst.append(el)

lens=len(lst)
new_list=lst.copy()
new_list[0]=lst[lens-1]
new_list[lens-1]=lst[0]

print(new_list)

