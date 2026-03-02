# Task 1: Data Understanding
## Diabetes Health Indicators Dataset (BRFSS 2015)

**Source:** [Alex Teboul - Kaggle](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)  
**File:** `diabetes_012_health_indicators_BRFSS2015.csv`  
**Original survey:** CDC Behavioral Risk Factor Surveillance System 2015

---

## Target Variable

### **Diabetes_012** (3 numeric values)
| Value | Meaning |
|-------|---------|
| **0** | No diabetes (or only during pregnancy) |
| **1** | Prediabetes |
| **2** | Diabetes |

*Higher values = worse diabetes status. This is a multi-class classification target with class imbalance.*

---

## Key Columns You Need to Interpret Plots

### **GenHlth** (General Health) — Values 1 to 5
| Value | Meaning | Interpretation |
|-------|---------|----------------|
| 1 | Excellent | **Best** |
| 2 | Very good | Good |
| 3 | Good | Fair |
| 4 | Fair | Poor |
| 5 | Poor | **Worst** |

**Important:** 5 = worst health. Higher values = worse self-reported health.

---

### **PhysHlth** (Physical Health Days) — Values 0 to 30
**Number of days in the past 30 days** where the person's physical health was **not good**.

- **0** = 0 days of bad physical health (best)
- **30** = 30 days of bad physical health (worst)

**Important:** Higher values = worse (more days of poor health).

---

### **MentHlth** (Mental Health Days) — Values 0 to 30
**Number of days in the past 30 days** where the person's mental health was **not good**.

- **0** = 0 days of bad mental health (best)
- **30** = 30 days of bad mental health (worst)

**Important:** Higher values = worse (more days of poor mental health).

---

### **Age** — 13 buckets (values 1 to 13)
Age groups from the BRFSS survey (5-year buckets):

| Code | Age Range |
|------|-----------|
| 1 | 18–24 |
| 2 | 25–29 |
| 3 | 30–34 |
| 4 | 35–39 |
| 5 | 40–44 |
| 6 | 45–49 |
| 7 | 50–54 |
| 8 | 55–59 |
| 9 | 60–64 |
| 10 | 65–69 |
| 11 | 70–74 |
| 12 | 75–79 |
| 13 | 80+ |

**Higher code = older age group.**

---

## Binary Columns (0 = No, 1 = Yes)

| Column | Description |
|--------|-------------|
| **HighBP** | High blood pressure |
| **HighChol** | High cholesterol |
| **CholCheck** | Cholesterol check in past 5 years |
| **Smoker** | Smoked at least 100 cigarettes in lifetime |
| **Stroke** | Ever told had a stroke |
| **HeartDiseaseorAttack** | Coronary heart disease or heart attack |
| **PhysActivity** | Physical activity in past 30 days (excluding job) |
| **Fruits** | Consume fruit 1+ times per day |
| **Veggies** | Consume vegetables 1+ times per day |
| **HvyAlcoholConsump** | Heavy alcohol consumption (men: 14+ drinks/week; women: 7+) |
| **AnyHealthcare** | Has any kind of healthcare coverage |
| **NoDocbcCost** | Could not see doctor in past 12 months due to cost |
| **DiffWalk** | Serious difficulty walking or climbing stairs |

---

## Other Columns

| Column | Type | Description |
|--------|------|-------------|
| **BMI** | Integer | Body Mass Index (continuous numeric) |
| **Sex** | Binary | 0 = Female, 1 = Male |
| **Education** | 1–6 | Education level (6 categories) |
| **Income** | 1–8 | Income level (8 categories) |

*For exact Education and Income category labels, check the Kaggle Data Explorer or CDC BRFSS codebook.*

---

## Quick Reference for Plot Interpretation

When reading plots and analyses:

1. **Diabetes_012**: 0 = no diabetes, 1 = prediabetes, 2 = diabetes  
2. **GenHlth**: 1 = excellent, 5 = poor → **higher = worse**  
3. **PhysHlth** & **MentHlth**: 0–30 days of not-good health → **higher = worse**  
4. **Age**: 1–13 = younger to older age groups  

---

## Kaggle Task Reminder

To complete Task 1 in Kaggle:
1. Go to **Datasets** on the left
2. Search for "Diabetes Health Indicators Dataset" (Alex Teboul)
3. In **Data Explorer**, select the file starting with `diabetes_012`
4. Use the column pulldown → **Select All** → **Apply**
5. Select **Column** from the menu to view full descriptions
6. Scroll through to understand each variable before making plots
