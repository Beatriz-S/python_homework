import sqlite3
import pandas as pd

# Task 5: Read Data into a DataFrame

# Connect to the lesson database
conn = sqlite3.connect('../db/lesson.db')

# Read data from JOIN of line_items and products tables
query = """
    SELECT line_items.line_item_id, 
           line_items.quantity, 
           line_items.product_id, 
           products.product_name, 
           products.price
    FROM line_items
    JOIN products ON line_items.product_id = products.product_id
"""

df = pd.read_sql_query(query, conn)

print("--- Step 1: First 5 lines of DataFrame ---")
print(df.head())

# Add a 'total' column (quantity * price)
df['total'] = df['quantity'] * df['price']

print("\n--- Step 2: First 5 lines with 'total' column ---")
print(df.head())

# Group by product_id and aggregate
grouped_df = df.groupby('product_id').agg({
    'line_item_id': 'count',
    'total': 'sum',
    'product_name': 'first'
})

print("\n--- Step 3: First 5 lines of grouped DataFrame ---")
print(grouped_df.head())

# Sort by product_name
grouped_df = grouped_df.sort_values('product_name')

print("\n--- Step 4: Sorted by product_name ---")
print(grouped_df)

# Write to CSV file
grouped_df.to_csv('order_summary.csv')

print("\n--- Step 5: DataFrame written to order_summary.csv ---")

# Close the connection
conn.close()
