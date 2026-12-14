# Part 2 – Limitations and Future Scope

## 1. Introduction

The AI-Powered Financial Analysis & Report Generator provides an interactive platform for analyzing banking financial data, generating AI-powered explanations, answering financial questions, and producing reports.

Although the application meets its primary requirements, there are some limitations that could be addressed in future versions.

This document describes the current limitations and possible enhancements.

## 2. Current Limitations

### 2.1 Local AI Model Dependency

The application uses Ollama with the Qwen 2.5:3B model.

Limitations:

- AI features require Ollama to be installed and running.
- Response speed depends on the computer's available resources.
- Smaller local models may sometimes misunderstand complex financial questions.
- AI-generated explanations may vary between requests.

### 2.2 Excel Workbook Dependency

The application currently expects financial data in a structured Excel workbook.

Limitations:

- The workbook must contain the required worksheet names and columns.
- Missing or incorrectly named worksheets can cause validation errors or warnings.
- The application is not currently connected directly to a banking database or live financial system.

### 2.3 Limited Financial Metrics

The current analysis focuses on selected banking performance indicators.

It includes customer counts, loan counts, loan amounts, repayments, outstanding amounts, and overdue loan information.

Advanced banking metrics such as loan-to-deposit ratio, capital adequacy ratio, and probability of default are not currently implemented.

### 2.4 Natural-Language Question Limitations

The financial Q&A feature supports a defined set of financial question categories.

Limitations:

- Questions outside the supported categories may