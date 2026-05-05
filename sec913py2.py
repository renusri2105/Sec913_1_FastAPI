#   SEC 9 Handling Json
products = [
    {"name": "Laptop", "price": 62000},
    {"name": "Phone", "price": 19000},
    {"name": "Headphones", "price": 1499},
    { "name": "Monitor", "price": 12000}
]

# Define range
min_price = int(input("Enter min price: "))
max_price = int(input("Enter max price: "))

# Filter products 
filtered = [p for p in products if min_price <= p["price"] <= max_price]

# Sort by price
sorted_products = sorted(filtered, key=lambda x: x["price"])

# Display results
for p in sorted_products:
    print (p["name"], "-", p["price"])