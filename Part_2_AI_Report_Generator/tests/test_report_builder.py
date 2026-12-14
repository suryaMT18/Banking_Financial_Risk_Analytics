
import sys
import unittest
from pathlib import Path
from docx import Document

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from validation import load_and_validate_workbook
from analysis import analyze_financial_data
from ai_report import generate_financial_report
from report_builder import generate_word_report


class TestWordReportBuilder(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.project_folder = (
            Path(__file__).resolve().parent.parent
        )

        workbook_path = (
            cls.project_folder.parent
            / "Excel"
            / "Banking_Risk_Analysis_Final.xlsx"
        )

        data, warnings = load_and_validate_workbook(
            str(workbook_path)
        )

        cls.analysis_results = analyze_financial_data(data)
        cls.ai_result = generate_financial_report(
            cls.analysis_results
        )

    def setUp(self):
        self.output_path = (
            self.project_folder
            / "sample_reports"
            / "test_financial_report.docx"
        )

    def tearDown(self):
        if self.output_path.exists():
            self.output_path.unlink()

    def test_word_report_generation(self):
        report_path = generate_word_report(
            self.analysis_results,
            self.ai_result,
            self.output_path
        )

        self.assertTrue(report_path.exists())
        self.assertGreater(report_path.stat().st_size, 0)

    def test_word_report_is_valid_document(self):
        report_path = generate_word_report(
            self.analysis_results,
            self.ai_result,
            self.output_path
        )

        document = Document(report_path)

        self.assertGreater(len(document.paragraphs), 0)

    def test_word_report_contains_sections(self):
        report_path = generate_word_report(
            self.analysis_results,
            self.ai_result,
            self.output_path
        )

        document = Document(report_path)

        document_text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

        document_text += "\n" + "\n".join(
            cell.text
            for table in document.tables
            for row in table.rows
            for cell in row.cells
        )

        self.assertIn("Executive Summary", document_text)
        self.assertIn("Financial", document_text)


if __name__ == "__main__":
    unittest.main()
