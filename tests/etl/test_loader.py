import unittest
import os

class TestLoader(unittest.TestCase):

    def test_companies_exists(self):
        self.assertTrue(os.path.exists("data/processed/companies.csv"))

    def test_profit_exists(self):
        self.assertTrue(os.path.exists("data/processed/profitandloss.csv"))

    def test_balance_exists(self):
        self.assertTrue(os.path.exists("data/processed/balancesheet.csv"))

    def test_cashflow_exists(self):
        self.assertTrue(os.path.exists("data/processed/cashflow.csv"))

    def test_ratios_exists(self):
        self.assertTrue(os.path.exists("data/processed/financial_ratios.csv"))

if __name__ == "__main__":
    unittest.main()