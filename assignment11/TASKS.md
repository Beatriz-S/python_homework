# Assignment 11: Diabetes Health Indicators - Tasks

---

## Task 1: Data Understanding

In Kaggle, go to the **Datasets** link on the left side of the page.

1. Search for **"Diabetes Health Indicators Dataset"**. You should find one from Alex Teboul.
2. In **Data Explorer** on the right, click on the one that starts with **"diabetes_012"**.
3. We need to understand particular columns:
   - Click on the pulldown for the 22 columns.
   - Click **"Select All"** and then **"Apply"**.
   - Then select **"Column"** from the menu. This explains the meaning of all the columns.
4. Scroll down through the information about each column:
   - **Diabetes_012** can have 3 numeric values (0, 1, 2).
   - **Age** is broken down into 13 buckets.
   - **GenHlth** has values from 1 to 5 — **5 being worst!**
   - **PhysHlth** is the number of days in the past month where the person's physical health was not good — **a high number is bad!**

We can't understand the plots we make unless we know what the data means.

*See `DATA_UNDERSTANDING.md` for a full column reference.*

---

## Task 2: Creating the Notebook and Loading Data

1. Create a Kaggle Notebook called **"CTD_Assignment_11"**.
2. Add the **"Diabetes Health Indicators Dataset"**.
3. Run the first cell so that you get the filenames.
4. Load the one that has **"diabetes_012"** in the name into a `diabetes` DataFrame.
5. Print out the first 5 lines of the DataFrame.

### Example output (filenames):
```
/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/diabetes_binary_5050split_health_indicators_BRFSS2015.csv
/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/diabetes_binary_health_indicators_BRFSS2015.csv
/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/diabetes_012_health_indicators_BRFSS2015.csv
```

### Code to load and display:
```python
import pandas as pd

base_path = "/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/"
diabetes = pd.read_csv(base_path + "diabetes_012_health_indicators_BRFSS2015.csv")

print(diabetes.head())
```

---

## Task 3: A Histogram For Age Distributions

Use Matplotlib to create a histogram of age distributions in the diabetes DataFrame, where the X axis is "Age" and the Y axis is "Count". Give the plot a meaningful title, and give the axes meaningful labels.

Show the plot to see if it is as you expect.

### Code:
```python
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))
plt.hist(diabetes['Age'], bins=13, edgecolor='black', alpha=0.7)
plt.xlabel('Age (1=18-24, 13=80+)')
plt.ylabel('Count')
plt.title('Age Distribution in Diabetes Health Indicators Dataset')
plt.tight_layout()
plt.show()
```

---

## Task 4: General Health over Time

Create a health_by_age DataFrame, using groupby() on the diabetes DataFrame. Group by age. Aggregate the GenHlth column using mean.

Add a column called "Health" to the resulting DataFrame. The value of this should be 5 minus the GenHlth column. It is usually more meaningful to have high values mean good and low values mean bad.

Sort health_by_age by the index. (You use the sort_index() method.) The index for this DataFrame is "Age", because of the groupby().

Use Matplotlib to create a line plot where the X axis is "Age" (the index) and the Y axis is "Health". Add a meaningful title and axes labels.

Show the plot. It's kind of a sad story.

### Code:
```python
# Create health_by_age: group by Age, aggregate GenHlth with mean
health_by_age = diabetes.groupby('Age')['GenHlth'].mean().to_frame()

# Add Health column: 5 - GenHlth (high = good, low = bad)
health_by_age['Health'] = 5 - health_by_age['GenHlth']

# Sort by index (Age)
health_by_age = health_by_age.sort_index()

# Line plot: X = Age (index), Y = Health
plt.figure(figsize=(10, 6))
plt.plot(health_by_age.index, health_by_age['Health'], marker='o', linewidth=2, markersize=8)
plt.xlabel('Age (1=18-24, 13=80+)')
plt.ylabel('Health (5=excellent, 0=poor)')
plt.title('Average General Health by Age Group')
plt.tight_layout()
plt.show()
```

---

