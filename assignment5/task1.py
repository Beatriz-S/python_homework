import pandas as pd
import numpy as np

# Task 1: Data Selection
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

# Task 2: Data Aggregation
print("\n" + "="*50)
print("Task 2: Data Aggregation")
print("="*50 + "\n")

# Group df1 by 'Age' and aggregate 'Salary'
print("Grouping df1 by 'Age' and aggregating 'Salary':\n")
aggregated_data = df1.groupby('Age')['Salary'].agg(['mean', 'sum', 'count'])

# Display the aggregated results
print(aggregated_data)
print("\n" + "="*50 + "\n")

# Alternative: Show with more descriptive column names
print("Same data with descriptive column names:\n")
aggregated_data_renamed = df1.groupby('Age')['Salary'].agg(
    Mean_Salary='mean',
    Total_Salary='sum',
    Employee_Count='count'
)
print(aggregated_data_renamed)

# Task 3: Merging and Joining DataFrames
print("\n" + "="*50)
print("Task 3: Merging and Joining DataFrames")
print("="*50 + "\n")

# Merge df1 and df3 on 'Name' column using outer merge
print("Step 1: Merge df1 and df3 with outer merge on 'Name':\n")
df_1_3_merged = pd.merge(df1, df3, on='Name', how='outer',
                         suffixes=['_left', '_right'])
print(df_1_3_merged)
print("\n" + "="*50 + "\n")

# Transform 'Salary' column to replace NaN with 15000
print("Step 2: Replace NaN in 'Salary' with starting salary of 15000:\n")
df_1_3_merged['Salary'] = df_1_3_merged['Salary'].fillna(15000)
print(df_1_3_merged)
print("\n" + "="*50 + "\n")

# Transform 'Favorite Color' column to replace NaN with 'yellow'
print("Step 3: Replace NaN in 'Favorite Color' with 'yellow':\n")
df_1_3_merged['Favorite Color'] = (
    df_1_3_merged['Favorite Color'].fillna('yellow')
)
print(df_1_3_merged)
print("\n" + "="*50 + "\n")

# Create new 'Age' column using np.where()
print("Step 4: Create new 'Age' column combining Age_left and Age_right:\n")
df_1_3_merged['Age'] = np.where(
    df_1_3_merged['Age_left'].notna(),
    df_1_3_merged['Age_left'],
    df_1_3_merged['Age_right']
)
print(df_1_3_merged)
print("\n" + "="*50 + "\n")

# Drop 'Age_left' and 'Age_right' columns
print("Step 5: Drop 'Age_left' and 'Age_right' columns:\n")
df_1_3_merged = df_1_3_merged.drop(columns=['Age_left', 'Age_right'])
print(df_1_3_merged)
print("\n" + "="*50 + "\n")

# Use the Join Method
print("Step 6: Using the Join Method:\n")
print("Create df1_b and df3_b with 'Name' as index:\n")

# Create new DataFrames with 'Name' as index
df1_b = df1.set_index('Name')
df3_b = df3.set_index('Name')

print("df1_b:")
print(df1_b)
print("\ndf3_b:")
print(df3_b)
print("\n" + "="*50 + "\n")

# Join the DataFrames with outer join
print("Join df1_b and df3_b with outer join:\n")
df_joined = df1_b.join(df3_b, how='outer', lsuffix='_left', rsuffix='_right')
print(df_joined)

# Task 4: Filtering Rows Based on Conditions
print("\n" + "="*50)
print("Task 4: Filtering Rows Based on Conditions")
print("="*50 + "\n")

# Filter rows in df1 where Age is greater than 30
print("Filter rows in df1 where Age > 30:\n")
filtered_df1 = df1[df1['Age'] > 30]
print(filtered_df1)

# Task 5: Sorting Data
print("\n" + "="*50)
print("Task 5: Sorting Data")
print("="*50 + "\n")

# Sort df1 by Salary in descending order
print("Sort df1 by 'Salary' in descending order:\n")
sorted_df1 = df1.sort_values(by='Salary', ascending=False)
print(sorted_df1)

# Task 6: Renaming Columns
print("\n" + "="*50)
print("Task 6: Renaming Columns")
print("="*50 + "\n")

# Rename columns in df1 (without using inplace=True)
print("Rename 'Age' to 'Employee Age' and 'Salary' to 'Employee Salary':\n")
df1_renamed = df1.rename(columns={'Age': 'Employee Age',
                                  'Salary': 'Employee Salary'})
print(df1_renamed)

# Task 7: Data Transformation
print("\n" + "="*50)
print("Task 7: Data Transformation")
print("="*50 + "\n")

# Apply transformation to increase salary by 10%
print("Original df1:")
print(df1)
print("\nIncrease salary by 10% for each employee:\n")
df1['Salary'] = df1['Salary'] * 1.10
print(df1)

# Task 8: Concatenating DataFrames
print("\n" + "="*50)
print("Task 8: Concatenating DataFrames")
print("="*50 + "\n")

# Concatenate df1 and df2
print("Concatenate df1 and df2 (adding rows of df2 to end of df1):\n")
df_concatenated = pd.concat([df1, df2], ignore_index=True)
print(df_concatenated)

# Task 9: Data Wrangling a Kaggle Dataset
print("\n" + "="*50)
print("Task 9: Data Wrangling a Kaggle Dataset")
print("="*50 + "\n")

# Read the CSV file from Kaggle input
football_results = pd.read_csv(
    '/kaggle/input/international-football-results-from-'
    '1872-to-2017/results.csv'
)

# Print the first 5 lines
print("First 5 lines of football_results:")
print(football_results.head())
print("\n" + "="*50 + "\n")

# Create results_1 with selected columns
print("Step 1: Create results_1 with selected columns:\n")
results_1 = football_results[['home_team', 'away_team', 'home_score',
                              'away_score', 'date']]
print(results_1.head())
print("\n" + "="*50 + "\n")

# Create results_2 (home teams perspective)
print("Step 2: Create results_2 (home teams perspective):\n")
results_2 = results_1.rename(columns={
    'home_team': 'team',
    'away_team': 'opponent',
    'home_score': 'points_for',
    'away_score': 'points_against'
})
print(results_2.head())
print("\n" + "="*50 + "\n")

# Create results_3 (away teams perspective)
print("Step 3: Create results_3 (away teams perspective):\n")
results_3 = results_1.rename(columns={
    'away_team': 'team',
    'home_team': 'opponent',
    'away_score': 'points_for',
    'home_score': 'points_against'
})
print(results_3.head())
print("\n" + "="*50 + "\n")

# Concatenate results_2 and results_3
print("Step 4: Concatenate results_2 and results_3:\n")
football_results = pd.concat([results_2, results_3], ignore_index=True)
print(football_results.head())
print("\n" + "="*50 + "\n")

# Group by team and calculate mean points_against
print("Step 5: Group by 'team' and calculate mean of 'points_against':\n")
points_against = football_results.groupby('team')['points_against'].mean()

# Sort in descending order and display top 10
print("Top 10 teams with worst defense (highest avg points against):\n")
points_against_sorted = points_against.sort_values(ascending=False)
print(points_against_sorted.head(10))
