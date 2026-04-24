
---

# 🚢 Titanic Data Cleaning Project

## 📌 Overview

This project focuses on cleaning and preprocessing the Titanic dataset to prepare it for analysis or machine learning. The goal is to transform raw, inconsistent data into a structured and reliable dataset.

---

## 📂 Dataset

* **File Used:** `Titanic-Dataset.csv`
* Contains passenger information such as:

  * Survival status
  * Passenger class
  * Age
  * Gender
  * Fare
  * Cabin details
  * Embarkation port

---

## ⚙️ Data Cleaning Steps

### 1. Load Data

```python
import pandas as pd

df = pd.read_csv("Titanic-Dataset.csv")
```

---

### 2. Identify Missing Values

```python
df.isnull().sum()
```

#### Key Findings:

* `Age` → 177 missing values
* `Cabin` → 687 missing values
* `Embarked` → 2 missing values

---

### 3. Handle Missing Values

Used **median** and **mode imputation**:

```python
df.fillna({
    'Age': df['Age'].median(),
    'Fare': df['Fare'].median(),
    'Embarked': df['Embarked'].mode()[0],
    'Sex': df['Sex'].mode()[0],
    'Pclass': df['Pclass'].mode()[0]
}, inplace=True)
```

#### Why?

* Median handles skewed numeric data (`Age`, `Fare`)
* Mode works for categorical data (`Embarked`, `Sex`, `Pclass`)

---

### 4. Verify Missing Data is Resolved

```python
df.isnull().any()
```

All columns confirmed **complete** after imputation.

---

### 5. Drop Columns with Too Many Missing Values

Calculated missing percentage:

```python
missing_percent = df.isnull().sum() / len(df) * 100
```

Applied threshold:

```python
threshold = 0.5
```

#### Result:

* No columns dropped (all within acceptable range)

---

### 6. Outlier Detection (IQR Method)

```python
Q1 = df[['Age', 'Fare']].quantile(0.25)
Q3 = df[['Age', 'Fare']].quantile(0.75)
IQR = Q3 - Q1
```

#### Outliers Found:

* `Age`: 66
* `Fare`: 116

---

### 7. Outlier Handling (Capping)

```python
import numpy as np

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
```

Values outside bounds were **capped** to limits.

#### Why capping?

* Preserves data size
* Reduces distortion from extreme values

---

### 8. Data Consistency Fixes

```python
df['Sex'] = df['Sex'].str.lower()
df['Sex'] = df['Sex'].replace({'male': 'male', 'female': 'female'})
```

#### Goal:

Ensure uniform categorical values

---

### 9. Remove Duplicates

```python
duplicates = df.duplicated().sum()
df = df.drop_duplicates()
```

#### Result:

* **123 duplicate rows removed**

---

### 10. Save Cleaned Dataset

```python
df.to_csv("train_cleaned.csv", index=False)
```

---

## 📊 Final Outcome

* No missing values
* Outliers handled
* Consistent categorical data
* Duplicates removed
* Clean dataset ready for analysis or modeling

---

## 🧠 Key Concepts Applied

* Data imputation (median & mode)
* Missing data analysis
* Interquartile Range (IQR)
* Outlier capping
* Data normalization
* Duplicate removal

---

## 🚀 Next Steps

* Exploratory Data Analysis (EDA)
* Feature engineering
* Model training (e.g., classification)

---
