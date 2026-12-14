# Part 2 – Excel Data Validation

## 1. Introduction

The data validation module is responsible for checking the structure and basic quality of the uploaded banking financial workbook before financial analysis begins.

The module uses Python and Pandas to read Excel worksheets, verify required columns, identify missing worksheets, and generate validation warnings.

The purpose is to prevent incomplete or incorrectly structured workbooks from entering the financial analysis process.

## 2. Module Used

**File:** `validation.py`

Main functions:

- `load_and_validate_workbook()`
- `get_workbook_summary()`

## 3. Required Excel Worksheets

The application validates four original worksheets.

| Worksheet | Purpose |
|---|---|
| Customer_Details | Contains customer information |
| Loan_Applications | Contains loan application information |
| Repayment_History | Contains repayment transaction information |
| Branch_Details | Contains bank branch information |

The workbook also contains cleaned worksheets used by the financial analysis module.

## 4. Required Columns

### 4.1 Customer_Details

| Column | Description |
|---|---|
| Customer_ID | Unique customer identifier |
| Customer_Name | Customer name |
| Age | Customer age |
| Employment_Type | Customer employment category |
| Monthly_Income | Customer monthly income |
| City | Customer city |
| Branch_ID | Associated branch identifier |

### 4.2 Loan_Applications

| Column | Description |
|---|---|
| Loan_ID | Unique loan identifier |
| Customer_ID | Associated customer identifier |
| Loan_Type | Type of loan |
| Loan_Amount | Requested or approved loan amount |
| Interest_Rate | Loan interest rate |
| Loan_Tenure_Months | Loan tenure |
| EMI_Amount | Equated Monthly Instalment |
| Application_Date | Loan application date |
| Loan_Status | Current loan status |
| Branch_ID | Associated branch identifier |

### 4.3 Repayment_History

| Column | Description |
|---|---|
| Repayment_ID | Unique repayment identifier |
| Loan_ID | Associated loan identifier |
| Due_Date | Scheduled repayment date |
| Payment_Date | Actual payment date |
| Amount_Due | Scheduled repayment amount |
| Amount_Paid | Amount actually paid |
| Payment_Status | Repayment status |

### 4.4 Branch_Details

| Column | Description |
|---|---|
| Branch_ID | Unique branch identifier |
| Branch_Name | Bank branch name |
| City | Branch city |
| Region | Branch region |

## 5. Workbook Validation Process

The `load_and_validate_workbook()` function performs the main validation process.

### Step 1 – File Validation

- Checks whether a file has been uploaded.
- Checks that the uploaded file has an `.xlsx` extension.
- Rejects missing or unsupported files.

### Step 2 – Workbook Reading

Pandas reads the uploaded Excel workbook using `pd.ExcelFile`.

The worksheet names are collected to determine whether the required worksheets are available.

### Step 3 – Worksheet Validation

The module checks whether all four required original worksheets exist.

If a required worksheet is missing, the validation process reports an error.

### Step 4 – Column Validation

For each required worksheet:

- Reads the worksheet into a Pandas DataFrame.
- Checks whether the worksheet contains records.
- Verifies that all required columns are present.
- Reports missing required columns.

### Step 5 – Cleaned Worksheet Validation

The module also checks for the expected cleaned worksheets used in financial analysis.

Missing cleaned worksheets are reported as warnings rather than treated as missing original worksheets.

This allows the application to distinguish between required source data and additional cleaned data.

### Step 6 – Validation Results

The function returns:

- `data`: A dictionary containing the worksheet DataFrames.
- `warnings`: A list of validation warnings.

The application uses these results to display workbook information and prepare the analysis workflow.

## 6. Workbook Summary

The `get_workbook_summary()` function provides information about the loaded worksheets.

It returns:

- Worksheet names.
- Number of records.
- Available columns.
- A preview of the first five records.

This helps users understand the structure of the uploaded workbook.

## 7. Streamlit Integration

The validation module is connected to the Streamlit application through the following import:

```python
from validation import load_and_validate_workbook
```

The application calls the validation function after the user uploads an Excel workbook:

```python
data, warnings = load_and_validate_workbook(
    uploaded_file
)
```

The returned data is used for workbook summaries, worksheet previews, and financial analysis.

The Streamlit interface displays:

- Successful upload messages.
- Workbook validation status.
- Worksheet record counts.
- Column counts.
- Validation warnings.
- Worksheet data previews.
- Error messages when workbook processing fails.

## 8. Error Handling

The validation module handles common workbook problems, including:

- Missing uploaded files.
- Unsupported file formats.
- Missing required worksheets.
- Missing required columns.
- Empty required worksheets.
- Invalid or unreadable Excel workbooks.

Errors are reported to the Streamlit interface instead of allowing the application to continue with an invalid workbook.

## 9. Testing

The validation module is tested using Python's `unittest` framework.

Test file:

`tests/test_validation.py`

The tests cover workbook validation scenarios, including valid workbooks and invalid workbook conditions.

### Test Execution

Run the following command from the `Part_2_AI_Report_Generator` directory:

```powershell
python -m unittest discover -s tests -p "test_validation.py" -v
```

### Test Result

**5 tests passed successfully.**

The validation module was tested successfully with no warnings in the final test execution.

## 10. Outcome

The Excel validation module provides the foundation for reliable financial analysis.

It ensures that the required workbook structure and columns are available before the application performs financial calculations.

This improves application reliability and helps identify workbook problems early in the processing workflow.