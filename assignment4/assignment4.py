import pandas as pd
import numpy as np

# Task 1: Introduction to Pandas - Creating and Manipulating DataFrames

# Creating a DataFrame from a dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}

task1_data_frame = pd.DataFrame(data)
print("Step 1 - Original DataFrame:")
print(task1_data_frame)
print()

# Adding a new Salary column
task1_with_salary = task1_data_frame.copy()
task1_with_salary['Salary'] = [70000, 80000, 90000]
print("Step 2 - DataFrame with Salary column:")
print(task1_with_salary)
print()

# Incrementing Age by 1 for everyone
task1_older = task1_with_salary.copy()
task1_older['Age'] = task1_older['Age'] + 1
print("Step 3 - DataFrame with incremented Age:")
print(task1_older)
print()

# Saving to CSV without index
task1_older.to_csv('employees.csv', index=False)
print("Step 4 - Saved to employees.csv")
print()

# Task 2: Loading Data from CSV and JSON

# Reading the CSV file I just created
task2_employees = pd.read_csv('employees.csv')
print("Task 2 - Step 1: DataFrame loaded from CSV:")
print(task2_employees)
print()

# Creating a JSON file with additional employees
additional_employees_data = {
    'Name': ['Eve', 'Frank'],
    'Age': [28, 40],
    'City': ['Miami', 'Seattle'],
    'Salary': [60000, 95000]
}
additional_df = pd.DataFrame(additional_employees_data)
additional_df.to_json('additional_employees.json', orient='columns')

# Loading the JSON file
json_employees = pd.read_json('additional_employees.json')
print("Task 2 - Step 2: DataFrame loaded from JSON:")
print(json_employees)
print()

# Combining both DataFrames
more_employees = pd.concat([task2_employees, json_employees], ignore_index=True)
print("Task 2 - Step 3: Combined DataFrame:")
print(more_employees)
print()

# Task 3: Data Inspection - Using Head, Tail, and Info Methods

# Getting the first three rows
first_three = more_employees.head(3)
print("Task 3 - Step 1: First three rows using head():")
print(first_three)
print()

# Getting the last two rows
last_two = more_employees.tail(2)
print("Task 3 - Step 2: Last two rows using tail():")
print(last_two)
print()

# Checking the shape (rows, columns)
employee_shape = more_employees.shape
print("Task 3 - Step 3: Shape of the DataFrame:")
print(employee_shape)
print()

# Getting summary information about the DataFrame
print("Task 3 - Step 4: DataFrame info:")
more_employees.info()
print()

# Task 4: Data Cleaning

# Loading the dirty data
dirty_data = pd.read_csv('dirty_data.csv')
print("Task 4 - Step 1: Original dirty data:")
print(dirty_data)
print()

# Making a copy to work with
clean_data = dirty_data.copy()

# Removing duplicate rows
clean_data.drop_duplicates(inplace=True)
print("Task 4 - Step 3: After removing duplicates:")
print(clean_data)
print()

# Converting Age to numeric (handles 'NaN' strings)
clean_data['Age'] = pd.to_numeric(clean_data['Age'], errors='coerce')
print("Task 4 - Step 4: After converting Age to numeric:")
print(clean_data)
print()

# Replacing salary placeholders and converting to numeric
clean_data['Salary'] = clean_data['Salary'].replace(['unknown', 'n/a'], pd.NA)
clean_data['Salary'] = pd.to_numeric(clean_data['Salary'], errors='coerce')
print("Task 4 - Step 5: After converting Salary to numeric:")
print(clean_data)
print()

# Filling missing values - Age with mean, Salary with median
clean_data['Age'] = clean_data['Age'].fillna(clean_data['Age'].mean())
clean_data['Salary'] = clean_data['Salary'].fillna(clean_data['Salary'].median())
print("Task 4 - Step 6: After filling missing values:")
print(clean_data)
print()

# Converting Hire Date to datetime (handles mixed formats)
clean_data['Hire Date'] = pd.to_datetime(clean_data['Hire Date'], format='mixed', errors='coerce')
print("Task 4 - Step 7: After converting Hire Date to datetime:")
print(clean_data)
print()

# Cleaning up text columns - stripping whitespace and standardizing
clean_data['Name'] = clean_data['Name'].str.strip()
clean_data['Department'] = clean_data['Department'].str.strip().str.upper()
print("Task 4 - Step 8: After cleaning Name and Department:")
print(clean_data)
print()

