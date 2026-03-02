# CTD Assignment 11: Diabetes Health Indicators

**Dataset:** Diabetes Health Indicators Dataset (Alex Teboul, Kaggle)  
**Source:** CDC BRFSS 2015

**File:** `diabetes_012_health_indicators_BRFSS2015.csv`

---

## Task 1: Data Understanding

Key columns to interpret plots correctly:

| Column | Values | Meaning |
|--------|--------|--------|
| **Diabetes_012** | 0, 1, 2 | 0 = no diabetes, 1 = prediabetes, 2 = diabetes |
| **GenHlth** | 1–5 | 1 = excellent, 5 = poor (**higher = worse**) |
| **PhysHlth** | 0–30 | Days in past month physical health was not good (**higher = worse**) |
| **MentHlth** | 0–30 | Days in past month mental health was not good (**higher = worse**) |
| **Age** | 1–13 | 13 age buckets from 18–24 (1) to 80+ (13) |

*See `DATA_UNDERSTANDING.md` for full column reference.*

---

### Cell: Task 1 code

```python
# Task 1: Verify key column meanings with the loaded data
import pandas as pd
import os

# Determine path: Kaggle vs local
if os.path.exists('/kaggle/input'):
    base_path = "/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/"
else:
    base_path = ""  # Same folder as notebook (assignment11/)

diabetes = pd.read_csv(base_path + "diabetes_012_health_indicators_BRFSS2015.csv")

print("Key columns - unique values:")
for col in ['Diabetes_012', 'GenHlth', 'PhysHlth', 'MentHlth', 'Age']:
    print(f"  {col}: {sorted(diabetes[col].dropna().unique()[:10])}{'...' if len(diabetes[col].unique()) > 10 else ''}")
```

---

## Task 2: Creating the Notebook and Loading Data

1. Create Kaggle Notebook "CTD_Assignment_11"
2. Add "Diabetes Health Indicators Dataset"
3. Run to get filenames
4. Load the file with "diabetes_012" in the name
5. Print first 5 lines

---

### Cell: List files

```python
# List available files (Kaggle) or use local file
import os

if os.path.exists('/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/'):
    for f in os.listdir('/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/'):
        print(f'/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/{f}')
else:
    print('Local file: diabetes_012_health_indicators_BRFSS2015.csv')
```

---

### Cell: Load and print first 5 lines

```python
# Load the file with "diabetes_012" in the name into a diabetes DataFrame
import pandas as pd
import os

if os.path.exists('/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/'):
    base_path = "/kaggle/input/datasets/alexteboul/diabetes-health-indicators-dataset/"
else:
    base_path = ""

diabetes = pd.read_csv(base_path + "diabetes_012_health_indicators_BRFSS2015.csv")

# Print the first 5 lines of the DataFrame
print(diabetes.head())
```

---

## TASK 3: A Histogram For Age Distributions

Use Matplotlib to create a histogram of age distributions in the diabetes DataFrame, where the X axis is "Age" and the Y axis is "Count". Give the plot a meaningful title, and give the axes meaningful labels.

Show the plot to see if it is as you expect.

### Cell: Histogram code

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

## TASK 4: General Health over Time

Create a health_by_age DataFrame, using groupby() on the diabetes DataFrame. Group by age. Aggregate the GenHlth column using mean.

Add a column called "Health" to the resulting DataFrame. The value of this should be 5 minus the GenHlth column. It is usually more meaningful to have high values mean good and low values mean bad.

Sort health_by_age by the index. (You use the sort_index() method.) The index for this DataFrame is "Age", because of the groupby().

Use Matplotlib to create a line plot where the X axis is "Age" (the index) and the Y axis is "Health". Add a meaningful title and axes labels.

Show the plot. It's kind of a sad story.

### Cell: General Health over Time code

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

## TASK 5: A Heat Map of All Columns

Create a correlation matrix called diabetes_corr for all columns.

Use Seaborn to create a heat map from the correlation matrix. Note: It appears that Seaborn uses some Python deprecated features, so you will see warning messages. You can ignore these.

Show the heat map.

### Cell: Heat map code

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

## TASK 6: Subset Heat Maps

Create a subset correlation matrix (Diabetes_012, HeartDiseaseorAttack, GenHlth). Sort by Diabetes_012, show heatmaps for first 10 and last 10 rows. Sort by GenHlth, show heatmaps for first 10 and last 10 rows. Add markdown describing the most consequential factors.

### Cell: Subset heat maps code

```python
diabetes_corr_subset = diabetes_corr[['Diabetes_012', 'HeartDiseaseorAttack', 'GenHlth']].copy()
diabetes_corr_subset = diabetes_corr_subset.sort_values('Diabetes_012', ascending=False)
# ... (4 heatmaps: Diabetes first/last 10, GenHlth first/last 10)
```

### Observations

**For Diabetes:** GenHlth, PhysHlth, MentHlth, HighBP, HighChol, BMI, DiffWalk, and HeartDiseaseorAttack are most strongly correlated. **Protective factors:** PhysActivity, Income, Education, Veggies/Fruits.

---

## TASK 7: A Pair Plot: BMI vs. Age

Pair plot for BMI and Age with hue=Diabetes_012, palette ['#FF5733', '#33FF57', '#3357FF']. Then use qcut() for 10 BMI quantiles, add to diabetes, and plot Age vs BMI_Quantiles.
