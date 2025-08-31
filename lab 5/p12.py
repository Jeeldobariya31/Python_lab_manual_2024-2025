# Create an empty list to store product details
products = []

# Loop to take details for 5 products
for i in range(5):
    print(f"\nEnter details for product {i+1}:")
    name = input("Product name: ")
    qty = int(input("Quantity: "))
    price = float(input("Price per unit: "))
    total = qty * price
    # Add each product as a list to the main list
    products.append([name, qty, price, total])

# Print formatted product details
print("\n---------------------- Product Details ----------------------")
print(f"{'Name':<15}{'Quantity':<10}{'Price':<10}{'Total Amt':<10}")
print("-------------------------------------------------------------")
for p in products:
    print(f"{p[0]:<15}{p[1]:<10}{p[2]:<10.2f}{p[3]:<10.2f}")
print("-------------------------------------------------------------")
