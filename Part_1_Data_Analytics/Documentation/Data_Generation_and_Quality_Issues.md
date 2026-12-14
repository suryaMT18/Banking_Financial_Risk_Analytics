# Data Generation and Quality Issues

## 1. Purpose

Python generates a reproducible synthetic banking dataset for Excel
cleaning and Power BI analysis. The records are fictional and should not
be interpreted as real customer or bank data.

## 2. Generation setup

-   Main script: `Python/generate_banking_data.py`
-   Faker locale: `en_IN`
-   Random seed: `42`
-   NumPy seed: `42`
-   Output workbook: `Excel/Banking_Risk_Analysis_Raw.xlsx`
-   Data-quality log: `Documentation/Data_Quality_Log.csv`

## 3. Generated record volumes

  Dataset                                        Generated records
  ------------------- --------------------------------------------
  Branches                                                      20
  Customers             500 before intentional duplicate insertion
  Loan applications                                            700
  Repayment records                                          3,000

The raw customer worksheet contains an additional duplicate customer
record introduced for the cleaning exercise.

## 4. Controlled data-quality issues

The generator introduces 13 intentional issues:

  -----------------------------------------------------------------------------------
                     \# Dataset             Issue introduced   Intended cleaning /
                                                               review
  --------------------- ------------------- ------------------ ----------------------
                      1 Customer_Details    Missing            Replace using a
                                            Monthly_Income     documented
                                                               median-based rule

                      2 Customer_Details    Missing City       Derive city from the
                                                               related Branch_ID
                                                               where valid

                      3 Customer_Details    Duplicate customer Identify and remove
                                            record             duplicate Customer_ID

                      4 Repayment_History   Missing            Preserve as blank and
                                            Payment_Date       flag where relevant;
                                                               do not invent a date

                   5--6 Loan_Applications   Inconsistent       Convert to a
                                            Application_Date   consistent date type
                                            formats            

                      7 Repayment_History   Inconsistent       Convert to a
                                            Payment_Date       consistent date type
                                            format             

                      8 Loan_Applications   Loan_Status has    Trim and standardise
                                            inconsistent       status
                                            case/extra spaces  

                  9--10 Repayment_History   Payment_Status     Trim and standardise
                                            casing             status
                                            inconsistencies    

                     11 Customer_Details    Invalid age value  Replace using a
                                            of 150             documented valid-age
                                                               rule

                     12 Customer_Details    Negative           Replace using a
                                            Monthly_Income of  documented valid
                                            -5000              positive-income rule

                     13 Loan_Applications   Negative           Replace using a
                                            Loan_Amount of     documented valid
                                            -10000             positive-loan-amount
                                                               rule
  -----------------------------------------------------------------------------------

## 5. Why these issues matter

-   Duplicate identifiers can inflate customer counts and distort
    relationships.
-   Missing values can reduce the accuracy of summaries and filters.
-   Inconsistent date formats can prevent correct date calculations and
    time analysis.
-   Inconsistent status labels can split one category into multiple
    categories.
-   Invalid negative or implausible numeric values can distort totals,
    averages and risk reporting.

## 6. Reproducibility and evidence

The generation script prints the number of records created and
validation results. Preserve the generated raw workbook and the CSV
data-quality log as evidence. If the script is run again, compare the
new output with the version used for the final Excel and Power BI work.
