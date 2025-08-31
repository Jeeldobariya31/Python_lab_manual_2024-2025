N = int(input("Enter the number of key-value pairs you want in the dictionary: "))

dictionary = {}

for i in range(N):
    key = input(f"Enter key {i + 1}: ")
    value = input(f"Enter value for key {key}: ")
    dictionary[key] = value

print("Size of the dictionary:", len(dictionary))
