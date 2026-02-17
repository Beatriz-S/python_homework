"""Assignment 12 Task 1: Employee revenue via SQL and Pandas bar chart."""

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Connect to database (relative to assignment12 folder)
conn = sqlite3.connect("../db/lesson.db")

query = """
SELECT last_name, SUM(price * quantity) AS revenue
FROM employees e
JOIN orders o ON e.employee_id = o.employee_id
JOIN line_items l ON o.order_id = l.order_id
JOIN products p ON l.product_id = p.product_id
GROUP BY e.employee_id;
"""

employee_results = pd.read_sql_query(query, conn)
conn.close()

# Create bar chart using Pandas plotting
ax = employee_results.plot(
    x="last_name",
    y="revenue",
    kind="bar",
    legend=False,
    color="steelblue",
    edgecolor="navy",
    alpha=0.85,
)
ax.set_title("Employee Revenue by Last Name", fontsize=14, fontweight="bold")
ax.set_xlabel("Employee Last Name")
ax.set_ylabel("Revenue ($)")
ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
plt.tight_layout()
plt.show()
