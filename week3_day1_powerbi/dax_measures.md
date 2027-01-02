# Week 3 - Day 2: DAX Basics

## Objective
To learn DAX expressions and create calculated columns and measures for dynamic business reporting using Power BI.

## 1. Total Revenue

```dax
Total Revenue = SUM('BuildRight_Data'[Revenue_INR])
```

**Explanation:** Calculates the total revenue from all projects.

## 2. Completed Revenue using CALCULATE()

```dax
Completed Revenue =
CALCULATE(
    [Total Revenue],
    'BuildRight_Data'[Status] = "Completed"
)
```

**Explanation:** CALCULATE applies a filter and calculates revenue only for completed projects.

## 3. Year-to-Date Revenue using DATESYTD()

```dax
YTD Revenue =
CALCULATE(
    [Total Revenue],
    DATESYTD('BuildRight_Data'[Date])
)
```

**Explanation:** Calculates total revenue from the beginning of the year up to the selected date.

## 4. Profit Margin Percentage

```dax
Profit Margin % =
DIVIDE(
    'BuildRight_Data'[Profit_INR],
    'BuildRight_Data'[Revenue_INR],
    0
) * 100
```

**Explanation:** Calculates the profit margin percentage for each project. This is a calculated column.

## 5. Running Total using EARLIER()

```dax
Running Total =
SUMX(
    FILTER(
        'BuildRight_Data',
        'BuildRight_Data'[Date] <= EARLIER('BuildRight_Data'[Date])
    ),
    'BuildRight_Data'[Revenue_INR]
)
```

**Explanation:** Calculates cumulative revenue up to each row's date using EARLIER().

## Row Context

Row context means calculations are performed for each individual row. It is commonly used in calculated columns.

## Filter Context

Filter context means calculations are performed based on applied filters, such as project status or region.

## Context Transition

Context transition occurs when CALCULATE() converts row context into filter context.

## Difference Between Measure and Calculated Column

| Measure | Calculated Column |
|---|---|
| Calculated dynamically | Calculated row by row |
| Responds to report filters | Stored in the data model |
| Used in visual calculations | Used for row-level values |

## Conclusion

DAX helps analysts perform calculations, analyse business performance, and create interactive Power BI reports. These five expressions demonstrate basic DAX concepts used in business reporting.