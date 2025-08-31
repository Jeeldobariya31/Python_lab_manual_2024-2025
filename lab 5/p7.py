lst=[]
i=int(input("how many element do you add : "))
for j in range(0,i) :
        el=int(input(f"Enter element ind of {j} : "))
        lst.append(el)

search_el = input("Enter the element to search: ")

if search_el in lst:
    index = lst.index(search_el)
    print(f"Element '{search_el}' found at index {index}.")
else:
    print(f"Element '{search_el}' not found in the list.")