#Provided Restaurant data
menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

                                    #Task 1 — Explore the Menu
print("\n Task-1: Explore the menu")

print("\n==========MENU==========")
categories= ["Starters", "Mains", "Desserts"] #Grouping the menu in terms of category

for cat in categories:
    print(f"\n==========={cat}==========")

    for item, details in menu.items():              #Nested for loop to extract structured item data from the menu dictionary 
        if details["category"] == cat:
            if details["available"]:                # Nested if to get respective availability of the item, since we have 2 options in the dictionary
                status = "Available"
            else:
                status = "Unavailable"
            print(f"{item:20} ₹{details["price"]:6} [{status}]") #printing the output as per the required format for the menu card.

#Total menu items in the menu
Total_items = len(menu)
print("\n Total Items:", Total_items)

#Available items in the menu
#To find, firset I set a variable = 0, then using for loop and nested if loop to count the availability of the item.
av_item = 0
for item in menu:
    if menu[item]["available"]:
        av_item += 1
print("\n Available Items:", av_item)

#Most Expensive item
# Creating 2 variables max_price and max_item to store most expensive item.
# using for loop and nested if loop to to find most expensive item, and then to store them in the created variables.
max_price = 0
max_item = ""
for item in menu:
    price = menu[item]["price"]

    if price > max_price:
        max_price = price
        max_item = item

print("\n Most Expensive Item:", max_item, max_price)

# Menu Items under Rs 150
# Using for and nest if loops to find all the items with less than 150 Rs
print("\nItems under 150:")

for item in menu:
    price = menu[item]["price"]

    if price < 150:
        print(item, price)


                                    #Task-2:Cart Operations
print('\n Task-2: Cart Operations')
cart = []

#Defining function add_item to add the items in the cart 
# Applying If, If not condition loop to check if the item is already available, if yes then it will not duplicate and add ovarall quantity in the cart.
# Adding new item in the cart 
def add_item(item_name, qty):

    # Step 1: Check if item exists
    if item_name not in menu:
        print("Item not found")
        return

    # Step 2: Check if available
    if not menu[item_name]["available"]:
        print("Item unavailable")
        return

    # Step 3: Check if already in cart
    for c in cart:
        if c["item"] == item_name:
            c["quantity"] += qty
            print("Quantity updated:", item_name, c["quantity"])
            return

    # Step 4: Add new item
    cart.append({
        "item": item_name,
        "quantity": qty,
        "price": menu[item_name]["price"]
    })

    print("Item added:", item_name, qty)

#Removing a menu item from the cart
#Creating the remove_item function and using for loop and nested for and if conditional loop to search and remove the item
def remove_item(item_name):

    for c in cart:
        if c["item"] == item_name:
            cart.remove(c)
            print("Removed:", item_name)
            return

    print("Item not in cart")

print("\n---------- Cart Operations ----------")

#Adding paneer tikka with quantity 2 in the cart
add_item("Paneer Tikka", 2)
print(cart)

#Adding gulab jamun with quantity 1 in the cart
add_item("Gulab Jamun", 1)
print(cart)

#Updating the order by adding paneer tikka with quantity 1 in the cart
add_item("Paneer Tikka", 1)  
print(cart)

#Adding the mystery burger which is not present in the menu
add_item("Mystery Burger", 1)  
print(cart)

#Adding chicken wings which is unavailable
add_item("Chicken Wings", 1)   
print(cart)

#Removing Gulab Jamun from the cart list
remove_item("Gulab Jamun")
print(cart)


# Building and printing the order summary
print("\n========== Order Summary ==========")

subtotal = 0

for c in cart:

    item_total = c["quantity"] * c["price"]

    subtotal += item_total

    print(c["item"], "x", c["quantity"], "₹", item_total)

# GST
gst = subtotal * 0.05
total = subtotal + gst

print("------------------------------------")
print("Subtotal:", subtotal)
print("GST (5%):", round(gst, 2))
print("Total Payable:", round(total, 2))
print("====================================")

                                        #Task:3- Inventory tracker with deepcopy
print('\n Inventory tracker with deepcopy')

import copy

#Deepcopying inventory into invenotrty_backup
inventory_backup = copy.deepcopy(inventory)

print("\n---------- Deep Copy Demonstration ----------")

inventory["Paneer Tikka"]["stock"] = 2

print("Changed Inventory:", inventory["Paneer Tikka"])
print("Backup Inventory :", inventory_backup["Paneer Tikka"])

# Restoring it into original inventory
inventory = copy.deepcopy(inventory_backup)

# Deducting stock using cart
print("\n--- Deducting Stock ---")

for c in cart:   #for loop to go through each cart item

    item = c["item"]
    qty = c["quantity"]

    # Checking stock
    if inventory[item]["stock"] >= qty:
        inventory[item]["stock"] -= qty
    else:
        print("Low stock for", item)
        inventory[item]["stock"] = 0

# Reordering  alerts
print("\n-----------Reorder Alerts ----------")

for item in inventory:   #for loop to go through all inventory items

    stock = inventory[item]["stock"]
    reorder = inventory[item]["reorder_level"]

    if stock <= reorder:
        print(f"Reorder Alert: {item} — Only {stock} unit(s) left (reorder level: {reorder})")

# Comparing inventory and backup
print("\n------------- Final Comparison ----------")
print("Current Inventory:", inventory["Paneer Tikka"])
print("Backup Inventory :", inventory_backup["Paneer Tikka"])


                                        # TASK 4 — SALES ANALYSIS
print('\n Task-4: Sales analysis')

print("\n---------- SALES ANALYSIS ----------")

# Calculating revenue per day
max_revenue = 0
best_day = ""

item_count = {}  # Creating variable to track most ordered item

for date, orders in sales_log.items():  

    daily_total = 0

    for order in orders:  

        daily_total += order["total"]

        # To Count items
        for item in order["items"]:  
            if item in item_count:
                item_count[item] += 1
            else:
                item_count[item] = 1

    print(date, "→", daily_total)

    # Finding best day 
    if daily_total > max_revenue:
        max_revenue = daily_total
        best_day = date

print("\nBest Selling Day:", best_day)

# Most ordered item
most_item = max(item_count, key=item_count.get)
print("Most Ordered Item:", most_item)

# Add new day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

print("\n--- After Adding New Day ---")

max_revenue = 0
best_day = ""

for date, orders in sales_log.items():   

    daily_total = 0

    for order in orders:   
        daily_total += order["total"]

    print(date, "→", daily_total)

    if daily_total > max_revenue:
        max_revenue = daily_total
        best_day = date

print("\nUpdated Best Day:", best_day)

# Enumerate all orders
print("\n---------- All Orders -----------")

count = 1

for date, orders in sales_log.items():   

    for order in orders:   

        items = ", ".join(order["items"])

        print(f"{count}. [{date}] Order #{order['order_id']} — ₹{order['total']} — Items: {items}")

        count += 1