
values = input("Enter values separated by commas:")
input_tuple = tuple(values.split(','))

# Remove duplicates while preserving order
unique_items = []
for item in input_tuple:
    if item not in unique_items:
        unique_items.append(item)

#  Convert the list back to a tuple
result_tuple = tuple(unique_items)


print("Original tuple:", input_tuple)
print("Tuple after removing duplicates:", result_tuple)
