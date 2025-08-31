# Take the number of characters
n = int(input("How many characters do you want to enter? "))

# Input characters one by one and store in a list
char_list = []
for i in range(n):
    ch = input(f"Enter character {i+1}: ")
    if len(ch) == 1:
        char_list.append(ch)
    else:
        print("Please enter only one character.")
        exit()

# Convert list of characters to string
result = ''.join(char_list)

# Output the string
print("The resulting string is:", result)
