# Part 2 – Application User Guide

## 1. Introduction

This user guide explains how to install, configure, launch, and use the Banking & Financial Risk Analytics application.

The application provides an interactive Streamlit dashboard for financial analysis, AI-powered explanations, natural-language financial question answering, and report generation.

## 2. Prerequisites

The following software is required:

| Software | Purpose |
|---|---|
| Python 3.12 | Run the application |
| Visual Studio Code | Code editing |
| PowerShell | Execute commands |
| Ollama | Run the local AI model |
| Microsoft Excel | View and prepare Excel workbooks |
| Web Browser | Access the Streamlit dashboard |

## 3. Project Setup

### Step 1 – Open the Project Folder

Open PowerShell and navigate to the Part 2 project directory.

```powershell
cd "C:\Users\suryacharang\Documents\Banking-Financial-Risk-Analytics\Part_2_AI_Report_Generator"
```

### Step 2 – Activate the Virtual Environment

Activate the existing Python virtual environment.

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3 – Install Dependencies

Install the required Python packages.

```powershell
pip install -r requirements.txt
```

### Step 4 – Configure Ollama

Ensure Ollama is installed and running.

Download the required model if it is not already available:

```powershell
ollama pull qwen2.5:3b
```

Verify the installed model:

```powershell
ollama list
```

The application uses Qwen 2.5:3B through the local Ollama API.

## 4. Launching the Application

From the `Part_2_AI_Report_Generator` directory, run:

```powershell
streamlit run app.py
```

Streamlit starts the application and provides a local browser address.

Open the displayed local URL in a web browser, normally:

```text
http://localhost:8501
```

## 5. Using the Application

The application contains eight main navigation pages.

### 5.1 Upload Data

Purpose:

Upload and validate the banking financial workbook.

Steps:

1. Open the Upload Data page.
2. Click the Excel workbook upload area.
3. Select `Banking_Risk_Analysis_Final.xlsx`.
4. Wait for workbook validation.
5. Review the worksheet summary.
6. Review any validation warnings.
7. Select worksheets to preview their data.
8. Click Calculate Financial Results.

After successful analysis, the calculated results