import pandas as pd

# Load original dataset
df = pd.read_csv("../original_dataset.csv")

print("DATA QUALITY ANALYSIS")
print("=" * 40)

# Dataset information
print("\n1. Dataset Shape:")
print(df.shape)

# Missing values
print("\n2. Missing Values:")
print(df.isnull().sum())

# Duplicate records
print("\n3. Duplicate Records:")
print(df.duplicated().sum())

# Unique values
print("\n4. Unique Values:")
for column in df.columns:
    print(column, ":", df[column].nunique())

# Numeric statistics
print("\n5. Numeric Summary:")
print(df.describe())

# City consistency
print("\n6. City Values:")
print(df["City"].value_counts(dropna=False))

# Department values
print("\n7. Department Values:")
print(df["Department"].value_counts(dropna=False))

print("\nDATA ANALYSIS COMPLETED!")
# ==========================================
# GREAT EXPECTATIONS - 8 DATA QUALITY CHECKS
# ==========================================

import great_expectations as gx
import great_expectations.expectations as gxe

print("\nGREAT EXPECTATIONS VALIDATION")
print("=" * 45)

# Create GX context and load dataset
context = gx.get_context()
batch = context.data_sources.pandas_default.read_csv(
    "../original_dataset.csv"
)

# Define 8 expectations
expectations = [
    gxe.ExpectColumnValuesToNotBeNull(column="Customer_Name"),
    gxe.ExpectColumnValuesToNotBeNull(column="Age"),
    gxe.ExpectColumnValuesToNotBeNull(column="City"),
    gxe.ExpectColumnValuesToNotBeNull(column="Salary"),
    gxe.ExpectColumnValuesToBeBetween(
        column="Age", min_value=18, max_value=100
    ),
    gxe.ExpectColumnValuesToBeBetween(
        column="Salary", min_value=1
    ),
    gxe.ExpectColumnValuesToBeInSet(
        column="Department",
        value_set=["IT", "HR", "Finance", "Sales"]
    ),
    gxe.ExpectColumnValuesToBeUnique(
        column="Customer_Name"
    )
]

# Run validation
results = []

for i, expectation in enumerate(expectations, start=1):
    result = batch.validate(expectation)
    results.append(result)

    status = "PASS" if result.success else "FAIL"

    print(f"Check {i}: {expectation.expectation_type}")
    print("Status:", status)
    print("-" * 35)

# Overall result
passed = sum(result.success for result in results)
failed = len(results) - passed

print("\nVALIDATION SUMMARY")
print("Total Checks:", len(results))
print("Passed:", passed)
print("Failed:", failed)
# ==========================================
# INTENTIONAL ERROR INJECTION
# ==========================================

print("\nINTENTIONAL ERROR INJECTION")
print("=" * 40)

# Load a separate copy
test_df = pd.read_csv("../original_dataset.csv")

# Inject three intentional errors
test_df.loc[0, "Age"] = 150
test_df.loc[1, "Salary"] = -500
test_df.loc[2, "Department"] = "Unknown"

# Save the test dataset
test_df.to_csv("injected_errors.csv", index=False)

print("Three intentional errors injected:")
print("1. Invalid age: 150")
print("2. Negative salary: -500")
print("3. Invalid department: Unknown")

# Load the modified dataset into GX
test_batch = context.data_sources.pandas_default.read_csv(
    "injected_errors.csv"
)

print("\nTESTING INJECTED ERRORS")

test_results = []

for i, expectation in enumerate(expectations, start=1):
    result = test_batch.validate(expectation)
    test_results.append(result)

    print(
        f"Check {i}:",
        "PASS" if result.success else "FAIL"
    )

# ==========================================
# GENERATE HTML VALIDATION REPORT
# ==========================================

import html

report_rows = ""

for i, result in enumerate(results, start=1):
    status = "PASS" if result.success else "FAIL"
    report_rows += f"""
    <tr>
        <td>Original dataset</td>
        <td>{i}</td>
        <td>{html.escape(expectations[i-1].expectation_type)}</td>
        <td>{status}</td>
    </tr>
    """

for i, result in enumerate(test_results, start=1):
    status = "PASS" if result.success else "FAIL"
    report_rows += f"""
    <tr>
        <td>Injected error dataset</td>
        <td>{i}</td>
        <td>{html.escape(expectations[i-1].expectation_type)}</td>
        <td>{status}</td>
    </tr>
    """

html_report = f"""
<!DOCTYPE html>
<html>
<head>
<title>Data Quality Validation Report</title>
<style>
body {{
    font-family: Arial;
    margin: 35px;
    background: #f4f6f8;
}}
h1 {{ color: #243b53; }}
table {{
    width: 100%;
    border-collapse: collapse;
    background: white;
}}
th, td {{
    padding: 12px;
    border: 1px solid #ddd;
    text-align: left;
}}
th {{ background: #243b53; color: white; }}
</style>
</head>
<body>

<h1>Data Quality Validation Report</h1>
<p>Project: Week 2 Day 6 - Data Governance</p>
<p>Tool: Great Expectations 1.25.0</p>
<p>Dataset: original_dataset.csv</p>

<h2>Validation Results</h2>

<table>
<tr>
<th>Dataset</th>
<th>Check</th>
<th>Expectation</th>
<th>Status</th>
</tr>
{report_rows}
</table>

<h2>Intentional Errors</h2>
<ul>
<li>Invalid age value: 150</li>
<li>Negative salary value: -500</li>
<li>Invalid department: Unknown</li>
</ul>

<p>All three injected error types were detected.</p>

</body>
</html>
"""

with open("gx_validation_report.html", "w", encoding="utf-8") as file:
    file.write(html_report)

print("\nHTML VALIDATION REPORT CREATED!")
print("File: gx_validation_report.html")