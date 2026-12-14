# Excel Data Cleaning and Transformation

## 1. Purpose

The raw Python-generated workbook was retained as source evidence. A
final workbook was prepared in Excel by cleaning the four datasets,
adding calculated fields, documenting corrections and validating key
relationships.

-   Raw workbook: `Excel/Banking_Risk_Analysis_Raw.xlsx`
-   Final workbook: `Excel/Banking_Risk_Analysis_Final.xlsx`

## 2. Customer Cleaning

Actions performed or documented:

-   Identified and removed the duplicate Customer_ID record.
-   Filled missing Monthly_Income using the median of available values.
-   Filled missing City using the related Branch_ID's city from
    Branch_Details.
-   Replaced the invalid age value of 150 using the median of valid
    ages.
-   Replaced the negative monthly income using the median of positive
    income values.
-   Checked for missing IDs, duplicate IDs, invalid ages, invalid income
    and missing city values.

The median-based replacements are imputation assumptions. They preserve
a usable record but do not establish the true missing value.

## 3. Loan Cleaning

Actions performed or documented:

-   Standardised Loan_Status using trimming and consistent title case.
-   Converted inconsistent Application_Date values to a consistent date
    format/type.
-   Replaced the negative Loan_Amount using the median of positive loan
    amounts.
-   Checked duplicate and missing Loan_ID values, missing Customer_ID
    values, invalid loan amounts, interest rates, tenure, dates and
    status labels.
-   Checked that each loan's Customer_ID exists in Customer Cleaning and
    Branch_ID exists in Branch Cleaning.

Additional analysis fields: - `Customer_Loan_Count`: number of loan
records associated with a Customer_ID. - `Multiple_Loan_Customer`: Yes
when the customer has more than one loan; otherwise No.

Loan summary metrics include total applications, total loan amount,
average loan amount, highest loan amount, highest-value Loan_ID,
approved/rejected/pending application counts and distinct customers with
multiple loans.

## 4. Repayment Cleaning

Actions performed or documented:

-   Standardised Payment_Status by trimming spaces and applying
    consistent case.
-   Converted inconsistent Payment_Date values to a consistent date
    type.
-   Preserved missing Payment_Date values rather than inventing dates.
-   Checked identifiers, amount values, allowed statuses and
    relationships to Loan_ID.
-   Flagged a Paid or Partially Paid record with a missing payment date
    for review.

### Calculated fields and rules

**Outstanding Amount**

`Outstanding Amount = MAX(0, Amount_Due - Amount_Paid)`

This prevents a negative outstanding balance when the amount paid is
greater than the amount due.

**Calculated Status**

-   Paid: Amount_Paid is greater than or equal to Amount_Due.
-   Partially Paid: Amount_Paid is greater than zero but less than
    Amount_Due.
-   Pending: no payment has been received and the due date is after the
    reporting date.
-   Overdue: no payment has been received and the due date is on or
    before the reporting date.

The reporting date used in the repayment analysis was **10-Dec-2026**.
Keep this date fixed when reproducing the same snapshot; update it only
when intentionally creating a new reporting snapshot.

**Overdue Days**

For unpaid outstanding records, overdue days are measured from Due_Date
to the reporting date, with a floor of zero. For settled records with a
valid Payment_Date, lateness is measured from Due_Date to Payment_Date,
with a floor of zero. Missing or invalid dates should be flagged for
review rather than silently treated as zero.

**Late Payment Flag**

The flag distinguishes late payments, missing payment dates, outstanding
overdue records and records that are on time or not yet due.

**Risk Category**

    Overdue days Category
  -------------- ----------
               0 Low
           1--30 Medium
          31--60 High
    More than 60 Critical

Records with unresolved date errors are marked `Review Date` rather than
assigned a risk level.

## 5. Repayment summary

The repayment summary includes total records, total amount due, total
amount paid, total outstanding, collection percentage, counts by
calculated status, late-payment count and outstanding overdue amount. A
separate summary counts repayment records in each risk category.

## 6. Branch Cleaning

The Branch Cleaning sheet was checked for: - Total record count. -
Duplicate and missing Branch_ID. - Missing branch name, city and
region. - Region values outside the allowed list.

## 7. Relationship validation

The workbook includes checks for: - Customer → Branch. - Loan →
Customer. - Loan → Branch. - Repayment → Loan.

A relationship check should return zero invalid references. Record any
exceptions and their resolution.

## 8. Important assumptions and limitations

-   Median imputation is a practical training choice, not recovery of
    the original true value.
-   A missing payment date remains unknown; it must not be assumed to be
    the due date or reporting date.
-   The reporting date controls whether an unpaid repayment is Pending
    or Overdue.
-   Risk categories are simple overdue-day flags and are not official
    credit-risk ratings.
