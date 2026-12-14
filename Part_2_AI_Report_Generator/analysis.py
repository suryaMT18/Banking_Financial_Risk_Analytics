
import pandas as pd


def prepare_data(data):
    customers = data["Customer Cleaning"].copy()
    loans = data["Loan Cleaning"].copy()
    repayments = data["Repayment History Cleaning "].copy()
    branches = data["Branch Cleaning"].copy()

    loans["Loan_Amount"] = pd.to_numeric(
        loans["Loan_Amount"], errors="coerce"
    ).fillna(0)

    repayments["Amount_Paid"] = pd.to_numeric(
        repayments["Amount_Paid"], errors="coerce"
    ).fillna(0)

    repayments["Outstanding Amount"] = pd.to_numeric(
        repayments["Outstanding Amount"], errors="coerce"
    ).fillna(0)

    return customers, loans, repayments, branches


def calculate_financial_kpis(data):
    customers, loans, repayments, branches = prepare_data(data)

    total_customers = customers["Customer_ID"].nunique()
    total_loans = loans["Loan_ID"].nunique()
    total_loan_amount = loans["Loan_Amount"].sum()
    repayments_received = repayments["Amount_Paid"].sum()
    outstanding_amount = repayments["Outstanding Amount"].sum()

    overdue_loans = repayments.loc[
        repayments["Calculated Status"].astype(str).str.strip().str.lower()
        == "overdue",
        "Loan_ID"
    ].nunique()

    overdue_percentage = (
        overdue_loans / total_loans * 100
        if total_loans else 0
    )

    return {
        "Total Customers": int(total_customers),
        "Total Loans": int(total_loans),
        "Total Loan Amount": round(total_loan_amount, 2),
        "Repayments Received": round(repayments_received, 2),
        "Outstanding Amount": round(outstanding_amount, 2),
        "Overdue Loan Count": int(overdue_loans),
        "Overdue Loan Percentage": round(overdue_percentage, 2)
    }


def generate_branch_summary(data):
    customers, loans, repayments, branches = prepare_data(data)

    repayment_summary = (
        repayments.groupby("Loan_ID")
        .agg(
            Repayments_Received=("Amount_Paid", "sum"),
            Outstanding_Amount=("Outstanding Amount", "sum")
        )
        .reset_index()
    )

    overdue_summary = (
        repayments[
            repayments["Calculated Status"].astype(str).str.strip().str.lower()
            == "overdue"
        ]
        .groupby("Loan_ID")
        .size()
        .reset_index(name="Overdue_Flag")
    )

    overdue_summary["Overdue_Flag"] = 1

    loan_data = loans.merge(
        repayment_summary,
        on="Loan_ID",
        how="left"
    )

    loan_data = loan_data.merge(
        overdue_summary,
        on="Loan_ID",
        how="left"
    )

    loan_data["Repayments_Received"] = (
        loan_data["Repayments_Received"].fillna(0)
    )

    loan_data["Outstanding_Amount"] = (
        loan_data["Outstanding_Amount"].fillna(0)
    )

    loan_data["Overdue_Flag"] = (
        loan_data["Overdue_Flag"].fillna(0)
    )

    branch_data = loan_data.merge(
        branches[["Branch_ID", "Branch_Name", "City", "Region"]],
        on="Branch_ID",
        how="left"
    )

    branch_summary = (
        branch_data.groupby(
            ["Branch_ID", "Branch_Name", "City", "Region"],
            dropna=False
        )
        .agg(
            Total_Loans=("Loan_ID", "nunique"),
            Total_Loan_Amount=("Loan_Amount", "sum"),
            Repayments_Received=("Repayments_Received", "sum"),
            Outstanding_Amount=("Outstanding_Amount", "sum"),
            Overdue_Loans=("Overdue_Flag", "sum")
        )
        .reset_index()
    )

    amount_columns = [
        "Total_Loan_Amount",
        "Repayments_Received",
        "Outstanding_Amount"
    ]

    branch_summary[amount_columns] = (
        branch_summary[amount_columns].round(2)
    )

    branch_summary["Overdue_Loans"] = (
        branch_summary["Overdue_Loans"].astype(int)
    )

    return branch_summary


def generate_loan_category_summary(data):
    customers, loans, repayments, branches = prepare_data(data)

    repayment_summary = (
        repayments.groupby("Loan_ID")
        .agg(
            Repayments_Received=("Amount_Paid", "sum"),
            Outstanding_Amount=("Outstanding Amount", "sum")
        )
        .reset_index()
    )

    overdue_summary = (
        repayments[
            repayments["Calculated Status"].astype(str).str.strip().str.lower()
            == "overdue"
        ]
        .groupby("Loan_ID")
        .size()
        .reset_index(name="Overdue_Loans")
    )

    overdue_summary["Overdue_Loans"] = 1

    loan_data = loans.merge(
        repayment_summary,
        on="Loan_ID",
        how="left"
    )

    loan_data = loan_data.merge(
        overdue_summary,
        on="Loan_ID",
        how="left"
    )

    loan_data[
        ["Repayments_Received", "Outstanding_Amount", "Overdue_Loans"]
    ] = loan_data[
        ["Repayments_Received", "Outstanding_Amount", "Overdue_Loans"]
    ].fillna(0)

    category_summary = (
        loan_data.groupby("Loan_Type")
        .agg(
            Total_Loans=("Loan_ID", "nunique"),
            Total_Loan_Amount=("Loan_Amount", "sum"),
            Repayments_Received=("Repayments_Received", "sum"),
            Outstanding_Amount=("Outstanding_Amount", "sum"),
            Overdue_Loans=("Overdue_Loans", "sum")
        )
        .reset_index()
    )

    amount_columns = [
        "Total_Loan_Amount",
        "Repayments_Received",
        "Outstanding_Amount"
    ]

    category_summary[amount_columns] = (
        category_summary[amount_columns].round(2)
    )

    category_summary["Overdue_Loans"] = (
        category_summary["Overdue_Loans"].astype(int)
    )

    return category_summary


