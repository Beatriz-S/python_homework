"""
Task 1: Practice Pivot Tables
Working with Ecommerce Consumer Behavior dataset

Note: This code is designed to be run in a Kaggle notebook after the
initial setup code that comes with the notebook template.
"""

# The imports and file listing code from Kaggle's template should run first
# That will show you the exact file path. Based on the dataset name,
# it should be something like:
# /kaggle/input/ecommerce-consumer-behavior/ecommerce_consumer_behavior.csv

# Step 1: Read the dataset into a DataFrame called ecommerce
# First, let's see what files are available
import os
print("Available input files:")
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        full_path = os.path.join(dirname, filename)
        print(full_path)

# Based on the output above, the correct path is:
file_path = ('/kaggle/input/ecommerce-consumer-behavior-analysis-data/'
             'Ecommerce_Consumer_Behavior_Analysis_Data.csv')
ecommerce = pd.read_csv(file_path)

# Step 2: Print first 5 rows to see what the data looks like
print("First 5 rows of the dataset:")
print(ecommerce.head())
print("\n" + "="*80 + "\n")

# Step 3: Convert Purchase_Amount from string to float
# Remove the dollar sign and convert to float
print("Original Purchase_Amount column (first 5):")
print(ecommerce['Purchase_Amount'].head())

ecommerce['Purchase_Amount'] = (ecommerce['Purchase_Amount']
                                .str.replace('$', '')
                                .astype(float))

print("\nAfter converting Purchase_Amount to float:")
print(ecommerce['Purchase_Amount'].head())
print(f"Data type: {ecommerce['Purchase_Amount'].dtype}")
print("\n" + "="*80 + "\n")

# Step 4: Create "buying_patterns" pivot table
# Index: Purchase_Category
# Columns: Gender and Income_Level
# Values: Sum of Purchase_Amount
buying_patterns = pd.pivot_table(
    ecommerce,
    index='Purchase_Category',
    columns=['Gender', 'Income_Level'],
    values='Purchase_Amount',
    aggfunc='sum'
)

print("Buying Patterns Pivot Table:")
print(buying_patterns)
print("\n" + "="*80 + "\n")

# Step 5: Create "demographics" pivot table
# Index: Income_Level and Education_Level (two levels)
# Columns: Marital_Status
# Values: Count of Customer_ID
demographics = pd.pivot_table(
    ecommerce,
    index=['Income_Level', 'Education_Level'],
    columns='Marital_Status',
    values='Customer_ID',
    aggfunc='count'
)

print("Demographics Pivot Table:")
print(demographics)


# =============================================================================
# Task 2: Practice apply()
# Working with AI-Powered Job Recommendations dataset
# =============================================================================

# Step 1: Find and read the job recommendations file
print("\n" + "="*80)
print("TASK 2: AI-Powered Job Recommendations")
print("="*80 + "\n")

# List files to find the correct path for job recommendations
print("Looking for job recommendations dataset...")
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        full_path = os.path.join(dirname, filename)
        # Only show paths that might be job-related
        if 'job' in dirname.lower() or 'job' in filename.lower():
            print(full_path)

print("\n")

# Update this path based on the output above
# Look for the AI-Powered Job Recommendations file
job_file_path = ('/kaggle/input/ai-powered-job-recommendations/'
                 'job_recommendations.csv')
jobs = pd.read_csv(job_file_path)

# Step 2: Print first 10 rows to see the column names
print("First 10 rows of the jobs dataset:")
print(jobs.head(10))
print("\n" + "="*80 + "\n")

# Step 3: Use apply() to create 'Check These Out' column
# Conditions: Entry level, salary >= 70000, requires both SQL and Python


