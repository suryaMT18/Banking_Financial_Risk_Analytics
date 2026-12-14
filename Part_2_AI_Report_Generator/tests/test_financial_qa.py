
import sys
import unittest
import json
from pathlib import Path
from unittest.mock import patch, Mock

import pandas as pd
import requests

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from ai_report import answer_financial_question


class TestFinancialQA(unittest.TestCase):

    def setUp(self):
        self.analysis_results = {
            "kpis": {
                "Total Customers": 500,
                "Total Loans": 700,
                "Total Loan Amount": 1299484311.16,
                "Repayments Received": 171435780.11,
                "Outstanding Amount": 32286112.55,
                "Overdue Loan Count": 241,
                "Overdue Loan Percentage": 34.43
            },
            "branch_summary": pd.DataFrame({
                "Branch_Name": ["Kochi Branch 2"],
                "Total_Loans": [700],
                "Total_Loan_Amount": [1299484311.16],
                "Repayments_Received": [171435780.11],
                "Outstanding_Amount": [32286112.55],
                "Overdue_Loans": [241]
            }),
            "loan_category_summary": pd.DataFrame({
                "Loan_Type": ["Home"],
                "Total_Loans": [700],
                "Total_Loan_Amount": [1299484311.16],
                "Repayments_Received": [171435780.11],
                "Outstanding_Amount": [32286112.55],
                "Overdue_Loans": [241]
            }),
            "risk_summary": pd.DataFrame({
                "Risk Category": ["Review Required"],
                "Repayment_Records": [100],
                "Outstanding_Amount": [32286112.55]
            })
        }

    def mock_qwen_response(self, intent):
        response = Mock()
        response.json.return_value = {
            "response": json.dumps({"intent": intent})
        }
        response.raise_for_status.return_value = None
        return response

    @patch("ai_report.requests.post")
    def test_supported_customer_question(self, mock_post):
        mock_post.return_value = self.mock_qwen_response(
            "total_customers"
        )

        answer = answer_financial_question(
            "How many customers are there?",
            self.analysis_results
        )

        self.assertEqual(
            answer,
            "There are 500 customers in the dataset."
        )

    @patch("ai_report.requests.post")
    def test_supported_outstanding_category_question(self, mock_post):
        mock_post.return_value = self.mock_qwen_response(
            "highest_outstanding_category"
        )

        answer = answer_financial_question(
            "Which category has the highest outstanding amount?",
            self.analysis_results
        )

        self.assertIn("Home", answer)
        self.assertIn("₹32,286,112.55", answer)

    @patch("ai_report.requests.post")
    def test_unsupported_question(self, mock_post):
        mock_post.return_value = self.mock_qwen_response(
            "unsupported"
        )

        answer = answer_financial_question(
            "What is the average customer income?",
            self.analysis_results
        )

        self.assertIn(
            "I cannot answer this question",
            answer
        )

    @patch("ai_report.requests.post")
    def test_invalid_qwen_response(self, mock_post):
        response = Mock()
        response.json.return_value = {
            "response": "invalid json"
        }
        response.raise_for_status.return_value = None
        mock_post.return_value = response

        with self.assertRaises(RuntimeError):
            answer_financial_question(
                "How many customers are there?",
                self.analysis_results
            )

    @patch("ai_report.requests.post")
    def test_ollama_connection_error(self, mock_post):
        mock_post.side_effect = requests.exceptions.ConnectionError

        with self.assertRaisesRegex(
            RuntimeError,
            "Unable to connect to Ollama"
        ):
            answer_financial_question(
                "How many customers are there?",
                self.analysis_results
            )

    @patch("ai_report.requests.post")
    def test_empty_question(self, mock_post):
        with self.assertRaises(ValueError):
            answer_financial_question(
                "",
                self.analysis_results
            )

        mock_post.assert_not_called()


if __name__ == "__main__":
    unittest.main()
