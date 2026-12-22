DATA QUALITY SCORECARD

Week 2 – Day 6: Data Governance

Dataset: Customer Dataset
Total Records: 12
Total Columns: 5

1. Data Quality Dimensions

Dimension| Observation| Status
Completeness| Missing Age (2), City (1), Salary (1)| Needs Improvement
Accuracy| Age contains invalid value 150| Needs Improvement
Consistency| Inconsistent City and Department names| Needs Improvement
Validity| Invalid Age, negative Salary and Unknown Department in test data| Needs Improvement
Uniqueness| 1 duplicate record found| Needs Improvement
Timeliness| No timestamp available to measure freshness| Not Measured

2. Great Expectations Results

- Total expectations: 8
- Passed: 2
- Failed: 6
- Three intentional errors were introduced and detected through validation checks.

3. PII Classification

Column| Classification| Protection
Customer_Name| PII| Masking
Age| Personal data| Restricted access
City| Personal data| Restricted access
Salary| Confidential| Access control
Department| Internal| Role-based access

4. Recommendations

1. Handle missing values appropriately.
2. Remove or investigate duplicate records.
3. Validate Age between 18 and 100.
4. Prevent negative Salary values.
5. Standardise City and Department names.
6. Mask customer names in reports.
7. Add timestamps to monitor data freshness.

5. Conclusion

The data quality assessment identified missing values, duplicates, inconsistent entries and invalid values. Great Expectations helped validate the dataset and detect intentional errors. Implementing the recommended improvements will make the dataset more reliable, secure and suitable for BI dashboards.