def check_job(row):
    """
    Check if a job meets the criteria:
    - Entry level
    - Salary >= 70000
    - Requires both SQL and Python
    """
    # Check if entry level (assuming column name like 'Experience_Level'
    # or 'Level' - adjust based on actual column names)
    is_entry = False
    if 'Experience_Level' in row.index:
        is_entry = str(row['Experience_Level']).lower() == 'entry level'
    elif 'Level' in row.index:
        is_entry = str(row['Level']).lower() == 'entry level'
    elif 'Job_Level' in row.index:
        is_entry = str(row['Job_Level']).lower() == 'entry level'

    # Check salary >= 70000 (adjust column name if needed)
    has_salary = False
    if 'Salary' in row.index:
        has_salary = row['Salary'] >= 70000
    elif 'Annual_Salary' in row.index:
        has_salary = row['Annual_Salary'] >= 70000

    # Check for SQL and Python requirements
    # (adjust column name - might be 'Skills', 'Required_Skills', etc.)
    has_skills = False
    if 'Skills' in row.index:
        skills_str = str(row['Skills']).lower()
        has_skills = 'sql' in skills_str and 'python' in skills_str
    elif 'Required_Skills' in row.index:
        skills_str = str(row['Required_Skills']).lower()
        has_skills = 'sql' in skills_str and 'python' in skills_str
    elif 'Skills_Required' in row.index:
        skills_str = str(row['Skills_Required']).lower()
        has_skills = 'sql' in skills_str and 'python' in skills_str

    # Return "Yes" if all conditions met, "No" otherwise
    if is_entry and has_salary and has_skills:
        return "Yes"
    else:
        return "No"


jobs['Check These Out'] = jobs.apply(check_job, axis=1)

print("Sample of jobs with 'Check These Out' column:")
print(jobs[['Check These Out']].head(10))
print("\n" + "="*80 + "\n")

# Step 4: Create my_jobs DataFrame with only 'Yes' values
my_jobs = jobs[jobs['Check These Out'] == 'Yes']

print("Jobs that meet the criteria (first 10):")
print(my_jobs.head(10))
print(f"\nTotal jobs that meet criteria: {len(my_jobs)}")
print(f"Total jobs in dataset: {len(jobs)}")


# =============================================================================
# Task 3: Handling Missing Data
# Working with Code the Dream Lesson 5 dataset
# =============================================================================

print("\n" + "="*80)
print("TASK 3: Handling Missing Data")
print("="*80 + "\n")

# Step 1: Find and read the "code the dream lesson 5" dataset
print("Looking for Code the Dream Lesson 5 dataset...")
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        full_path = os.path.join(dirname, filename)
        # Only show paths that might be related to lesson 5
        if 'lesson' in dirname.lower() or 'lesson' in filename.lower():
            print(full_path)

print("\n")

# Update this path based on the output above
df_file_path = '/kaggle/input/code-the-dream-lesson-5/lesson5_data.csv'
df = pd.read_csv(df_file_path)

# Step 2: Print the original DataFrame
print("Original DataFrame:")
print(df)
print("\n" + "="*80 + "\n")

# Step 3: Create df1 using dropna() and compare with df
df1 = df.dropna()

print("DataFrame info BEFORE dropna():")
print(f"Number of rows: {len(df)}")
print("Missing values per column:")
print(df.isnull().sum())
print("\n")

print("DataFrame info AFTER dropna():")
print(f"Number of rows: {len(df1)}")
print("Missing values per column:")
print(df1.isnull().sum())
print("\n" + "="*80 + "\n")

# Step 4: Replace missing values using fillna()
print("Replacing missing values using fillna()...")

# Replace missing 'Name' values with 'Unknown'
df['Name'] = df['Name'].fillna('Unknown')

# Replace missing 'Age' values with the mean of the 'Age' column
df['Age'] = df['Age'].fillna(df['Age'].mean())

# Replace missing 'Salary' values with the median of the 'Salary' column
df['Salary'] = df['Salary'].fillna(df['Salary'].median())

# Replace missing 'Join Date' values with '2020-01-01'
df['Join Date'] = df['Join Date'].fillna('2020-01-01')

print("After fillna():")
print(df)
print("\nMissing values per column after fillna():")
print(df.isnull().sum())
print("\n" + "="*80 + "\n")

# Step 5: Remove rows with missing values and save to df2
# Only 'City' column should have missing values at this point
df2 = df.dropna()

# Reset the index
df2 = df2.reset_index(drop=True)

print("After dropna() and reset_index():")
print(df2)
print("\n" + "="*80 + "\n")

# Step 6: Convert 'Age' column to integer type
df2['Age'] = df2['Age'].astype(int)

print("After converting Age to integer:")
print(df2)
print("\nData types:")
print(df2.dtypes)
print("\n" + "="*80 + "\n")

print("Final df2 DataFrame:")
print(df2)


# =============================================================================
# Task 4: Data Transformation
# Working with Code The Dream Eclipses dataset
# =============================================================================

print("\n" + "="*80)
print("TASK 4: Data Transformation - Convert Data Types")
print("="*80 + "\n")

