# Restaurant Order Management System
**Assignment Part 2: Data Structures**

## Project Overview
This project is a Python-based system designed to manage a restaurant's daily operations. Instead of using external databases, I built the entire system using core Python data structures like **nested dictionaries** and **lists**.

The goal was to handle a menu, manage a customer shopping cart, track inventory (with backups), and analyze sales data over several days.

## File Included
* `part2_order_system.py`: The main Python script containing all the logic for Tasks 1 through 4.

---

## Core Concepts Applied
To build this system, I utilized several fundamental Python principles:
* **Variables**: Used to store data like the menu and inventory [cite: 2].
* **Lists**: Used for ordered collections, such as the customer's cart [cite: 2].
* **Dictionaries**: Crucial for storing key-value pairs like product categories and prices [cite: 3].
* **Loops**: Employed to automate repetitive tasks like printing the menu or calculating daily revenue [cite: 3].
* **Exception Handling**: Integrated to prevent crashes during user input or file operations [cite: 3].
* **Functions**: Used to organize reusable logic for cart updates and sales analysis [cite: 4].

---

## My Approach to the Tasks

### Task 1: Menu Exploration
For the menu, I didn't just print the dictionary. I used logic to group items by their category (Starters, Mains, Desserts).
* **Grouping**: I looped through the unique categories and then filtered the menu items to print them under the correct headers.
* **Calculations**: I used dictionary methods to find the total items and identify which ones were actually available. For the "Most Expensive Item," I used a simple comparison loop to track the highest price found.

### Task 2: Cart Operations
This was the most complex part of the logic. I represented the cart as a list of dictionaries.
* **Adding Items**: I wrote logic to check if an item was both in the menu and currently available. If a user adds "Paneer Tikka" twice, the script is smart enough to just increase the quantity value in the existing dictionary rather than adding a second "Paneer Tikka" entry.
* **Error Handling**: I included specific print statements for when someone tries to order something that doesn't exist (like the "Mystery Burger") or something out of stock (like "Chicken Wings").
* **Summary**: The final order summary calculates the subtotal, adds a 5% GST, and formats the currency properly.

### Task 3: Inventory & Deep Copy
This task was specifically to show I understand how Python handles memory.
* **Deep Copy**: I imported the `copy` module and used `copy.deepcopy(inventory)` to create a backup. This ensures that when I subtract stock during an order, the `inventory_backup` remains untouched.
* **Stock Deductions**: When processing the cart, the script reduces the stock in the main inventory. I added a check to make sure stock never goes below zero.
* **Alerts**: After the order is "processed," the script checks if any items are at or below their `reorder_level` and prints a warning.

### Task 4: Sales Log Analysis
I analyzed a multi-day sales log to find trends:
* **Revenue**: The script calculates the total money made each day.
* **Best Day**: It identifies which date had the highest total revenue.
* **Popularity**: I tracked the "most ordered item" by counting how many individual orders included that item, regardless of quantity.
* **Updating**: I added a new day (2025-01-05) to the log to prove the functions are dynamic and update the stats correctly.

---

## How to Run
1. Make sure you have Python installed.
2. Clone this repository.
3. Run the script using:
   ```bash
   python part2_order_system.py
   ```

## Self-Correction / Logic Notes
* **GST Calculation**: I made sure to apply the 5% tax to the final subtotal of the cart.
* **Formatting**: I used f-strings to make sure the prices and totals align like a real receipt.
* **Deep Copy Proof**: In the output of Task 3, you will see a printout of both the modified inventory and the original backup to prove the deep copy worked.
