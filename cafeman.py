# Define menu of cafe items
menu = {
    "coffee": 20,
    "tea": 20,
    "sandwich": 60,
    "cake": 25,
    "pizza": 90,
    "burger": 40,
    "pasta": 35,
    "mojito": 50,
    "milkshake": 30,
    "green tea": 25,
    "french fries": 40,
    "salad": 30,
    "soup": 25,
    "momos": 40,
    "ice cream": 20,
    "donut": 15,
    "pastry": 20
    
}

# Greet user and display menu
print("Welcome to the Cafe!")
print("Here is our menu:")
for item, price in menu.items():
    print(f"{item.capitalize()}: {price} Rs")

# Take number of items
order_total = 0
order_list = []

num_items = int(input("\nHow many different items would you like to order? "))

for i in range(num_items):
    item_name = input(f"Enter name of item {i+1}: ").lower()
    if item_name in menu:
        quantity = int(input(f"How many {item_name}s would you like? "))
        cost = menu[item_name] * quantity
        order_total += cost
        order_list.append((item_name, quantity, cost))
        print(f"Added {quantity} x {item_name} = {cost} Rs")
    else:
        print(f"Sorry, we don't have {item_name}.")

# Show order summary
print("\n----------- 🧾 Order Summary -----------")
for item, qty, cost in order_list:
    print(f"{item.capitalize():<15} x {qty:<2} = {cost} Rs")
print("----------------------------------------")
print(f"Total amount to pay: {order_total} Rs")
print("Thank you for visiting the Cafe! Have a great day!")