## Task 5: A Heat Map of All Columns

Create a correlation matrix called diabetes_corr for all columns.

Use Seaborn to create a heat map from the correlation matrix. Note: It appears that Seaborn uses some Python deprecated features, so you will see warning messages. You can ignore these.

Show the heat map.

### Code:
```python
import seaborn as sns

# Create correlation matrix for all columns
diabetes_corr = diabetes.corr()

# Create heat map
plt.figure(figsize=(14, 12))
sns.heatmap(diabetes_corr, annot=False, cmap='RdBu_r', center=0, square=True)
plt.title('Correlation Heat Map - Diabetes Health Indicators')
plt.tight_layout()
plt.show()
```

---

## Task 6: Subset Heat Maps

Suppose you decide that the data you care about most is in the "Diabetes_012", "HeartDiseaseorAttack", and "GenHlth" columns.

- Create a subset correlation matrix called diabetes_corr_subset, selecting these columns from diabetes_corr.
- Sort this in descending order on the Diabetes_012 column.
- Create a heatmap for the first 10 rows and show it. These are the factors most strongly correlated with diabetes.
- Create a heatmap for the last 10 rows, with an appropriate title, and show it. These are the factors that are negatively correlated (or weakly correlated) with diabetes.
- Sort the matrix again on the "GenHlth" column in descending order, and again show heat maps for the first and last 10 rows.
- Notice the factors that are most consequential for diabetes and health. Add a markdown cell that describes these.

### Code:
```python
# Subset: Diabetes_012, HeartDiseaseorAttack, GenHlth columns
diabetes_corr_subset = diabetes_corr[['Diabetes_012', 'HeartDiseaseorAttack', 'GenHlth']].copy()

# Sort descending on Diabetes_012
diabetes_corr_subset = diabetes_corr_subset.sort_values('Diabetes_012', ascending=False)

# Heatmap: first 10 rows (most strongly correlated with diabetes)
plt.figure(figsize=(8, 6))
sns.heatmap(diabetes_corr_subset.head(10), annot=True, cmap='RdBu_r', center=0, square=True, fmt='.2f')
plt.title('Top 10 Factors Most Strongly Correlated with Diabetes')
plt.tight_layout()
plt.show()

# Heatmap: last 10 rows (negatively or weakly correlated)
plt.figure(figsize=(8, 6))
sns.heatmap(diabetes_corr_subset.tail(10), annot=True, cmap='RdBu_r', center=0, square=True, fmt='.2f')
plt.title('Factors Negatively or Weakly Correlated with Diabetes')
plt.tight_layout()
plt.show()

# Sort descending on GenHlth, then first and last 10 rows
diabetes_corr_subset = diabetes_corr_subset.sort_values('GenHlth', ascending=False)
# ... (heatmaps for GenHlth)
```

---

## Task 7: A Pair Plot: Body Mass Index vs. Age

- Create a pair plot for BMI and Age with hue=Diabetes_012, palette=['#FF5733', '#33FF57', '#3357FF']
- Give descriptive title and show
- Use qcut() to divide BMI into 10 quantiles, add to diabetes DataFrame
- Plot Age vs BMI Quantiles with same hue and descriptive title

### Code:
```python
# Pair plot: BMI vs Age
g = sns.pairplot(diabetes, vars=['BMI', 'Age'], hue='Diabetes_012',
                 palette=['#FF5733', '#33FF57', '#3357FF'])
g.fig.suptitle('BMI vs Age by Diabetes Status', y=1.02)
plt.show()

# Add BMI quantiles, then plot Age vs BMI_Quantiles
diabetes['BMI_Quantiles'] = pd.qcut(diabetes['BMI'], q=10, labels=False, duplicates='drop')
g2 = sns.pairplot(diabetes, vars=['Age', 'BMI_Quantiles'], hue='Diabetes_012',
                  palette=['#FF5733', '#33FF57', '#3357FF'])
g2.fig.suptitle('Age vs BMI Quantiles by Diabetes Status', y=1.02)
plt.show()
```

---