# Step 1: Find and read the "Code The Dream Eclipses" dataset
print("Looking for Code The Dream Eclipses dataset...")
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        full_path = os.path.join(dirname, filename)
        # Only show paths that might be related to eclipses
        if 'eclipse' in dirname.lower() or 'eclipse' in filename.lower():
            print(full_path)

print("\n")

# Step 2: Load the CSV file with "|" separator
# Update this path based on the output above
df3_file_path = '/kaggle/input/code-the-dream-eclipses/eclipses.csv'
df3 = pd.read_csv(df3_file_path, sep='|')

# Step 3: Print df3.info() and first 5 rows
print("DataFrame info:")
print(df3.info())
print("\n" + "="*80 + "\n")

print("First 5 rows of df3:")
print(df3.head())
print("\n" + "="*80 + "\n")

# Step 4: Attempt to convert 'Date' column to datetime (will show error)
print("Attempting to convert 'Date' column to datetime...")
print("Note: This will show an error for invalid dates\n")

try:
    df3['Date'] = pd.to_datetime(df3['Date'])
    print("Conversion successful (no errors)")
except Exception as e:
    print(f"Error occurred: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    print("\n" + "="*80 + "\n")

# Step 5: Convert with errors='coerce'
print("Converting 'Date' column with errors='coerce'...")
df3['Date'] = pd.to_datetime(df3['Date'], errors='coerce')
print("Conversion complete!")
print("\n" + "="*80 + "\n")

# Step 6: Print first 20 lines to examine converted dates
print("First 20 rows after datetime conversion:")
print(df3.head(20))
print("\n")
print("Note: Invalid dates are converted to NaT (Not a Time)")
print("\nMissing values in Date column:")
print(f"Number of NaT values: {df3['Date'].isna().sum()}")


# =============================================================================
# Task 5: Removing Duplicates
# =============================================================================

print("\n" + "="*80)
print("TASK 5: Removing Duplicates")
print("="*80 + "\n")

# Step 1: Print df3.info()
print("DataFrame info before removing duplicates:")
print(df3.info())
print("\n" + "="*80 + "\n")

# Step 2: Use duplicated() method to identify duplicate rows
duplicate_series = df3.duplicated()

print("Duplicate series created")
print(f"Type: {type(duplicate_series)}")
print("\n" + "="*80 + "\n")

# Step 3: Print first 10 duplicated entries
print("First 10 duplicate entries:")
print(duplicate_series[duplicate_series].head(10))
print("\n" + "="*80 + "\n")

# Step 4: Print value_counts() to see how many duplicates
print("Count of duplicates vs non-duplicates:")
print(duplicate_series.value_counts())
print(f"\nTotal duplicate rows: {duplicate_series.sum()}")
print(f"Total unique rows: {(~duplicate_series).sum()}")
print("\n" + "="*80 + "\n")

# Step 5: Remove duplicate rows using drop_duplicates()
print("Removing duplicates using drop_duplicates()...")
df3 = df3.drop_duplicates()
print("Duplicates removed!")
print("\n" + "="*80 + "\n")

# Step 6: Print info() for the updated DataFrame
print("DataFrame info after removing duplicates:")
print(df3.info())
print("\n")
print("Note: By default, drop_duplicates() keeps the first occurrence")
print("of each duplicate row.")


# =============================================================================
# Task 6: Handling Outliers
# =============================================================================

print("\n" + "="*80)
print("TASK 6: Handling Outliers")
print("="*80 + "\n")

# Note: Using df2 from Task 3
print("Working with df2 from Task 3")
print("\ndf2 before handling outliers:")
print(df2)
print("\n" + "="*80 + "\n")

# Step 1: Check for outliers in the 'Age' column
# Outliers are values > 100 or < 0
print("Checking for outliers in 'Age' column...")
print("Age column statistics:")
print(df2['Age'].describe())
print("\n")

outliers_mask = (df2['Age'] > 100) | (df2['Age'] < 0)
num_outliers = outliers_mask.sum()

print(f"Number of outliers (Age > 100 or Age < 0): {num_outliers}")

if num_outliers > 0:
    print("\nOutlier values:")
    print(df2[outliers_mask]['Age'])
print("\n" + "="*80 + "\n")

# Step 2: Calculate median of the 'Age' column
age_median = df2['Age'].median()
print(f"Median of Age column: {age_median}")
print("\n" + "="*80 + "\n")

# Step 3: Replace outliers with the median
print("Replacing outliers with median...")
df2.loc[outliers_mask, 'Age'] = age_median

print("Outliers replaced!")
print("\n" + "="*80 + "\n")

# Step 4: Print the updated DataFrame
print("df2 after handling outliers:")
print(df2)
print("\n")
print("Age column statistics after handling outliers:")
print(df2['Age'].describe())
print("\n")
print("Note: Outliers can also be identified using statistical methods")
print("like the Interquartile Range (IQR) or Z-scores, but for this")
print("task we used a simple threshold (Age > 100 or Age < 0).")


# =============================================================================
# Task 7: Standardizing Data
# =============================================================================

print("\n" + "="*80)
print("TASK 7: Standardizing Data")
print("="*80 + "\n")

# Note: For this task, we'll use df from Task 3 (before creating df2)
# We need to recreate df with the original data for demonstration purposes
# However, since we already modified df, let's work with what we have

# Part 1: Standardize the 'Name' column
print("Part 1: Standardizing the 'Name' column")
print("-" * 80)
print("\ndf before standardizing Name column:")
print(df[['Name']])
print("\n")

# Convert to lowercase and trim whitespace
df['Name'] = df['Name'].str.lower().str.strip()

print("df after standardizing Name column (lowercase and trimmed):")
print(df[['Name']])
print("\n" + "="*80 + "\n")

# Part 2: Standardize the 'City' column
print("Part 2: Standardizing the 'City' column")
print("-" * 80)
print("\ndf before standardizing City column:")
print(df)
print("\n")

# Find variations in the City name
print("City name variations (count of names per city):")
print(df.groupby('City').agg({'Name': 'count'}))
print("\n")

# Replace variations like 'NYC' with 'New York' and 'LA' with 'Los Angeles'
print("Replacing city name variations...")

# Create a mapping for city name replacements
city_replacements = {
    'NYC': 'New York',
    'nyc': 'New York',
    'LA': 'Los Angeles',
    'la': 'Los Angeles',
    'L.A.': 'Los Angeles'
}

# Apply replacements
df['City'] = df['City'].replace(city_replacements)

print("City name variations replaced!")
print("\n")

print("df after standardizing City column:")
print(df)
print("\n")

print("City name variations after standardization:")
print(df.groupby('City').agg({'Name': 'count'}))
print("\n" + "="*80 + "\n")

print("Standardization complete!")


# =============================================================================
# Task 8: Validating Data Ranges
# =============================================================================

print("\n" + "="*80)
print("TASK 8: Validating Data Ranges")
print("="*80 + "\n")

# Ensure the 'Age' column contains values within valid range (18 to 65)
print("Validating Age column (valid range: 18 to 65)")
print("-" * 80)
print("\ndf before validating Age range:")
print(df)
print("\n")

print("Age column statistics before validation:")
print(df['Age'].describe())
print("\n")

# Check for invalid ages
invalid_ages_mask = (df['Age'] < 18) | (df['Age'] > 65)
num_invalid = invalid_ages_mask.sum()
print(f"Number of invalid ages (< 18 or > 65): {num_invalid}")

if num_invalid > 0:
    print("\nInvalid age values:")
    print(df[invalid_ages_mask][['Name', 'Age']])
print("\n" + "="*80 + "\n")

# Step 1: Replace invalid ages with NaN
print("Replacing invalid ages with NaN...")
df.loc[invalid_ages_mask, 'Age'] = np.nan

print("Invalid ages replaced with NaN!")
print("\ndf after replacing invalid ages with NaN:")
print(df)
print("\n")

print("Missing values in Age column:")
print(f"Number of NaN values: {df['Age'].isna().sum()}")
print("\n" + "="*80 + "\n")

# Step 2: Fill NaN values with the median of the Age column
print("Filling NaN values with the median of Age column...")
age_median = df['Age'].median()
print(f"Median of Age column (excluding NaN): {age_median}")
print("\n")

df['Age'] = df['Age'].fillna(age_median)

print("NaN values filled with median!")
print("\ndf after filling NaN values:")
print(df)
print("\n")

print("Age column statistics after validation and filling:")
print(df['Age'].describe())
print("\n" + "="*80 + "\n")

print("Data range validation complete!")
print("\nExplanation: Validating data ranges ensures that your data is")
print("consistent and suitable for analysis or modeling.")
