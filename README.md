# Banking & Financial Risk Analytics Platform

An end-to-end banking analytics capstone project combining **Python, Microsoft Excel, Power BI, Generative AI, Streamlit and Ollama**.

The project is divided into two parts:

- **Part 1 – Banking Financial Risk Analysis:** Data generation, Excel data cleaning, financial analysis and Power BI dashboards.
- **Part 2 – AI-Powered Financial Analysis & Report Generator:** Excel workbook validation, Python-based financial analysis, AI-generated explanations, natural-language financial Q&A and automated report generation.

## 1. Business Problem

A fictional mid-sized bank offers personal, home and vehicle loans across multiple branches.

Management needs a consolidated view of customers, loan applications, repayment collections, outstanding balances and repayment-risk indicators.

The project addresses these requirements through data cleaning, financial analysis, interactive dashboards and AI-assisted reporting.

## 2. Project Objectives

- Generate realistic but fictional banking datasets.
- Introduce and document controlled data-quality issues.
- Clean and validate customer, loan, repayment and branch data.
- Calculate loan portfolio and repayment metrics.
- Build interactive Power BI dashboards.
- Develop a Streamlit financial analysis application.
- Integrate a local Generative AI model using Ollama.
- Generate financial insights and recommendations.
- Support natural-language financial questions.
- Generate downloadable Word and Excel reports.
- Maintain project documentation and version control.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Data generation, validation and financial analysis |
| Pandas | Data manipulation and financial calculations |
| NumPy | Numerical operations and synthetic data |
| Faker | Generate fictional customer information |
| OpenPyXL | Excel workbook processing and report generation |
| Microsoft Excel | Data cleaning, formulas and financial summaries |
| Power BI Desktop | Data modelling, DAX measures and dashboards |
| Streamlit | Interactive financial analysis application |
| Ollama | Run local AI models |
| Qwen 2.5:3B | AI report explanations, recommendations and question interpretation |
| python-docx | Generate Word financial reports |
| unittest | Automated testing |
| Git and GitHub | Version control and project publication |

## 4. Repository Structure

```text
Banking-Financial-Risk-Analytics/
│
├── .venv/
│
├── Python/
│   └── generate_banking_data.py
│
├── Excel/
│   ├── Banking_Risk_Analysis_Raw.xlsx
│   └── Banking_Risk_Analysis_Final.xlsx
│
├── PowerBI/
│   └── Banking Financial Risk Analytics.pbix
│
├── Documentation/
│   ├── Project_Requirements.md
│   ├── Data_Dictionary.md
│   ├── Data_Generation_and_Quality_Issues.md
│   ├── Excel_Data_Cleaning.md
│   ├── PowerBI_Model_and_Measures.md
│   ├── Business_Insights.md
│   └── Data_Quality_Log.csv
│
├── Part_2_AI_Report_Generator/
│   ├── app.py
│   ├── validation.py
│   ├── analysis.py
│   ├── ai_report.py
│   ├── report_builder.py
│   ├── requirements.txt
│   │
│   ├── Documentation/
│   │   ├── Requirements.md
│   │   ├── Architecture.md
│   │   ├── Data_Validation.md
│   │   ├── Financial_Analysis.md
│   │   ├── AI_Integration.md
│   │   ├── Report_Generation.md
│   │   ├── Testing.md
│   │   ├── User_Guide.md
│   │   └── Limitations_And_Future_Scope.md
│   │
│   ├── sample_reports/
│   ├── screenshots/
│   │
│   └── tests/
│       ├── test_validation.py
│       ├── test_analysis.py
│       ├── test_ai_report.py
│       ├── test_financial_qa.py
│       ├── test_report_builder.py
│       └── test_complete_workflow.py
│
├── .gitignore
└── README.md
```

## 5. Part 1 – Banking Financial Risk Analysis

### 5.1 Dataset Overview

The project uses four primary banking datasets.

| Dataset | Description | Records |
|---|---|---:|
| Customer_Details | Customer profiles, age, employment, income and branch | 500 |
| Loan_Applications | Loan type, amount, interest rate, tenure, EMI and status | 700 |
| Repayment_History | Due dates, payment dates, amounts due and paid | 3,000 |
| Branch_Details | Branch names, cities and regions | 20 |

All records are synthetic and intended for learning and demonstration.

### 5.2 Data Generation

