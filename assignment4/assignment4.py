import pandas as pd

# Create df1 with employee data
data1 = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 40, 30],
    'Salary': [50000, 60000, 70000, 80000, 55000]
}
df1 = pd.DataFrame(data1)

# Create df2 with another set of employee data
data2 = {
    'Name': ['Frank', 'Grace', 'Helen', 'Ian', 'Jack'],
    'Age': [28, 33, 35, 29, 40],
    'Salary': [52000, 58000, 72000, 61000, 85000]
}
df2 = pd.DataFrame(data2)

# Create df3 with different employee data
data3 = {
    'Name': ['Frank', 'Helen', 'Ian', 'Hima', 'Chaka'],
    'Age': [17, 93, 12, 57, 106],
    'Favorite Color': ['blue', 'pink', 'burgundy', 'red', 'turquoise']
}
df3 = pd.DataFrame(data3)

# Display each DataFrame
print("DataFrame 1 (df1):")
print(df1)
print("\n" + "="*50 + "\n")

print("DataFrame 2 (df2):")
print(df2)
print("\n" + "="*50 + "\n")

print("DataFrame 3 (df3):")
print(df3)
