
values = input("Enter values separated by commas: ")

# Convert the input string to a tuple
# Split the string by comma and convert to a tuple
input_tuple = tuple(values.split(','))

# Reverse the tuple using slicing
reversed_tuple = input_tuple[::-1]


print("Original tuple:", input_tuple)
print("Reversed tuple:", reversed_tuple)