def generate_monthly_loan_summary(data):
    customers, loans, repayments, branches = prepare_data(data)

    loans["Clean_Application_Date"] = pd.to_datetime(
        loans["Clean_Application_Date"],
        errors="coerce"
    )

    loans = loans.dropna(subset=["Clean_Application_Date"])

    loans["Month"] = (
        loans["Clean_Application_Date"].dt.to_period("M").astype(str)
    )

    monthly_summary = (
        loans.groupby("Month")
        .agg(
            Total_Loans=("Loan_ID", "nunique"),
            Total_Loan_Amount=("Loan_Amount", "sum")
        )
        .reset_index()
        .sort_values("Month")
    )

    monthly_summary["Total_Loan_Amount"] = (
        monthly_summary["Total_Loan_Amount"].round(2)
    )

    return monthly_summary

def get_risk_summary(data):
    customers, loans, repayments, branches = prepare_data(data)

    repayments["Risk Category"] = (
        repayments["Risk Category"]
        .replace({"Review Date": "Review Required"})
    )

    risk_summary = (
        repayments.groupby("Risk Category", dropna=False)
        .agg(
            Repayment_Records=("Repayment_ID", "count"),
            Outstanding_Amount=("Outstanding Amount", "sum")
        )
        .reset_index()
    )

    risk_summary["Outstanding_Amount"] = (
        risk_summary["Outstanding_Amount"].round(2)
    )

    return risk_summary


def generate_financial_insights(
    kpis,
    branch_summary,
    category_summary,
    monthly_summary
):
    insights = []

    highest_category = category_summary.loc[
        category_summary["Total_Loan_Amount"].idxmax()
    ]

    highest_branch = branch_summary.loc[
        branch_summary["Outstanding_Amount"].idxmax()
    ]

    highest_overdue_category = category_summary.loc[
        category_summary["Overdue_Loans"].idxmax()
    ]

    highest_outstanding_category = category_summary.loc[
        category_summary["Outstanding_Amount"].idxmax()
    ]

    highest_month = monthly_summary.loc[
        monthly_summary["Total_Loans"].idxmax()
    ]

    insights.append({
        "Insight": "Highest Loan Category",
        "Finding": (
            f"{highest_category['Loan_Type']} loans have the "
            f"highest total loan amount of "
            f"₹{highest_category['Total_Loan_Amount']:,.2f}."
        )
    })

    insights.append({
        "Insight": "Highest Outstanding Branch",
        "Finding": (
            f"{highest_branch['Branch_Name']} has the highest "
            f"outstanding amount of "
            f"₹{highest_branch['Outstanding_Amount']:,.2f}."
        )
    })

    insights.append({
        "Insight": "Highest Overdue Loan Category",
        "Finding": (
            f"{highest_overdue_category['Loan_Type']} loans have "
            f"{highest_overdue_category['Overdue_Loans']} overdue loans."
        )
    })

    insights.append({
        "Insight": "Highest Outstanding Loan Category",
        "Finding": (
            f"{highest_outstanding_category['Loan_Type']} loans have "
            f"the highest category outstanding amount of "
            f"₹{highest_outstanding_category['Outstanding_Amount']:,.2f}."
        )
    })

    insights.append({
        "Insight": "Highest Monthly Loan Activity",
        "Finding": (
            f"{highest_month['Month']} recorded "
            f"{highest_month['Total_Loans']} loan applications."
        )
    })

    insights.append({
        "Insight": "Overall Overdue Loan Percentage",
        "Finding": (
            f"{kpis['Overdue Loan Percentage']:.2f}% of loans "
            f"have at least one overdue repayment record."
        )
    })

    return insights




def analyze_financial_data(data):
    kpis = calculate_financial_kpis(data)
    branch_summary = generate_branch_summary(data)
    category_summary = generate_loan_category_summary(data)
    monthly_summary = generate_monthly_loan_summary(data)
    risk_summary = get_risk_summary(data)

    insights = generate_financial_insights(
        kpis,
        branch_summary,
        category_summary,
        monthly_summary
    )

    return {
        "kpis": kpis,
        "branch_summary": branch_summary,
        "loan_category_summary": category_summary,
        "monthly_loan_summary": monthly_summary,
        "risk_summary": risk_summary,
        "financial_insights": insights
    }
