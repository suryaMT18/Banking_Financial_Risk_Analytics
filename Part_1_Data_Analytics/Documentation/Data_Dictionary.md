# Data Dictionary

This document describes the four synthetic datasets generated for the
Banking & Financial Risk Analytics Platform.

## 1. Customer_Details

  -----------------------------------------------------------------------
  Field             Description       Suggested data    Key / rule
                                      type              
  ----------------- ----------------- ----------------- -----------------
  Customer_ID       Unique customer   Text              Primary key
                    identifier                          

  Customer_Name     Fictional         Text              Synthetic data
                    customer name                       only

  Age               Customer age in   Whole number      Must be within
                    years                               the project's
                                                        accepted age
                                                        range

  Employment_Type   Employment        Text              Salaried,
                    category                            Self-Employed,
                                                        Business,
                                                        Retired,
                                                        Unemployed

  Monthly_Income    Monthly income    Decimal /         Must be
                    amount            currency          non-negative

  City              Customer city     Text              Standardised city
                                                        name

  Branch_ID         Associated branch Text              Foreign key to
                    identifier                          Branch_Details
  -----------------------------------------------------------------------

## 2. Loan_Applications

  ---------------------------------------------------------------------------
  Field                Description       Suggested data    Key / rule
                                         type              
  -------------------- ----------------- ----------------- ------------------
  Loan_ID              Unique loan       Text              Primary key
                       identifier                          

  Customer_ID          Customer          Text              Foreign key to
                       associated with                     Customer_Details
                       the loan                            

  Loan_Type            Loan product      Text              Personal, Home,
                       category                            Vehicle

  Loan_Amount          Principal loan    Decimal /         Positive amount
                       amount            currency          

  Interest_Rate        Interest rate     Decimal           Positive
                                                           percentage

  Loan_Tenure_Months   Loan duration in  Whole number      Positive integer
                       months                              

  EMI_Amount           Monthly           Decimal /         Non-negative
                       instalment amount currency          

  Application_Date     Date of loan      Date              Valid date
                       application                         

  Loan_Status          Application       Text              Approved,
                       decision/status                     Rejected, Pending

  Branch_ID            Branch handling   Text              Foreign key to
                       the loan                            Branch_Details
  ---------------------------------------------------------------------------

## 3. Repayment_History

  -------------------------------------------------------------------------
  Field             Description       Suggested data    Key / rule
                                      type              
  ----------------- ----------------- ----------------- -------------------
  Repayment_ID      Unique repayment  Text              Primary key
                    record identifier                   

  Loan_ID           Loan associated   Text              Foreign key to
                    with the                            Loan_Applications
                    repayment                           

  Due_Date          Scheduled         Date              Valid date
                    repayment date                      

  Payment_Date      Actual date       Date / blank      Blank is allowed
                    payment was made                    when payment date
                                                        is unknown or
                                                        unpaid

  Amount_Due        Amount scheduled  Decimal /         Positive amount
                    for payment       currency          

  Amount_Paid       Amount received   Decimal /         Non-negative
                                      currency          

  Payment_Status    Source payment    Text              Paid, Pending,
                    status                              Overdue, Partially
                                                        Paid
  -------------------------------------------------------------------------

## 4. Branch_Details

  Field         Description                Suggested data type   Key / rule
  ------------- -------------------------- --------------------- -----------------------------------
  Branch_ID     Unique branch identifier   Text                  Primary key
  Branch_Name   Fictional branch name      Text                  Required
  City          Branch city                Text                  Standardised
  Region        Branch region              Text                  North, South, East, West, Central

## 5. Relationships

-   `Branch_Details[Branch_ID]` → `Customer_Details[Branch_ID]`
-   `Branch_Details[Branch_ID]` → `Loan_Applications[Branch_ID]`
-   `Customer_Details[Customer_ID]` → `Loan_Applications[Customer_ID]`
-   `Loan_Applications[Loan_ID]` → `Repayment_History[Loan_ID]`

The Power BI model should use unique identifier columns on the one side
of one-to-many relationships. Avoid creating unnecessary active paths
that produce ambiguous filtering.

## 6. Allowed categories

  -----------------------------------------------------------------------
  Field                               Allowed values
  ----------------------------------- -----------------------------------
  Employment_Type                     Salaried, Self-Employed, Business,
                                      Retired, Unemployed

  Loan_Type                           Personal, Home, Vehicle

  Loan_Status                         Approved, Rejected, Pending

  Payment_Status                      Paid, Pending, Overdue, Partially
                                      Paid

  Region                              North, South, East, West, Central
  -----------------------------------------------------------------------

All names and financial records are fictional and intended for
educational analysis.
