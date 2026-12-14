# Project Requirements

## Project title

**Banking & Financial Risk Analytics Platform**

## Business scenario

A fictional mid-sized bank provides personal, home and vehicle loans.
Management wants to analyse customer and loan information, repayment
collections, overdue balances and simplified risk indicators across
branches.

## Business objectives

1.  Consolidate customer, loan, repayment and branch datasets.
2.  Identify and correct data-quality issues.
3.  Calculate loan and repayment metrics.
4.  Categorise repayment records using documented overdue-day rules.
5.  Build an interactive Power BI report.
6.  Present at least five evidence-based business insights.
7.  Publish the project using GitHub version control.

## Technology workflow and deliverables

  -----------------------------------------------------------------------
  Phase             Technology        Requirements      Deliverable
  ----------------- ----------------- ----------------- -----------------
  1                 Generative AI +   Design datasets,  Python program
                    Python            generate          and raw workbook
                                      synthetic         
                                      records,          
                                      introduce         
                                      controlled        
                                      quality issues    
                                      and export a      
                                      multi-sheet       
                                      workbook          

  2                 Microsoft Excel   Clean all four    Final workbook
                                      datasets,         and cleaning log
                                      calculate         
                                      required fields,  
                                      validate records  
                                      and relationships 

  3                 Power BI          Import final      `.pbix` report
                                      workbook, create  and insights
                                      relationships and 
                                      DAX measures,     
                                      build three       
                                      report pages and  
                                      slicers           

  4                 GitHub            Commit project    GitHub repository
                                      files, create a   
                                      documentation     
                                      branch and pull   
                                      request, merge    
                                      and check for     
                                      secrets           
  -----------------------------------------------------------------------

## Dataset requirements

  ------------------------------------------------------------------------
  Dataset               Required fields                      Target volume
  --------------------- --------------------- ----------------------------
  Customer Details      Customer_ID,                                   500
                        Customer_Name, Age,   
                        Employment_Type,      
                        Monthly_Income, City, 
                        Branch_ID             

  Loan Applications     Loan_ID, Customer_ID,                          700
                        Loan_Type,            
                        Loan_Amount,          
                        Interest_Rate,        
                        Loan_Tenure_Months,   
                        EMI_Amount,           
                        Application_Date,     
                        Loan_Status,          
                        Branch_ID             

  Repayment History     Repayment_ID,                                3,000
                        Loan_ID, Due_Date,    
                        Payment_Date,         
                        Amount_Due,           
                        Amount_Paid,          
                        Payment_Status        

  Branch Details        Branch_ID,                                      20
                        Branch_Name, City,    
                        Region                
  ------------------------------------------------------------------------

## Excel requirements

### Customer data

-   Identify and handle duplicate Customer_ID values.
-   Identify and treat missing customer information.
-   Standardise city and employment labels.
-   Inspect invalid age and unusual income values.
-   Maintain consistent identifiers and data types.

### Loan portfolio

-   Use Personal, Home and Vehicle loan categories.
-   Calculate total, average and highest loan amount.
-   Identify the highest-value loan.
-   Summarise Approved, Rejected and Pending applications.
-   Identify customers with multiple loans.

### Repayment analysis

-   Calculate total amount due, total amount paid and outstanding
    amount.
-   Identify missed, partial and late repayments.
-   Calculate overdue days and document the treatment of unpaid records.
-   Classify repayments as Paid, Pending, Overdue or Partially Paid.

### Risk categorisation

Use the specified training rules:

    Overdue days Risk category
  -------------- ---------------
               0 Low
           1--30 Medium
          31--60 High
    More than 60 Critical

Records with date problems should be flagged for review rather than
assigned a misleading risk category.

### Final workbook

-   Clean all four datasets.
-   Check Customer_ID, Loan_ID and Branch_ID relationships.
-   Document corrections and assumptions.
-   Save as `Banking_Risk_Analysis_Final.xlsx`.
-   Retain `Banking_Risk_Analysis_Raw.xlsx`.

## Power BI requirements

### Data model

Import the four cleaned datasets and create appropriate relationships.
Check key uniqueness, one-to-many cardinality, filter direction and
ambiguous paths.

### Required KPI measures

-   Total customers
-   Total loans
-   Total loan amount
-   Total outstanding amount
-   Total repayments received
-   Average loan amount
-   Overdue repayment/account count and percentage
-   High-risk accounts

Document the exact denominator used for every percentage.

### Required report pages

1.  **Executive Overview** --- headline KPIs, portfolio summary,
    high-level trends and slicers.
2.  **Loan Portfolio Analysis** --- loan category, branch, city and
    customer-segment comparisons.
3.  **Repayment and Risk Analysis** --- repayment trends, overdue
    records, outstanding amounts and risk categories.

### Business insights

Provide at least five insights supported by report evidence. Explain
which branches or loan categories may require further review. Do not
claim that a simplified risk flag proves a customer will default.

## GitHub requirements

-   Repository name: `Banking-Financial-Risk-Analytics`.
-   Publish source code, raw and final workbooks, Power BI report and
    documentation.
-   Use meaningful commits.
-   Create a separate branch for documentation improvements.
-   Raise and merge a pull request.
-   Check that no passwords, API keys, tokens or other secrets are
    committed.

## Important project boundaries

-   Use synthetic and fictional data only.
-   Keep the raw workbook as evidence.
-   Power BI must use the final cleaned workbook, not a separately
    regenerated dataset.
-   Simplified risk categories are analytical indicators, not official
    credit scores or regulatory decisions.
