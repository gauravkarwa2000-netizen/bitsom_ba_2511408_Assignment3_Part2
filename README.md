##Output

Task-1: Explore the menu

==========MENU==========

===========Starters==========
Paneer Tikka         ₹ 180.0 [Available]
Chicken Wings        ₹ 220.0 [Unavailable]
Veg Soup             ₹ 120.0 [Available]

===========Mains==========
Butter Chicken       ₹ 320.0 [Available]
Dal Tadka            ₹ 180.0 [Available]
Veg Biryani          ₹ 250.0 [Available]
Garlic Naan          ₹  40.0 [Available]

===========Desserts==========
Gulab Jamun          ₹  90.0 [Available]
Rasgulla             ₹  80.0 [Available]
Ice Cream            ₹ 110.0 [Unavailable]

 Total Items: 10

 Available Items: 8

 Most Expensive Item: Butter Chicken 320.0

Items under 150:
Veg Soup 120.0
Garlic Naan 40.0
Gulab Jamun 90.0
Rasgulla 80.0
Ice Cream 110.0

 Task-2: Cart Operations

---------- Cart Operations ----------
Item added: Paneer Tikka 2
[{'item': 'Paneer Tikka', 'quantity': 2, 'price': 180.0}]
Item added: Gulab Jamun 1
[{'item': 'Paneer Tikka', 'quantity': 2, 'price': 180.0}, {'item': 'Gulab Jamun', 'quantity': 1, 'price': 90.0}]
Quantity updated: Paneer Tikka 3
[{'item': 'Paneer Tikka', 'quantity': 3, 'price': 180.0}, {'item': 'Gulab Jamun', 'quantity': 1, 'price': 90.0}]
Item not found
[{'item': 'Paneer Tikka', 'quantity': 3, 'price': 180.0}, {'item': 'Gulab Jamun', 'quantity': 1, 'price': 90.0}]
Item unavailable
[{'item': 'Paneer Tikka', 'quantity': 3, 'price': 180.0}, {'item': 'Gulab Jamun', 'quantity': 1, 'price': 90.0}]
Removed: Gulab Jamun
[{'item': 'Paneer Tikka', 'quantity': 3, 'price': 180.0}]

========== Order Summary ==========
Paneer Tikka x 3 ₹ 540.0
------------------------------------
Subtotal: 540.0
GST (5%): 27.0
Total Payable: 567.0
====================================

 Inventory tracker with deepcopy

---------- Deep Copy Demonstration ----------
Changed Inventory: {'stock': 2, 'reorder_level': 3}
Backup Inventory : {'stock': 10, 'reorder_level': 3}

--- Deducting Stock ---

-----------Reorder Alerts ----------

------------- Final Comparison ----------
Current Inventory: {'stock': 7, 'reorder_level': 3}
Backup Inventory : {'stock': 10, 'reorder_level': 3}

 Task-4: Sales analysis

---------- SALES ANALYSIS ----------
2025-01-01 → 790.0
2025-01-02 → 560.0
2025-01-03 → 960.0
2025-01-04 → 570.0

Best Selling Day: 2025-01-03
Most Ordered Item: Garlic Naan

--- After Adding New Day ---
2025-01-01 → 790.0
2025-01-02 → 560.0
2025-01-03 → 960.0
2025-01-04 → 570.0
2025-01-05 → 750.0

Updated Best Day: 2025-01-03

---------- All Orders -----------
1. [2025-01-01] Order #1 — ₹220.0 — Items: Paneer Tikka, Garlic Naan
2. [2025-01-01] Order #2 — ₹210.0 — Items: Gulab Jamun, Veg Soup
3. [2025-01-01] Order #3 — ₹360.0 — Items: Butter Chicken, Garlic Naan
4. [2025-01-02] Order #4 — ₹220.0 — Items: Dal Tadka, Garlic Naan
5. [2025-01-02] Order #5 — ₹340.0 — Items: Veg Biryani, Gulab Jamun
6. [2025-01-03] Order #6 — ₹260.0 — Items: Paneer Tikka, Rasgulla
7. [2025-01-03] Order #7 — ₹570.0 — Items: Butter Chicken, Veg Biryani
8. [2025-01-03] Order #8 — ₹130.0 — Items: Garlic Naan, Gulab Jamun
9. [2025-01-04] Order #9 — ₹300.0 — Items: Dal Tadka, Garlic Naan, Rasgulla
10. [2025-01-04] Order #10 — ₹270.0 — Items: Paneer Tikka, Gulab Jamun
11. [2025-01-05] Order #11 — ₹490.0 — Items: Butter Chicken, Gulab Jamun, Garlic Naan      
12. [2025-01-05] Order #12 — ₹260.0 — Items: Paneer Tikka, Rasgulla