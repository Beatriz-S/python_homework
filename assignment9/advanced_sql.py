import sqlite3

# Task 1: Complex JOINs with Aggregation
# Find the total price of each of the first 5 orders

# Open the database connection
conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

# SQL query to join orders, line_items, and products tables
# Calculate total price (price * quantity) for each order
sql_query = """
SELECT orders.order_id, SUM(products.price * line_items.quantity) as total_price
FROM orders
JOIN line_items ON orders.order_id = line_items.order_id
JOIN products ON line_items.product_id = products.product_id
GROUP BY orders.order_id
ORDER BY orders.order_id
LIMIT 5
"""

# Execute the query
cursor.execute(sql_query)
results = cursor.fetchall()

# Print the results
print("Order ID | Total Price")
print("-" * 30)
for row in results:
    order_id, total_price = row
    print(f"{order_id:8} | ${total_price:,.2f}")

print("\n" + "=" * 50 + "\n")

# Task 2: Understanding Subqueries
# For each customer, find the average price of their orders

# SQL query using a subquery to calculate order totals, then average by customer
sql_query_2 = """
SELECT customers.customer_name, AVG(order_totals.total_price) AS average_total_price
FROM customers
LEFT JOIN (
    SELECT orders.customer_id AS customer_id_b, SUM(products.price * line_items.quantity) AS total_price
    FROM orders
    JOIN line_items ON orders.order_id = line_items.order_id
    JOIN products ON line_items.product_id = products.product_id
    GROUP BY orders.order_id, orders.customer_id
) AS order_totals ON customers.customer_id = order_totals.customer_id_b
GROUP BY customers.customer_id, customers.customer_name
ORDER BY customers.customer_name
"""

# Execute the query
cursor.execute(sql_query_2)
results_2 = cursor.fetchall()

# Print the results
print("Customer Name                    | Average Order Price")
print("-" * 60)
for row in results_2:
    customer_name, avg_price = row
    if avg_price is not None:
        print(f"{customer_name:32} | ${avg_price:,.2f}")
    else:
        print(f"{customer_name:32} | No orders")

print("\n" + "=" * 50 + "\n")

# Task 3: An Insert Transaction Based on Data
# Create a new order for "Perez and Sons" with employee "Miranda Harris"
# Order 10 of each of the 5 least expensive products

# Step 1: Get customer_id for "Perez and Sons"
cursor.execute("""
SELECT customer_id FROM customers WHERE customer_name = 'Perez and Sons'
""")
customer_id = cursor.fetchone()[0]

# Step 2: Get employee_id for "Miranda Harris"
cursor.execute("""
SELECT employee_id FROM employees WHERE first_name = 'Miranda' AND last_name = 'Harris'
""")
employee_id = cursor.fetchone()[0]

# Step 3: Get the 5 least expensive products
cursor.execute("""
SELECT product_id FROM products ORDER BY price ASC LIMIT 5
""")
product_ids = [row[0] for row in cursor.fetchall()]

# Step 4: Begin transaction and create order with line items
try:
    # Begin transaction
    conn.execute("BEGIN TRANSACTION")
    
    # Insert the order record and get the order_id back
    cursor.execute("""
    INSERT INTO orders (customer_id, employee_id, date)
    VALUES (?, ?, date('now'))
    RETURNING order_id
    """, (customer_id, employee_id))
    
    order_id = cursor.fetchone()[0]
    
    # Insert 5 line_item records (10 of each product)
    for product_id in product_ids:
        cursor.execute("""
        INSERT INTO line_items (order_id, product_id, quantity)
        VALUES (?, ?, 10)
        """, (order_id, product_id))
    
    # Commit the transaction
    conn.commit()
    
    print(f"Successfully created order {order_id} for Perez and Sons")
    print(f"Customer ID: {customer_id}, Employee ID: {employee_id}")
    
    # Step 5: Print the line items with product names
    cursor.execute("""
    SELECT line_items.line_item_id, line_items.quantity, products.product_name
    FROM line_items
    JOIN products ON line_items.product_id = products.product_id
    WHERE line_items.order_id = ?
    ORDER BY line_items.line_item_id
    """, (order_id,))
    
    line_items_results = cursor.fetchall()
    
    print("\nLine Item ID | Quantity | Product Name")
    print("-" * 60)
    for row in line_items_results:
        line_item_id, quantity, product_name = row
        print(f"{line_item_id:12} | {quantity:8} | {product_name}")
    
except Exception as e:
    # Rollback on error
    conn.rollback()
    print(f"Error creating order: {e}")

print("\n" + "=" * 50 + "\n")

# Task 4: Aggregation with HAVING
# Find all employees associated with more than 5 orders

# SQL query to join employees and orders, count orders per employee
# Filter for employees with more than 5 orders using HAVING
sql_query_4 = """
SELECT employees.employee_id, employees.first_name, employees.last_name, COUNT(orders.order_id) as order_count
FROM employees
JOIN orders ON employees.employee_id = orders.employee_id
GROUP BY employees.employee_id, employees.first_name, employees.last_name
HAVING COUNT(orders.order_id) > 5
ORDER BY order_count DESC
"""

# Execute the query
cursor.execute(sql_query_4)
results_4 = cursor.fetchall()

# Print the results
print("Employees with More Than 5 Orders:")
print("Employee ID | First Name  | Last Name   | Order Count")
print("-" * 60)
for row in results_4:
    employee_id, first_name, last_name, order_count = row
    print(f"{employee_id:11} | {first_name:11} | {last_name:11} | {order_count:11}")

# Close the database connection
conn.close()
