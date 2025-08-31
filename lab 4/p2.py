str=input("Enter string : ")
i = int(input("Enter the index of the character to remove (starting from 0): "))


if i < 0 or i >= len(str):
    print("Invalid index!")
else:
    new_string = str[:i] + str[i+1:]
    print(f"String after removing character at index {i}: {new_string}")