# Power BI Data Model, Measures and Report Pages

## 1. Data source

Power BI imports the four cleaned datasets from
`Excel/Banking_Risk_Analysis_Final.xlsx`. The report should use the
final cleaned workbook, not a separately regenerated dataset.

Table names used in the report: - `Customer Cleaning` -
`Loan Cleaning` - `Repayment History Cleaning` - `Branch Cleaning`

## 2. Model relationships

The intended active relationships are:

  --------------------------------------------------------------------------------------------------
  One side                           Many side                               Cardinality
  ---------------------------------- --------------------------------------- -----------------------
  `Branch Cleaning[Branch_ID]`       `Loan Cleaning[Branch_ID]`              One-to-many

  `Customer Cleaning[Customer_ID]`   `Loan Cleaning[Customer_ID]`            One-to-many

  `Loan Cleaning[Loan_ID]`           `Repayment History Cleaning[Loan_ID]`   One-to-many
  --------------------------------------------------------------------------------------------------

Use single-direction filtering from the one side to the many side unless
a justified modelling requirement calls for another design. Confirm key
columns are unique on the one side. Avoid ambiguous active relationship
paths.

## 3. KPI measure definitions

The following DAX definitions reflect the measures created during the
project. Verify exact column names against the final Power BI model
before publishing.

### Total Customers

``` dax
Total Customers =
DISTINCTCOUNT('Customer Cleaning'[Customer_ID])
```

### Total Loans

``` dax
Total Loans =
DISTINCTCOUNT('Loan Cleaning'[Loan_ID])
```

### Total Loan Amount

``` dax
Total Loan Amount =
SUM('Loan Cleaning'[Loan_Amount])
```

### Total Outstanding Amount

``` dax
Total Outstanding Amount =
SUM('Repayment History Cleaning'[Outstanding Amount])
```

### Total Repayments Received

``` dax
Total Repayments Received =
SUM('Repayment History Cleaning'[Amount_Paid])
```

### Average Loan Amount

``` dax
Average Loan Amount =
AVERAGE('Loan Cleaning'[Loan_Amount])
```

### Overdue Repayment Count

``` dax
Overdue Repayment Count =
CALCULATE(
    COUNTROWS('Repayment History Cleaning'),
    'Repayment History Cleaning'[Calculated Status] = "Overdue"
)
```

### Overdue Repayment Percentage

``` dax
Overdue Repayment Percentage =
DIVIDE(
    [Overdue Repayment Count],
    COUNTROWS('Repayment History Cleaning'),
    0
)
```

**Denominator:** all repayment records in the current filter context,
including Paid, Partially Paid, Pending and Overdue records. This is a
repayment-record percentage, not necessarily a distinct overdue-loan or
customer percentage. Use the same definition when comparing results with
Excel.

### High-Risk Accounts

``` dax
High-Risk Accounts =
CALCULATE(
    DISTINCTCOUNT('Loan Cleaning'[Customer_ID]),
    FILTER(
        'Loan Cleaning',
        CALCULATE(
            COUNTROWS('Repayment History Cleaning'),
            'Repayment History Cleaning'[Risk Category] IN {"High", "Critical"}
        ) > 0
    )
)
```

This counts distinct customers with at least one linked repayment in
High or Critical risk category, subject to the active model
relationships and current filter context. It is not a count of unique
loans.

### Additional repayment measures

``` dax
Total Repayment Records =
COUNTROWS('Repayment History Cleaning')
```

``` dax
Total Amount Due =
SUM('Repayment History Cleaning'[Amount_Due])
```

``` dax
Collection Percentage =
DIVIDE(
    [Total Repayments Received],
    [Total Amount Due],
    0
)
```

For loan application status cards:

``` dax
Approved Loans =
CALCULATE(
    DISTINCTCOUNT('Loan Cleaning'[Loan_ID]),
    'Loan Cleaning'[Loan_Status] = "Approved"
)
```

``` dax
Rejected Loans =
CALCULATE(
    DISTINCTCOUNT('Loan Cleaning'[Loan_ID]),
    'Loan Cleaning'[Loan_Status] = "Rejected"
)
```

``` dax
Pending Loans =
CALCULATE(
    DISTINCTCOUNT('Loan Cleaning'[Loan_ID]),
    'Loan Cleaning'[Loan_Status] = "Pending"
)
```

## 4. Report page design

### Page 1 --- Executive Overview

Purpose: provide management with a high-level view of customers, loan
portfolio, collections and risk.

Visuals created/planned: - KPI cards for total customers, total loans,
total loan amount, outstanding amount, repayments received, average loan
amount, overdue count, overdue percentage and high-risk accounts. - Loan
Applications by Status. - Loan Amount by Loan Type. - Outstanding Amount
by Risk Category. - Repayment Distribution by Status. - Slicers for
application date, region, loan type, loan status and risk category.

### Page 2 --- Loan Portfolio Analysis

Purpose: analyse loan mix, application status and customer borrowing.

KPI cards: - Total Loan Applications. - Total Loan Amount. - Average
Loan Amount. - Approved Loans. - Rejected Loans. - Pending Loans.

Charts: - Loan Amount by Loan Type. - Loan Applications by Loan Type. -
Loan Applications by Status. - Top 10 Customers by Loan Amount.

Slicers: - Application Date. - Loan Type. - Loan Status. - Branch.

### Page 3 --- Repayment and Risk Analysis

Purpose: monitor repayment collections, overdue records and rule-based
risk categories.

KPI cards: - Total Repayment Records. - Total Amount Due. - Total
Repayments Received. - Total Outstanding Amount. - Collection
Percentage. - Overdue Repayment Count. - Overdue Repayment Percentage. -
High-Risk Accounts.

Charts: - Repayment Distribution by Status. - Outstanding Amount by Risk
Category. - Overdue Repayments by Risk Category. - Monthly Repayment
Trends.

Slicers: - Clean Payment Date. - Calculated Status. - Risk Category. -
Loan Type. - Branch.

## 5. Interpretation and validation notes

-   Confirm that slicers filter the intended visuals. Use Edit
    interactions if needed.
-   A slicer affects visuals only when the model relationships and
    visual interactions permit the filter to flow.
-   The monthly repayment trend uses actual payment dates and amounts
    received. Records with blank payment dates do not appear in the date
    trend.
-   `Review Date` is a data-quality category, not a risk level.
-   Check totals against Excel summary calculations.
-   Currency values should use INR formatting; percentage measures
    should use percentage formatting.
-   Do not describe overdue repayment counts as unique overdue customers
    unless the measure explicitly uses distinct customer identifiers.
