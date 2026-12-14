# Part 2 – Financial Data Analysis

## 1. Introduction

The financial analysis module processes the validated banking workbook and calculates important financial performance indicators using Python and Pandas.

It transforms the uploaded data into structured financial summaries that are used by the Streamlit dashboard, AI integration, and report-generation modules.

All numerical calculations are performed using Python to maintain financial accuracy.

## 2. Module Used

**File:** `analysis.py`

The module uses Pandas for data manipulation, aggregation, grouping, and financial calculations.

## 3. Source Worksheets

The analysis module uses the cleaned worksheets from the uploaded Excel workbook.

| Worksheet | Purpose |
|---|---|
| Customer Cleaning | Cleaned customer information |
| Loan Cleaning | Cleaned loan application information |
| Repayment History Cleaning | Cleaned repayment and outstanding information |
| Branch Cleaning | Cleaned branch information |

The repayment worksheet has a trailing space in its actual Excel sheet name: `Repayment History Cleaning `.

The module uses the cleaned data instead of modifying the original source worksheets.

## 4. Main Functions

### 4.1 prepare_data()

Purpose:

Prepares the validated workbook data for financial analysis.

Responsibilities:

- Access the required cleaned worksheets.
- Prepare DataFrames for analysis.
- Convert and prepare relevant data fields.
- Ensure the required data is available for calculations.

### 4.2 calculate_financial_kpis()

Purpose:

Calculates the main financial performance indicators.

The application calculates seven KPIs.

| KPI | Description |
|---|---|
| Total Customers | Number of distinct customers |
| Total Loans | Number of distinct loans |
| Total Loan Amount | Sum of loan amounts |
| Repayments Received | Sum of amounts paid |
| Outstanding Amount | Sum of outstanding amounts |
| Overdue Loan Count | Number of distinct loans with at least one overdue repayment |
| Overdue Loan Percentage | Percentage of loans classified as overdue |

### 4.3 generate_branch_summary()

Purpose:

Generates branch-level financial performance summaries.

The analysis groups loan and repayment information by branch.

It helps identify:

- Number of loans handled by each branch.
- Total loan amounts.
- Repayments received.
- Outstanding amounts.
- Overdue loan counts.

### 4.4 generate_loan_category_summary()

Purpose:

Compares financial performance across different loan categories.

The analysis includes:

- Number of loans.
- Total loan amount.
- Repayments received.
- Outstanding amount.
- Overdue loan count.

The results support comparisons between Home, Personal, and Vehicle loans in the current dataset.

### 4.5 get_risk_summary()

Purpose:

Generates a summary of repayment and risk-related information.

It groups repayment records by their risk category and calculates the corresponding outstanding amounts.

This summary helps identify records that require additional investigation.

### 4.6 generate_monthly_loan_summary()

Purpose:

Analyzes loan application activity over time.

The function uses the cleaned application date to group loans by month.

It calculates:

- Number of loans per month.
- Total loan amount per month.

These results are used to generate monthly trend charts.

### 4.7 generate_financial_insights()

Purpose:

Identifies measurable financial findings from the calculated summaries.

The function generates six insights:

1. Highest Loan Category – Identifies the category with the highest total loan amount.
2. Highest Outstanding Branch – Identifies the branch with the highest outstanding amount.
3. Highest Overdue Loan Category – Identifies the category with the highest overdue loan count.
4. Highest Outstanding Loan Category – Identifies the category with the highest outstanding amount.
5. Highest Monthly Loan Activity – Identifies the month with the highest number of loan applications.
6. Overall Overdue Loan Percentage – Reports the percentage of loans classified as overdue.

These findings are calculated using Python and later passed to the AI module for interpretation.

### 4.8 analyze_financial_data()

Purpose:

Acts as the main function that coordinates the complete financial analysis process.

It calls the required preparation, KPI, summary, and insight-generation functions.

The function returns a dictionary containing:

| Result Key | Description |
|---|---|
| kpis | Financial KPI results |
| branch_summary | Branch-level financial summary |
| loan_category_summary | Loan category summary |
| monthly_loan_summary | Monthly loan trends |
| risk_summary | Repayment and risk summary |
| financial_insights | Python-calculated financial findings |

## 5. Financial Calculation Logic

### 5.1 Total Customers

Counts distinct customer identifiers.

### 5.2 Total Loans

Counts distinct loan identifiers.

### 5.3 Total Loan Amount

Calculates the sum of loan amounts across the loan records.

### 5.4 Repayments Received

Calculates the total amount paid across repayment records.

### 5.5 Outstanding Amount

Calculates the total outstanding amount using the `Outstanding Amount` field in the cleaned repayment worksheet.

### 5.6 Overdue Loan Count

Counts distinct loan identifiers that have at least one repayment record with `Calculated Status` equal to `Overdue`.

A loan is counted only once, even if it has multiple overdue repayment records.

### 5.7 Overdue Loan Percentage

Formula:

```text
Overdue Loan Percentage =
(Overdue Loan Count / Total Loans) × 100
```

The denominator is the total number of distinct loans.

This metric represents the percentage of loans with at least one overdue repayment record.

## 6. Financial Analysis Results

The current banking workbook produced the following results during testing.

### 6.1 Financial KPIs

| Metric | Calculated Result |
|---|---:|
| Total Customers | 500 |
| Total Loans | 700 |
| Total Loan Amount | ₹1,299,484,311.16 |
| Repayments Received | ₹171,435,780.11 |
| Outstanding Amount | ₹32,286,112.55 |
| Overdue Loan Count | 241 |
| Overdue Loan Percentage | 34.43% |

### 6.2 Loan Category Analysis

The analysis identifies three loan categories:

- Home
- Personal
- Vehicle

The Home loan category has the highest total loan amount and outstanding amount in the current dataset.

The Personal loan category has the highest overdue loan count.

### 6.3 Branch Analysis

The analysis evaluates 20 branches.

BR019 – Kochi Branch 2 recorded 52 loans and an outstanding amount of ₹2,484,866.56 in the tested dataset.

### 6.4 Risk Summary

The analysis produces three risk-summary categories:

- Low
- Medium
- Review Required

The Review Required category contains records associated with date-related validation issues.

These records require investigation and must not automatically be interpreted as confirmed high-credit-risk records.

## 7. Streamlit Integration

The analysis module is connected to the Streamlit application through:

```python
from analysis import analyze_financial_data
```

When the user clicks the Calculate Financial Results button, the application calls:

```python
analysis_results = analyze_financial_data(data)
```

The returned results are stored in Streamlit session state:

```python
st.session_state["analysis_results"] = analysis_results
```

The results are then used across the dashboard pages.

## 8. Dashboard Visualizations

The calculated results are presented through