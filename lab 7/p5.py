set1 = input("Enter elements for set 1, separated by commas: ").split(',')
set2 = input("Enter elements for set 2, separated by commas: ").split(',')

set1 = set(set1)
set2 = set(set2)

union_set = set1.union(set2)
intersection_set = set1.intersection(set2)
difference_set = set1.difference(set2)
symmetric_difference_set = set1.symmetric_difference(set2)

print("Set 1:", set1)
print("Set 2:", set2)
print("Union of Set 1 and Set 2:", union_set)
print("Intersection of Set 1 and Set 2:", intersection_set)
print("Difference (Set 1 - Set 2):", difference_set)
print("Symmetric Difference of Set 1 and Set 2:", symmetric_difference_set)
