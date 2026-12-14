
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from analysis import analyze_financial_data
from validation import load_and_validate_workbook


class TestFinancialAnalysis(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        file_path = (
            Path(__file__).resolve().parent.parent.parent
            / "Excel"
            / "Banking_Risk_Analysis_Final.xlsx"
        )

        data, warnings = load_and_validate_workbook(
            str(file_path)
        )

        cls.results = analyze_financial_data(data)

    def test_financial_kpis(self):
        kpis = self.results["kpis"]

        self.assertEqual(kpis["Total Customers"], 500)
        self.assertEqual(kpis["Total Loans"], 700)
        self.assertGreater(kpis["Total Loan Amount"], 0)
        self.assertGreater(kpis["Repayments Received"], 0)
        self.assertGreaterEqual(kpis["Outstanding Amount"], 0)

    def test_overdue_loan_metrics(self):
        kpis = self.results["kpis"]

        self.assertEqual(kpis["Overdue Loan Count"], 241)
        self.assertGreaterEqual(
            kpis["Overdue Loan Percentage"], 0
        )
        self.assertLessEqual(
            kpis["Overdue Loan Percentage"], 100
        )

    def test_branch_summary(self):
        branches = self.results["branch_summary"]

        self.assertEqual(len(branches), 20)
        self.assertIn("Branch_Name", branches.columns)
        self.assertIn("Outstanding_Amount", branches.columns)

    def test_loan_category_summary(self):
        categories = self.results["loan_category_summary"]

        self.assertEqual(len(categories), 3)
        self.assertIn("Home", categories["Loan_Type"].values)
        self.assertIn("Personal", categories["Loan_Type"].values)
        self.assertIn("Vehicle", categories["Loan_Type"].values)

    def test_risk_summary(self):
        risk = self.results["risk_summary"]

        self.assertGreater(len(risk), 0)
        self.assertIn("Risk Category", risk.columns)
        self.assertIn("Review Required", risk["Risk Category"].values)

    def test_monthly_loan_summary(self):
        monthly = self.results["monthly_loan_summary"]

        self.assertGreater(len(monthly), 0)
        self.assertIn("Month", monthly.columns)
        self.assertIn("Total_Loans", monthly.columns)
        self.assertIn("Total_Loan_Amount", monthly.columns)

    def test_financial_insights(self):
        insights = self.results["financial_insights"]

        self.assertGreaterEqual(len(insights), 5)

        for insight in insights:
            self.assertIn("Insight", insight)
            self.assertIn("Finding", insight)


if __name__ == "__main__":
    unittest.main()
