# Input string from user
s = input("Enter a string: ")

# Convert string to lowercase to handle both uppercase and lowercase vowels
s = s.lower()

# Set of vowels
vowels = {'a', 'e', 'i', 'o', 'u'}

# Initialize count
count = 0

# Loop through each character and check if it's a vowel
for char in s:
    if char in vowels:
        count += 1

# Output the result
print(f"Number of vowels in the string: {count}")
