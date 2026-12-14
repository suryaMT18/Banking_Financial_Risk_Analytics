
import pandas as pd

REQUIRED_SHEETS = {
    "Customer_Details": [
        "Customer_ID", "Customer_Name", "Age", "Employment_Type",
        "Monthly_Income", "City", "Branch_ID"
    ],
    "Loan_Applications": [
        "Loan_ID", "Customer_ID", "Loan_Type", "Loan_Amount",
        "Interest_Rate", "Loan_Tenure_Months", "EMI_Amount",
        "Application_Date", "Loan_Status", "Branch_ID"
    ],
    "Repayment_History": [
        "Repayment_ID", "Loan_ID", "Due_Date", "Payment_Date",
        "Amount_Due", "Amount_Paid", "Payment_Status"
    ],
    "Branch_Details": [
        "Branch_ID", "Branch_Name", "City", "Region"
    ]
}

CLEANED_SHEETS = {
    "Customer Cleaning": [
        "Customer_ID", "Monthly_Income", "Branch_ID"
    ],
    "Loan Cleaning": [
        "Loan_ID", "Customer_ID", "Loan_Amount",
        "Clean_Loan_Status", "Branch_ID"
    ],
    "Repayment History Cleaning ": [
        "Repayment_ID", "Loan_ID", "Amount_Due", "Amount_Paid",
        "Outstanding Amount", "Calculated Status", "Risk Category"
    ],
    "Branch Cleaning": [
        "Branch_ID", "Branch_Name", "City", "Region"
    ]
}


def load_and_validate_workbook(uploaded_file):
    if uploaded_file is None:
        raise ValueError("Please upload an Excel workbook.")

    if hasattr(uploaded_file, "name"):
        if not uploaded_file.name.lower().endswith(".xlsx"):
            raise ValueError("Only .xlsx files are supported.")

    try:
        if hasattr(uploaded_file, "seek"):
            uploaded_file.seek(0)

        with pd.ExcelFile(uploaded_file) as workbook:
            sheet_names = workbook.sheet_names

            missing_sheets = [
                sheet for sheet in REQUIRED_SHEETS
                if sheet not in sheet_names
            ]

            if missing_sheets:
                raise ValueError(
                    f"Missing required sheets: {missing_sheets}"
                )

            data = {}
            warnings = []
            all_sheets = {**REQUIRED_SHEETS, **CLEANED_SHEETS}

            for sheet, required_columns in all_sheets.items():
                if sheet not in sheet_names:
                    warnings.append(
                        f"Cleaned sheet not found: {sheet}"
                    )
                    continue

                try:
                    df = pd.read_excel(workbook, sheet_name=sheet)
                except Exception as error:
                    raise ValueError(
                        f"Unable to read sheet '{sheet}': {error}"
                    )

                if df.empty:
                    raise ValueError(
                        f"The sheet '{sheet}' is empty."
                    )

                missing_columns = [
                    column for column in required_columns
                    if column not in df.columns
                ]

                if missing_columns:
                    raise ValueError(
                        f"Sheet '{sheet}' is missing columns: "
                        f"{missing_columns}"
                    )

                data[sheet] = df

        return data, warnings

    except ValueError:
        raise
    except Exception as error:
        raise ValueError(
            f"Unable to read Excel workbook: {error}"
        )


def get_workbook_summary(data):
    summary = {}

    for sheet, df in data.items():
        summary[sheet] = {
            "record_count": len(df),
            "column_count": len(df.columns),
            "columns": df.columns.tolist(),
            "preview": df.head(5)
        }

    return summary
