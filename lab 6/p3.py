
values = input("Enter values separated by commas:")
input_tuple = tuple(values.split(','))

# Remove duplicates while preserving order
unique_items = []
for item in input_tuple:
    if item not in unique_items:
        unique_items.append(item)

if len(unique_items) == len(input_tuple):
    print("Given tuple is distinct")
else:
    print("Given tuple is not distinct")