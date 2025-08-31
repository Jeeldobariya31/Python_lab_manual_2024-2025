lst=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        lst.append(el)

print("enter position which you change \n enter as per start indx 0  ")
first=int(input("enter first position : "))
second=int(input("enter second position : "))
lens=len(lst)
if first<lens and second < lens :
     new_list=lst.copy()
     new_list[first]=lst[second]
     new_list[second]=lst[first]
else :
       print("Enter index as per condition")

print(new_list)

