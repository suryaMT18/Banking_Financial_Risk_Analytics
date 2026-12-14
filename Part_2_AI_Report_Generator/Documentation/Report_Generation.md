# Part 2 – Financial Report Generation

## 1. Introduction

The report-generation component converts the calculated financial analysis results into downloadable reports.

The application supports two report formats:

1. Word financial report (.docx)
2. Excel financial analysis report (.xlsx)

The Word report is generated using the python-docx library, while the Excel report is generated using Pandas and OpenPyXL.

## 2. Word Report Generation

**Module:** `report_builder.py`

**Library:** python-docx

The Word report presents the financial analysis results in a structured document suitable for review and presentation.

### 2.1 Main Function

`generate_word_report()`

Purpose:

Coordinates the creation of the complete Word financial report.

It receives:

- Financial analysis results.
- AI-generated financial explanations.

It creates a formatted Word document and returns the generated report file path.

### 2.2 Report Structure

The generated Word report includes the following sections:

1. Title Page
2. Financial KPI Summary
3. Loan Category Analysis
4. Branch Performance Analysis
5. Repayment and Risk Analysis
6. AI-Generated Financial Explanations

### 2.3 Formatting Functions

The module contains several helper functions to maintain consistent report formatting.

| Function | Responsibility |
|---|---|
| format_table() | Formats report tables |
| format_currency() | Formats monetary values |
| format_number() | Formats numerical values |
| add_header_footer() | Adds document headers, footers, and page numbers |
| add_title_page() | Creates the report title page |
| add_section_heading() | Adds section headings |
| add_kpi_table() | Creates the financial KPI table |
| add_loan_category_table() | Creates the loan category table |
| add_branch_table() | Creates the branch performance table |
| add_risk_table() | Creates the repayment and risk table |
| add_ai_explanations() | Adds AI-generated explanations |

## 3. Word Report Contents

### 3.1 Title Page

The report begins with a title page identifying it as the Banking Financial Analysis Report.

It also includes the report generation date.

### 3.2 Financial KPI Summary

This section presents the calculated financial KPIs:

- Total Customers
- Total Loans
- Total Loan Amount
- Repayments Received
- Outstanding Amount
- Overdue Loan Count
- Overdue Loan Percentage

### 3.3 Loan Category Analysis

This section compares financial performance across loan categories.

It includes loan counts, total loan amounts, repayments received, outstanding amounts, and overdue loan counts.

### 3.4 Branch Performance Analysis

This section presents branch-level financial performance.

It helps management review loan activity and outstanding amounts across branches.

### 3.5 Repayment and Risk Analysis

This section presents the repayment risk summary.

It includes the risk categories and their corresponding outstanding amounts.

Records classified as Review Required are explained as requiring data-quality investigation rather than automatically being considered confirmed high-credit-risk records.

### 3.6 AI-Generated Financial Explanations

This section includes qualitative financial explanations generated using Qwen 2.5:3B.

The explanations provide additional context for understanding the calculated financial results.

## 4. Excel Report Generation

The Excel report is generated through the `create_excel_report()` function in `app.py`.

Libraries:

- Pandas
- OpenPyXL

### 4.1 Function Responsibilities

The function:

1. Creates an in-memory Excel buffer using `BytesIO`.
2. Opens a Pandas Excel writer.
3. Exports the calculated financial summaries into separate worksheets.
4. Rewinds the buffer.
5. Returns the generated Excel file as bytes.

### 4.2 Excel Report Worksheets

The generated Excel report contains five worksheets.

| Worksheet | Contents |
|---|---|
| Financial KPIs | Calculated financial KPI values |
| Branch Summary | Branch-level financial performance |
| Loan Category | Loan category analysis |
| Monthly Loans | Monthly loan activity and loan amounts |
| Risk Summary | Repayment and risk summary |

The report contains calculated summaries rather than the complete original workbook.

## 5. Streamlit Integration

The report-generation functions are imported into `app.py`.

```python
from report_builder import generate_word_report
```

The Excel report uses Pandas and OpenPyXL through the `create_excel_report()` function.

### 5.1 Word Report Workflow

1. The user opens the Generate Reports page.
2. The user clicks Generate Word Report.
3. The application checks whether an AI financial report is already available.
4. If necessary, the application generates AI financial explanations.
5. The application calls `generate_word_report()`.
6. The generated document is read as bytes.
7. The report is stored in Streamlit session state.
8. The user downloads the Word document.

### 5.2 Excel Report Workflow

1. The user opens the Generate Reports page.
2. The user clicks Prepare Excel Analysis Report.
3. The application calls `create_excel_report()`.
4. Financial summaries are exported into separate worksheets.
5. The generated workbook is stored in Streamlit session state.
6. The user downloads the Excel report.

## 6. Download Functionality

Streamlit's `st.download_button()` is used to provide downloadable files.

### Word Report

File format: `.docx`

MIME type:

`application/vnd.openxmlformats-officedocument.wordprocessingml.document`

### Excel Report

File format: `.xlsx`

MIME type:

`application