The Python data-generation script creates fictional banking records and exports them into an Excel workbook.

File: `Python/generate_banking_data.py`

Run from the project root:

```powershell
python Python\generate_banking_data.py
```

### 5.3 Excel Data Cleaning

The raw workbook was preserved as the source dataset. A separate final workbook was prepared for analysis.

The cleaning process included:

- Removing duplicate customer identifiers.
- Handling missing customer income.
- Filling missing customer city information using related branch data.
- Correcting invalid ages.
- Correcting negative income and loan amounts.
- Standardising loan and repayment status values.
- Standardising date formats.
- Preserving missing payment dates rather than inventing dates.
- Calculating outstanding amounts and overdue indicators.
- Creating validation sheets and relationship checks.

Refer to `Documentation/Excel_Data_Cleaning.md` for detailed cleaning rules.

### 5.4 Power BI Dashboard

The Power BI report contains three analytical pages.

**Page 1 – Executive Overview**

- Customer and loan KPIs.
- Total loan amount.
- Repayments received.
- Outstanding amount.
- Portfolio overview and slicers.

**Page 2 – Loan Portfolio Analysis**

- Loan amount by loan type.
- Loan application counts.
- Loan status analysis.
- Top customers by loan amount.

**Page 3 – Repayment and Risk Analysis**

- Repayment status.
- Outstanding amount by risk category.
- Overdue repayment analysis.
- Monthly repayment collections.

Refer to `Documentation/PowerBI_Model_and_Measures.md` for the model, relationships and DAX measures.

## 6. Part 2 – AI-Powered Financial Analysis & Report Generator

### 6.1 Project Overview

Part 2 extends the banking analytics project by introducing an interactive Streamlit application.

Users can upload the prepared Excel workbook, validate its structure, calculate financial KPIs, explore analytical summaries, interact with a local AI model and generate downloadable reports.

### 6.2 Main Features

**1. Excel Upload and Validation**

- Upload banking Excel workbooks.
- Validate required worksheets and columns.
- Display worksheet summaries and data previews.
- Report validation errors and warnings.

**2. Financial Analysis**

Python calculates:

- Total Customers.
- Total Loans.
- Total Loan Amount.
- Repayments Received.
- Outstanding Amount.
- Overdue Loan Count.
- Overdue Loan Percentage.

It also generates branch, loan category, repayment-risk and monthly loan summaries.

**3. AI Financial Report**

The local Qwen model generates qualitative explanations of the financial position using the calculated analysis context.

**4. AI Financial Q&A**

Users can ask natural-language questions about supported financial metrics and summaries.

Python retrieves and formats the actual financial values, while Qwen helps interpret the question.

Unsupported questions receive a fallback response.

**5. AI Insights and Recommendations**

Python identifies measurable financial findings. Qwen provides interpretations and recommendations based on those findings.

**6. Automated Report Generation**

The application supports:

- Word financial report generation.
- Excel analysis report generation.
- AI-generated financial explanations.

### 6.3 Streamlit Navigation

The application includes eight pages:

1. Upload Data
2. Financial Overview
3. Loan Analysis
4. Branch Analysis
5. Risk Analysis
6. AI Insights & Recommendations
7. AI Financial Q&A
8. Generate Reports

### 6.4 Part 2 Modules

| File | Responsibility |
|---|---|
| `app.py` | Streamlit application and user interface |
| `validation.py` | Excel workbook validation |
| `analysis.py` | Financial calculations and insights |
| `ai_report.py` | Ollama integration, AI reports, recommendations and Q&A |
| `report_builder.py` | Word report generation |
| `requirements.txt` | Python dependencies |

## 7. Part 2 – Financial Analysis Results

The following results were obtained from the tested banking workbook.

| Financial Metric | Result |
|---|---:|
| Total Customers | 500 |
| Total Loans | 700 |
| Total Loan Amount | ₹1,29,94,84,311.16 |
| Repayments Received | ₹17,14,35,780.11 |
| Outstanding Amount | ₹3,22,86,112.55 |
| Overdue Loan Count | 241 |
| Overdue Loan Percentage | 34.43% |

The overdue loan count represents distinct loans with at least one repayment classified as overdue. The percentage uses total loans as its denominator.

The analysis also identifies loan category performance, branch-level outstanding amounts, repayment summaries and monthly loan activity.

