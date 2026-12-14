# Part 2 – Testing and Validation

## 1. Introduction

Testing is an important part of the AI-Powered Financial Analysis & Report Generator.

The project uses Python's built-in `unittest` framework to verify individual modules and validate the complete financial analysis workflow.

The testing process checks data validation, financial calculations, AI integration, natural-language question answering, and report generation.

## 2. Testing Framework

**Framework:** Python unittest

The unittest framework is used to create and execute automated test cases.

It helps verify that individual functions produce the expected results and handle invalid inputs appropriately.

## 3. Test Directory Structure

The project contains the following test files:

```text
tests/
├── test_validation.py
├── test_analysis.py
├── test_ai_report.py
├── test_financial_qa.py
├── test_report_builder.py
└── test_complete_workflow.py
```

## 4. Individual Module Testing

### 4.1 Data Validation Testing

**Test File:** `test_validation.py`

Purpose:

Tests the Excel workbook validation functionality.

The tests cover:

- Valid workbook processing.
- Required worksheet validation.
- Required column validation.
- Invalid workbook handling.
- Workbook validation errors.

Recorded result: 5 tests passed.

Execution command:

```powershell
python -m unittest discover -s tests -p "test_validation.py" -v
```

### 4.2 Financial Analysis Testing

**Test File:** `test_analysis.py`

Purpose:

Verifies the financial calculations and summary-generation functions.

The tests cover:

- Data preparation.
- Financial KPI calculations.
- Branch performance summaries.
- Loan category summaries.
- Repayment risk summaries.
- Monthly loan summaries.
- Financial insight generation.

Recorded result: 7 tests passed.

Execution command:

```powershell
python -m unittest discover -s tests -p "test_analysis.py" -v
```

### 4.3 AI Report Testing

**Test File:** `test_ai_report.py`

Purpose:

Tests the AI financial report-generation functionality.

The tests cover:

- Financial result validation.
- Summary consistency checks.
- Financial context preparation.
- AI report validation and generation.

Recorded result: 4 tests passed.

Execution command:

```powershell
python -m unittest discover -s tests -p "test_ai_report.py" -v
```

### 4.4 Financial Q&A Testing

**Test File:** `test_financial_qa.py`

Purpose:

Tests natural-language financial question answering.

The tests cover:

- Question validation.
- Supported financial question handling.
- Financial intent classification.
- Financial result retrieval.
- Unsupported question handling.
- Financial answer generation.

Recorded result: 6 tests passed.

Execution command:

```powershell
python -m unittest discover -s tests -p "test_financial_qa.py" -v
```

### 4.5 Word Report Builder Testing

**Test File:** `test_report_builder.py`

Purpose:

Verifies the generation and structure of the Word financial report.

The tests cover:

- Word report generation.
- Expected report sections.
- Report content validation.

Recorded result: 3 tests passed.

Execution command:

```powershell
python -m unittest discover -s tests -p "test_report_builder.py" -v
```

## 5. Complete Workflow Testing

**Test File:** `test_complete_workflow.py`

Purpose:

Verifies the end-to-end financial analysis workflow.

The integration script executes the major project operations:

1. Loads and validates the banking workbook.
2. Calculates financial KPIs.
3. Generates financial summaries.
4. Identifies measurable financial insights.
5. Generates AI financial explanations.
6. Generates AI interpretations and recommendations.
7. Creates a Word financial report.

The integration workflow was executed successfully during the final test run.

## 6. Test Execution Summary

The following results were recorded during the latest full test execution.

| Test File | Passed Tests |
|---|---:|
| test_validation.py | 5 |
| test_analysis.py | 7 |
| test_ai_report.py | 4 |
| test_financial_qa.py | 6 |
| test_report_builder.py | 3 |
| **Total** | **25** |

## 7. Full Test Execution

The complete test suite was executed using:

```powershell
python -m unittest discover -v
```

### Recorded Test Output

```text
Ran 25 tests in 409.024s

OK
```

All 25 automated unit tests passed successfully.

The complete workflow also executed successfully, including financial analysis, AI report generation, recommendations, and Word report creation.

## 8. Manual Application Testing

In addition to automated testing, the Streamlit application was manually verified.

The following functionality was checked:

- Excel workbook upload.
- Workbook validation.
- Worksheet previews.
- Financial result calculation.
- KPI display.
- Loan category charts.
- Branch analysis charts.
- Monthly loan trend charts.
- Repayment and risk analysis.
- AI-generated recommendations.
- AI financial report generation.
- Natural-language financial Q&A.
- Word report generation and download.
- Excel report generation and download.
- Sidebar navigation between application pages.

The financial Q&A was also manually checked using supported and unsupported questions.

## 9. Testing Limitations

- The complete workflow script is an integration script rather than an additional unittest test case.
- AI-generated output may vary depending on model responses.
- Local AI testing requires the Ollama service and the configured model.
- The test results represent the tested banking workbook and application configuration.

## 10. Final Testing Outcome

The project successfully completed its recorded automated test suite.

**Final result: 25 automated tests passed.**

The integration workflow and manual application checks also completed successfully.

Testing provides confidence that the individual modules work together and that the application can perform the intended financial analysis and reporting operations.