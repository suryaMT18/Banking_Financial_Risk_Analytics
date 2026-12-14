
import pandas as pd
import numpy as np
from faker import Faker
from datetime import date
from dateutil.relativedelta import relativedelta
from pathlib import Path

fake = Faker("en_IN")
Faker.seed(42)
np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "Excel"
OUTPUT_FILE = OUTPUT_DIR / "Banking_Risk_Analysis_Raw.xlsx"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

NUM_CUSTOMERS = 500
NUM_LOANS = 700
NUM_REPAYMENTS = 3000
NUM_BRANCHES = 20

CITIES = [
    "Hyderabad", "Bengaluru", "Chennai", "Mumbai",
    "Pune", "Delhi", "Kolkata", "Ahmedabad",
    "Kochi", "Jaipur"
]

EMPLOYMENT_TYPES = [
    "Salaried", "Self-Employed", "Business",
    "Retired", "Unemployed"
]

LOAN_TYPES = ["Personal", "Home", "Vehicle"]
LOAN_STATUSES = ["Approved", "Rejected", "Pending"]
PAYMENT_STATUSES = ["Paid", "Pending", "Overdue", "Partially Paid"]


def generate_branches():
    branches = []

    regions = ["North", "South", "East", "West", "Central"]

    for i in range(NUM_BRANCHES):
        city = CITIES[i % len(CITIES)]

        branches.append({
            "Branch_ID": f"BR{i + 1:03d}",
            "Branch_Name": f"{city} Branch {i // len(CITIES) + 1}",
            "City": city,
            "Region": regions[i % len(regions)]
        })

    return pd.DataFrame(branches)


def generate_customers(branches):
    customers = []

    employment_weights = [0.50, 0.20, 0.15, 0.10, 0.05]

    for i in range(NUM_CUSTOMERS):
        branch = branches.iloc[np.random.randint(len(branches))]

        customers.append({
            "Customer_ID": f"CUST{i + 1001}",
            "Customer_Name": fake.name(),
            "Age": np.random.randint(21, 71),
            "Employment_Type": np.random.choice(
                EMPLOYMENT_TYPES,
                p=employment_weights
            ),
            "Monthly_Income": round(
                np.random.uniform(15000, 250000), 2
            ),
            "City": branch["City"],
            "Branch_ID": branch["Branch_ID"]
        })

    return pd.DataFrame(customers)


def calculate_emi(principal, annual_rate, tenure_months):
    monthly_rate = annual_rate / (12 * 100)

    if monthly_rate == 0:
        return round(principal / tenure_months, 2)

    emi = (
        principal * monthly_rate *
        (1 + monthly_rate) ** tenure_months
    ) / (
        (1 + monthly_rate) ** tenure_months - 1
    )

    return round(emi, 2)


def generate_loans(customers):
    loans = []

    loan_amount_ranges = {
        "Personal": (50000, 1000000),
        "Home": (1000000, 8000000),
        "Vehicle": (200000, 2500000)
    }

    loan_weights = [0.45, 0.30, 0.25]
    status_weights = [0.75, 0.15, 0.10]

    for i in range(NUM_LOANS):
        customer = customers.iloc[
            np.random.randint(len(customers))
        ]

        loan_type = np.random.choice(
            LOAN_TYPES,
            p=loan_weights
        )

        minimum, maximum = loan_amount_ranges[loan_type]

        loan_amount = round(
            np.random.uniform(minimum, maximum), 2
        )

        interest_rate = round(
            np.random.uniform(7, 16), 2
        )

        tenure = int(np.random.choice(
            [12, 24, 36, 48, 60, 84, 120]
        ))

        emi = calculate_emi(
            loan_amount, interest_rate, tenure
        )

        application_date = fake.date_between(
            start_date=date(2024, 1, 1),
            end_date=date(2026, 11, 30)
        )

        loan_status = np.random.choice(
            LOAN_STATUSES,
            p=status_weights
        )

        loans.append({
            "Loan_ID": f"LOAN{i + 1001}",
            "Customer_ID": customer["Customer_ID"],
            "Loan_Type": loan_type,
            "Loan_Amount": loan_amount,
            "Interest_Rate": interest_rate,
            "Loan_Tenure_Months": tenure,
            "EMI_Amount": emi,
            "Application_Date": application_date,
            "Loan_Status": loan_status,
            "Branch_ID": customer["Branch_ID"]
        })

    return pd.DataFrame(loans)