## 8. AI Integration and Responsible AI

The application uses:

- **AI framework:** Ollama
- **Model:** `qwen2.5:3b`
- **Local API endpoint:** `http://localhost:11434/api/generate`

The system separates financial calculations from AI interpretation.

- Python performs financial calculations.
- Qwen interprets natural-language questions.
- Python retrieves and formats financial answers.
- Qwen generates qualitative explanations and recommendations.

AI-generated recommendations support human review. The application does not automatically approve or reject loans.

Records classified as `Review Required` represent repayment date-validation issues in the source data. They must not be interpreted as confirmed high-credit-risk records.

## 9. How to Run Part 2

### Prerequisites

- Python 3.12
- PowerShell
- Ollama
- Qwen 2.5:3B model
- Required Python dependencies

### Step 1 – Navigate to the Project

```powershell
cd "C:\Users\suryacharang\Documents\Banking-Financial-Risk-Analytics"
```

### Step 2 – Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3 – Install Part 2 Dependencies

```powershell
pip install -r Part_2_AI_Report_Generator\requirements.txt
```

### Step 4 – Start Ollama

Ensure Ollama is running.

If the model is not installed, run:

```powershell
ollama pull qwen2.5:3b
```

### Step 5 – Launch Streamlit

```powershell
streamlit run Part_2_AI_Report_Generator\app.py
```

Open the local URL displayed in the terminal, normally:

```text
http://localhost:8501
```

### Step 6 – Upload the Workbook

Upload:

`Excel/Banking_Risk_Analysis_Final.xlsx`

Validate the workbook and calculate financial results before exploring the dashboard and AI features.

For detailed operating instructions, refer to:

`Part_2_AI_Report_Generator/Documentation/User_Guide.md`

## 10. Testing

Part 2 uses Python's built-in `unittest` framework.

The automated test files cover:

- Workbook validation.
- Financial analysis.
- AI report functionality.
- Financial Q&A.
- Word report generation.

### Recorded Test Results

| Test Module | Passed |
|---|---:|
| Data Validation | 5 |
| Financial Analysis | 7 |
| AI Report | 4 |
| Financial Q&A | 6 |
| Report Builder | 3 |
| **Total** | **25** |

Recorded full test execution:

```text
Ran 25 tests in 409.024s

OK
```

The complete workflow script was also executed successfully during the final test run.

Refer to `Part_2_AI_Report_Generator/Documentation/Testing.md` for details.

## 11. Limitations and Future Scope

Potential improvements include:

- Database integration using MySQL or PostgreSQL.
- Additional banking risk metrics.
- Predictive analytics for repayment risk.
- More advanced natural-language question answering.
- Interactive date and category filters.
- PDF report generation.
- User authentication and role-based access control.
- Cloud deployment and Docker support.

See `Part_2_AI_Report_Generator/Documentation/Limitations_And_Future_Scope.md` for details.

## 12. Project Deliverables

### Part 1

- [x] Python banking data generator.
- [x] Raw Excel workbook.
- [x] Final cleaned Excel workbook.
- [x] Data-quality documentation and log.
- [x] Excel cleaning and validation.
- [x] Power BI report.
- [x] Project documentation.

### Part 2

- [x] Excel upload and validation.
- [x] Python financial analysis.
- [x] Local AI integration using Ollama.
- [x] Natural-language financial Q&A.
- [x] AI insights and recommendations.
- [x] Word report generation.
- [x] Excel report generation.
- [x] Streamlit application.
- [x] Nine documentation files.
- [x] Automated tests – 25 passed.
- [ ] Application screenshots.

### Final Publication

- [ ] Final repository review.
- [ ] Git initialization and commits.
- [ ] GitHub repository publication.
- [ ] Final README and screenshot review.

## 13. Conclusion

The Banking & Financial Risk Analytics Platform demonstrates an end-to-end approach to banking data analysis.

Part 1 establishes the foundation through synthetic data generation, Excel data cleaning, financial calculations and Power BI reporting.

Part 2 extends the solution through Python-based financial analysis, local Generative AI, natural-language financial Q&A, interactive dashboards and automated reporting.

Together, both parts demonstrate practical skills in data analytics, business intelligence, Python development, AI integration, software testing and technical documentation.

**Note:** This is an educational project using synthetic banking data. It is not intended for production banking decisions.