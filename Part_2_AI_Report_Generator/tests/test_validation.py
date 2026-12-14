
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from validation import (
    load_and_validate_workbook,
    get_workbook_summary
)


class TestWorkbookValidation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.file_path = (
            Path(__file__).resolve().parent.parent.parent
            / "Excel"
            / "Banking_Risk_Analysis_Final.xlsx"
        )

        cls.data, cls.warnings = load_and_validate_workbook(
            str(cls.file_path)
        )

    def test_workbook_loads_successfully(self):
        self.assertIsNotNone(self.data)

    def test_required_sheets_are_loaded(self):
        required_sheets = [
            "Customer_Details",
            "Loan_Applications",
            "Repayment_History",
            "Branch_Details"
        ]

        for sheet in required_sheets:
            self.assertIn(sheet, self.data)

    def test_cleaned_sheets_are_loaded(self):
        cleaned_sheets = [
            "Customer Cleaning",
            "Loan Cleaning",
            "Repayment History Cleaning ",
            "Branch Cleaning"
        ]

        for sheet in cleaned_sheets:
            self.assertIn(sheet, self.data)

    def test_sheets_are_not_empty(self):
        for sheet, df in self.data.items():
            self.assertFalse(df.empty, f"{sheet} is empty")

    def test_workbook_summary(self):
        summary = get_workbook_summary(self.data)

        self.assertEqual(len(summary), len(self.data))

        for details in summary.values():
            self.assertGreater(details["record_count"], 0)
            self.assertGreater(details["column_count"], 0)
            self.assertEqual(len(details["preview"]), 5)


if __name__ == "__main__":
    unittest.main()
