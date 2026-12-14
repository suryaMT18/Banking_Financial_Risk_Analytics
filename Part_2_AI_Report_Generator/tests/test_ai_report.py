
import sys
import unittest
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


class TestAIReport(unittest.TestCase):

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

        cls.analysis_results = analyze_financial_data(data)
        cls.insights = cls.analysis_results["financial_insights"]

    def test_ai_financial_report(self):
        result = generate_financial_report(
            self.analysis_results
        )

        self.assertIn("model", result)
        self.assertEqual(result["model"], "qwen2.5:3b")
        self.assertIn("report", result)
        self.assertTrue(result["report"].strip())

    def test_ai_report_contains_financial_facts(self):
        result = generate_financial_report(
            self.analysis_results
        )

        self.assertIn("financial_facts", result)
        self.assertIn("kpis", result["financial_facts"])

    def test_ai_insight_recommendations(self):
        result = generate_insight_recommendations(
            self.insights
        )

        self.assertIsInstance(result, str)
        self.assertTrue(result.strip())

    def test_invalid_analysis_results(self):
        with self.assertRaises((ValueError, RuntimeError)):
            generate_financial_report({})


if __name__ == "__main__":
    unittest.main()
