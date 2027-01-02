Week 2 — Day 4: Data Cleaning

Objective

To identify and handle missing values, duplicate records, outliers and inconsistent text values using Python and Pandas.

Tools and Technologies

- Python
- Pandas
- NumPy
- VS Code

Dataset Information

- Original rows: 12
- Original columns: 5

Data Cleaning Operations

1. Missing Values:
   
   - Age: Filled using median.
   - Salary: Filled using mean.
   - City: Filled using mode.
   - Department: Applied forward-fill.

2. Duplicate Records:
   
   - Identified duplicate rows.
   - Removed duplicate records using drop_duplicates().

3. Outlier Detection:
   
   - Used the IQR method.
   - Detected outliers in Age and Salary.
   - Applied capping using clip().

4. Text Standardisation:
   
   - Removed unnecessary spaces.
   - Standardised customer names and city names.
   - Converted department names to uppercase.

Before and After Comparison

Quality Check| Before Cleaning| After Cleaning
Total Rows| 12| 11
Total Columns| 5| 5
Missing Values| 4| 0
Duplicate Records| 1| 0
Inconsistent Text| Present| Standardised

Conclusion

Successfully cleaned the dataset using Pandas. Missing values, duplicate records, outliers and inconsistent text values were handled. The final cleaned dataset was saved as cleaned_dataset.csv.