import unittest
from src.etl.normaliser import normalize_year, normalize_ticker

class TestNormaliser(unittest.TestCase):

    def test_year_1(self):
        self.assertEqual(normalize_year("Mar 2024"), 2024)

    def test_year_2(self):
        self.assertEqual(normalize_year("Dec 2019"), 2019)

    def test_year_3(self):
        self.assertEqual(normalize_year("2022"), 2022)

    def test_year_4(self):
        self.assertEqual(normalize_year("FY 2021"), 2021)

    def test_year_5(self):
        self.assertEqual(normalize_year("Mar 2018"), 2018)

    def test_ticker_1(self):
        self.assertEqual(normalize_ticker(" abb "), "ABB")

    def test_ticker_2(self):
        self.assertEqual(normalize_ticker("tcs"), "TCS")

    def test_ticker_3(self):
        self.assertEqual(normalize_ticker("Reliance"), "RELIANCE")

    def test_ticker_4(self):
        self.assertEqual(normalize_ticker("Infosys"), "INFOSYS")

    def test_ticker_5(self):
        self.assertEqual(normalize_ticker("HdfcBank"), "HDFCBANK")

if __name__ == "__main__":
    unittest.main()