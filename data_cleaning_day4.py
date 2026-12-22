import pandas as pd
import numpy as np

# Create a sample dataset
data = {
    "Customer_Name": [
        " Rahul ", "Sneha", "Priya", "Rahul",
        "Amit", "Kiran ", " Sneha", "Arjun",
        "Priya", "Meena", "Amit", "Kiran"
    ],
    "Age": [22, np.nan, 25, 22, 28, 150, 24, np.nan, 25, 30, 28, 26],
    "City": [
        "Bengaluru", "bengaluru", "Mysuru", "Bengaluru",
        "Hubballi", "MYSURU", " Bengaluru ", "Mangaluru",
        "Mysuru", None, "Hubballi", "Mysuru"
    ],
    "Salary": [
        25000, 30000, np.nan, 25000,
        35000, 40000, 32000, 28000,
        30000, 27000, 35000, 1000000
    ],
    "Department": [
        "IT", "HR", "Finance", "IT",
        "HR", "Finance", "IT", "hr",
        "Finance", "IT", "HR", "Finance"
    ]
}

df = pd.DataFrame(data)

# Save original dataset
df.to_csv("original_dataset.csv", index=False)

print("Original Dataset:")
print(df)
# Step 1: Check dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

# Step 2: Identify missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 3: Count duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Step 4: Display statistical summary
print("\nStatistical Summary:")
print(df.describe())
# Step 5: Handle missing values

# Fill Age with median
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill Salary with mean
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Fill City with mode
df["City"] = df["City"].fillna(df["City"].mode()[0])

# Forward fill Department
df["Department"] = df["Department"].ffill()

print("\nDataset After Handling Missing Values:")
print(df)

print("\nMissing Values After Imputation:")
print(df.isnull().sum())
# Step 6: Detect and handle outliers using IQR

def detect_outliers(column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\nOutliers in {column}:")
    print(outliers[[column]])

    return lower_limit, upper_limit


# Detect outliers in Age and Salary
age_lower, age_upper = detect_outliers("Age")
salary_lower, salary_upper = detect_outliers("Salary")

# Cap outliers within IQR limits
df["Age"] = df["Age"].clip(age_lower, age_upper)
df["Salary"] = df["Salary"].clip(salary_lower, salary_upper)

print("\nDataset After Outlier Treatment:")
print(df)
# Step 7: Standardise text values

# Remove extra spaces and standardise customer names
df["Customer_Name"] = df["Customer_Name"].str.strip().str.title()

# Standardise city names
df["City"] = df["City"].str.strip().str.title()

# Standardise department names
df["Department"] = df["Department"].str.strip().str.upper()

# Remove duplicate records
df.drop_duplicates(inplace=True)

print("\nDataset After Text Standardisation:")
print(df)

print("\nDuplicate Records After Cleaning:")
print(df.duplicated().sum())

print("\nFinal Dataset Shape:")
print(df.shape)
# Step 8: Save final cleaned dataset

df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")

print("\nFinal Data Quality Report:")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\nFinal Cleaned Dataset:")
print(df)