import unittest
import os
import pandas as pd

class TestValidator(unittest.TestCase):

    def test_validation_report_exists(self):
        self.assertTrue(
            os.path.exists("output/validation_failures.csv")
        )

    def test_load_audit_exists(self):
        self.assertTrue(
            os.path.exists("output/load_audit.csv")
        )

    def test_companies_count(self):
        df = pd.read_csv("data/processed/companies.csv")
        self.assertEqual(len(df), 92)

    def test_sector_count(self):
        df = pd.read_csv("data/processed/sectors.csv")
        self.assertGreater(len(df), 50)

    def test_profit_rows(self):
        df = pd.read_csv("data/processed/profitandloss.csv")
        self.assertGreater(len(df), 1000)

if __name__ == "__main__":
    unittest.main()