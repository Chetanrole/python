base_price = 3.00
print(f"Base coffee price: ${base_price:.2f}")
add_milk = input("Add milk for $0.50? (yes/no): ").lower()
add_sugar = input("Add sugar for $0.25? (yes/no): ").lower()
total = base_price

if add_milk == "yes":
    total += 0.50

if add_sugar == "yes":
    total += 0.25
print(f"--- Your Total: ${total:.2f} ---")
