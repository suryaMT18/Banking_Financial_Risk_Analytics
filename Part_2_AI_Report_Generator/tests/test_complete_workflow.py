
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from validation import load_and_validate_workbook
from analysis import analyze_financial_data
from ai_report import (
    generate_financial_report,
    generate_insight_recommendations
)
from report_builder import generate_word_report


project_root = Path(__file__).resolve().parents[2]

workbook_path = (
    project_root
    / "Excel"
    / "Banking_Risk_Analysis_Final.xlsx"
)

print("\nSTEP 1: LOADING EXCEL WORKBOOK")

data, warnings = load_and_validate_workbook(
    workbook_path
)

print("Workbook validation successful!")
print("Sheets loaded:", len(data))

print("\nSTEP 2: FINANCIAL ANALYSIS")

results = analyze_financial_data(data)

print("Financial analysis successful!")
print("Total customers:", results["kpis"]["Total Customers"])
print("Total loans:", results["kpis"]["Total Loans"])

print("\nSTEP 3: FINANCIAL INSIGHTS")

insights = results["financial_insights"]

print("Total insights generated:", len(insights))

for insight in insights:
    print(insight["Insight"])

assert len(insights) >= 5

print("\nSTEP 4: QWEN AI FINANCIAL REPORT")

ai_result = generate_financial_report(results)

assert ai_result["report"]

print("AI financial report generated!")
print("Model:", ai_result["model"])

print("\nSTEP 5: AI INSIGHT RECOMMENDATIONS")

recommendations = generate_insight_recommendations(
    insights
)

assert recommendations

print("AI recommendations generated!")

print("\nSTEP 6: WORD REPORT")

report_path = generate_word_report(
    results,
    ai_result
)

assert Path(report_path).exists()

print("Word report generated:", report_path)

print("\nCOMPLETE WORKFLOW TEST FINISHED SUCCESSFULLY!")