def generate_repayments(loans):
    repayments = []

    approved_loans = loans[
        loans["Loan_Status"] == "Approved"
    ].reset_index(drop=True)

    if approved_loans.empty:
        raise ValueError("No approved loans available.")

    cutoff_date = date(2026, 12, 10)

    for i in range(NUM_REPAYMENTS):
        loan_index = i % len(approved_loans)
        payment_number = (i // len(approved_loans)) + 1

        loan = approved_loans.iloc[loan_index]

        due_date = loan["Application_Date"] + relativedelta(
            months=payment_number
        )

        amount_due = loan["EMI_Amount"]

        status = np.random.choice(
            ["Paid", "Partially Paid", "Unpaid"],
            p=[0.75, 0.15, 0.10]
        )

        payment_date = None

        if status == "Paid":
            amount_paid = amount_due
            payment_date = due_date + relativedelta(
                days=int(np.random.randint(0, 16))
            )
            payment_status = "Paid"

        elif status == "Partially Paid":
            amount_paid = round(
                amount_due * np.random.uniform(0.30, 0.80), 2
            )
            payment_date = due_date + relativedelta(
                days=int(np.random.randint(0, 16))
            )
            payment_status = "Partially Paid"

        else:
            amount_paid = 0

            if due_date > cutoff_date:
                payment_status = "Pending"
            else:
                payment_status = "Overdue"

        repayments.append({
            "Repayment_ID": f"REP{i + 1001}",
            "Loan_ID": loan["Loan_ID"],
            "Due_Date": due_date,
            "Payment_Date": payment_date,
            "Amount_Due": amount_due,
            "Amount_Paid": amount_paid,
            "Payment_Status": payment_status
        })

    return pd.DataFrame(repayments)


def validate_data(customers, loans, repayments, branches):
    assert len(customers) == NUM_CUSTOMERS
    assert len(loans) == NUM_LOANS
    assert len(repayments) == NUM_REPAYMENTS
    assert len(branches) == NUM_BRANCHES

    assert customers["Customer_ID"].is_unique
    assert loans["Loan_ID"].is_unique
    assert repayments["Repayment_ID"].is_unique
    assert branches["Branch_ID"].is_unique

    assert customers["Branch_ID"].isin(
        branches["Branch_ID"]
    ).all()

    assert loans["Customer_ID"].isin(
        customers["Customer_ID"]
    ).all()

    assert loans["Branch_ID"].isin(
        branches["Branch_ID"]
    ).all()

    assert repayments["Loan_ID"].isin(
        loans.loc[
            loans["Loan_Status"] == "Approved", "Loan_ID"
        ]
    ).all()

    assert (customers["Age"] >= 18).all()
    assert (customers["Monthly_Income"] > 0).all()
    assert (loans["Loan_Amount"] > 0).all()
    assert (repayments["Amount_Due"] > 0).all()
    assert (repayments["Amount_Paid"] >= 0).all()

    print("All validation checks passed!")


def introduce_data_quality_issues(customers, loans, repayments):
    issues = []

    def log_issue(sheet, row, column, issue, value, correction):
        issues.append({
            "Sheet_Name": sheet,
            "Excel_Row": row + 2,
            "Column_Name": column,
            "Issue_Type": issue,
            "Introduced_Value": str(value),
            "Expected_Correction": correction
        })

   
    customers.loc[5, "Monthly_Income"] = np.nan

    log_issue(
        "Customer_Details", 5, "Monthly_Income",
        "Missing Value", "Blank",
        "Investigate source or document missing income"
    )

    customers.loc[10, "City"] = None

    log_issue(
        "Customer_Details", 10, "City",
        "Missing Value", "Blank",
        "Verify and standardise customer city"
    )

    
    duplicate_customer = customers.iloc[[20]].copy()
    customers = pd.concat(
        [customers, duplicate_customer],
        ignore_index=True
    )

    log_issue(
        "Customer_Details", 500, "Customer_ID",
        "Duplicate Record",
        duplicate_customer.iloc[0]["Customer_ID"],
        "Identify duplicate and retain the correct customer record"
    )

    
    repayments.loc[5, "Payment_Date"] = None

    log_issue(
        "Repayment_History", 5, "Payment_Date",
        "Missing Value", "Blank",
        "Check payment records and verify whether payment occurred"
    )

    
    for index, date_format in [
        (5, "%d-%m-%Y"),
        (10, "%Y/%m/%d")
    ]:
        original_date = pd.to_datetime(
            loans.loc[index, "Application_Date"]
        )

        formatted_date = original_date.strftime(date_format)

        loans.loc[index, "Application_Date"] = formatted_date

        log_issue(
            "Loan_Applications", index,
            "Application_Date",
            "Inconsistent Date Format",
            formatted_date,
            "Convert all application dates into a consistent date format"
        )

     
    repayment_index = repayments[
        repayments["Payment_Date"].notna()
    ].index[0]

    original_date = pd.to_datetime(
        repayments.loc[repayment_index, "Payment_Date"]
    )

    formatted_date = original_date.strftime("%d/%m/%Y")

    repayments.loc[
        repayment_index, "Payment_Date"
    ] = formatted_date

    log_issue(
        "Repayment_History", repayment_index,
        "Payment_Date",
        "Inconsistent Date Format",
        formatted_date,
        "Standardise payment date format"
    )

   
    approved_index = loans[
        loans["Loan_Status"] == "Approved"
    ].index[0]

    loans.loc[approved_index, "Loan_Status"] = "approved "

    log_issue(
        "Loan_Applications", approved_index,
        "Loan_Status",
        "Inconsistent Status Label",
        "approved ",
        "Standardise status to Approved"
    )

    
    for index in [0, 1]:
        original_status = repayments.loc[
            index, "Payment_Status"
        ]

        if index == 0:
            new_status = str(original_status).lower()
        else:
            new_status = str(original_status).upper()

        repayments.loc[index, "Payment_Status"] = new_status

        log_issue(
            "Repayment_History", index,
            "Payment_Status",
            "Inconsistent Status Label",
            new_status,
            "Standardise payment status labels"
        )

    
    customers.loc[15, "Age"] = 150

    log_issue(
        "Customer_Details", 15, "Age",
        "Unusual Numeric Value", 150,
        "Verify age against the valid age range"
    )

    customers.loc[25, "Monthly_Income"] = -5000

    log_issue(
        "Customer_Details", 25, "Monthly_Income",
        "Unusual Numeric Value", -5000,
        "Investigate and correct negative income"
    )

    loans.loc[30, "Loan_Amount"] = -10000

    log_issue(
        "Loan_Applications", 30, "Loan_Amount",
        "Unusual Numeric Value", -10000,
        "Verify loan amount and correct invalid negative value"
    )

    print("\nIntentional data-quality issues introduced.")

    return customers, loans, repayments, pd.DataFrame(issues)


def export_to_excel(customers, loans, repayments, branches, quality_log):
    with pd.ExcelWriter(
        OUTPUT_FILE,
        engine="openpyxl"
    ) as writer:

        customers.to_excel(
            writer,
            sheet_name="Customer_Details",
            index=False
        )

        loans.to_excel(
            writer,
            sheet_name="Loan_Applications",
            index=False
        )

        repayments.to_excel(
            writer,
            sheet_name="Repayment_History",
            index=False
        )

        branches.to_excel(
            writer,
            sheet_name="Branch_Details",
            index=False
        )

    log_file = BASE_DIR / "Documentation" / "Data_Quality_Log.csv"

    quality_log.to_csv(log_file, index=False)

    print(f"\nRaw Excel workbook created: {OUTPUT_FILE}")
    print(f"Data quality log created: {log_file}")




def main():
    print("BANKING RISK ANALYTICS DATA GENERATION")
    print("--------------------------------------")

    branches = generate_branches()
    print(f"Branches generated: {len(branches)}")

    customers = generate_customers(branches)
    print(f"Customers generated: {len(customers)}")

    loans = generate_loans(customers)
    print(f"Loans generated: {len(loans)}")

    repayments = generate_repayments(loans)
    print(f"Repayments generated: {len(repayments)}")

    
    validate_data(
        customers, loans, repayments, branches
    )

    
    customers, loans, repayments, quality_log = (
        introduce_data_quality_issues(
            customers, loans, repayments
        )
    )

    print(f"Data-quality issues introduced: {len(quality_log)}")

    
    export_to_excel(
        customers, loans, repayments, branches, quality_log
    )

    print("\nDATA GENERATION COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
