# Part 2 – AI-Powered Financial Analysis & Report Generator

## 1. Project Overview

Part 2 extends the Banking & Financial Risk Analytics project by introducing an AI-powered financial analysis and reporting application.

The application uses Python, Pandas, Streamlit, and a locally hosted Qwen language model through Ollama to analyze banking financial data, generate financial explanations, answer natural-language questions, and produce downloadable reports.

The system uses Python for all financial calculations and AI for interpreting calculated results and generating qualitative explanations.

## 2. Project Objectives

- Develop an interactive financial analysis application.
- Upload and validate an Excel banking workbook.
- Calculate financial performance indicators using Pandas.
- Integrate a locally hosted Large Language Model.
- Generate AI-powered financial explanations and recommendations.
- Support natural-language financial questions.
- Generate professional Word and Excel reports.
- Maintain accuracy by separating numerical calculations from AI-generated explanations.

## 3. Functional Requirements

### Q17 – Excel Upload and Data Validation

The application must:

- Allow users to upload an Excel workbook.
- Validate the required worksheets.
- Validate required columns.
- Identify missing or invalid worksheets and columns.
- Display workbook validation results.
- Display worksheet record counts and column counts.
- Provide a preview of uploaded worksheet data.

### Q18 – Financial Analysis Using Python

The application must calculate financial indicators using Pandas.

Required metrics include:

- Total Customers
- Total Loans
- Total Loan Amount
- Repayments Received
- Outstanding Amount
- Overdue Loan Count
- Overdue Loan Percentage

The application must also generate:

- Branch Performance Summary
- Loan Category Summary
- Repayment and Risk Summary
- Monthly Loan Summary

### Q19 – Generative AI Integration

The application must integrate a Generative AI model to produce financial explanations.

Implementation:

- Ollama is used to run a local language model.
- Qwen 2.5:3B is used for AI-generated explanations.
- Python-calculated financial results provide the analytical foundation.
- AI generates qualitative interpretations and management recommendations.

### Q20 – Natural-Language Financial Question Answering

The application must allow users to ask financial questions using natural language.

Examples:

- How many customers are in the dataset?
- What is the total outstanding amount?
- Which loan category has the highest outstanding amount?
- Which branch has the highest outstanding amount?
- What percentage of loans are overdue?

The system must also handle unsupported questions appropriately instead of inventing financial information.

### Q21 – Financial Insights and Recommendations

The application must generate at least five measurable financial insights using Python.

AI must interpret these findings and provide recommendations based on the calculated results.

### Q22 – Automated Financial Report Generation

The application must generate a structured Word report containing:

- Financial KPI Summary
- Loan Category Analysis
- Branch Performance Analysis
- Repayment and Risk Analysis
- AI-Generated Financial Explanations

The application must allow users to download the generated report.

An additional Excel analysis report is also provided.

## 4. Technical Requirements

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas |
| User Interface | Streamlit |
| AI Model | Qwen 2.5:3B |
| Local Model Runtime | Ollama |
| Excel Processing | OpenPyXL |
| Word Report Generation | python-docx |
| Testing | Python unittest |

## 5. Non-Functional Requirements

- Financial calculations must be performed using Python.
- AI must not independently calculate or invent financial figures.
- The application must handle workbook validation errors.
- The application must provide clear error messages.
- The application must support an interactive user interface.
- Financial analysis results must remain consistent across reports and Q&A responses.
- The application should use local AI processing through Ollama.

## 6. Data Accuracy and Responsible AI

- AI-generated explanations must be based on calculated financial results.
- Unsupported questions must receive an appropriate fallback response.
- Data-quality issues must be distinguished from confirmed financial risk.
- Customer-level financial information must not be unnecessarily sent to the AI model.
- AI recommendations must support human review rather than automatically approve or reject loans.

## 7. Expected Outcome

A functional AI-powered banking financial analysis application that validates Excel workbooks, calculates financial KPIs, generates measurable insights, answers natural-language questions, and produces downloadable financial reports.