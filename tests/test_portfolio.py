import unittest

from stock_market.models import Company
from stock_market.portfolio import Portfolio


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.portfolio = Portfolio(500)
        self.company = Company("ACME", "Acme Works", "Industry", 25)

    def test_buy_and_sell_update_cash_and_holdings(self):
        self.assertEqual(self.portfolio.buy("acme", 4, self.company.price), 100)
        self.assertEqual(self.portfolio.cash, 400)
        self.assertEqual(self.portfolio.holdings["ACME"], 4)

        self.assertEqual(self.portfolio.sell("ACME", 2, 30), 60)
        self.assertEqual(self.portfolio.cash, 460)
        self.assertEqual(self.portfolio.holdings["ACME"], 2)

    def test_portfolio_value_includes_current_share_prices(self):
        self.portfolio.buy("ACME", 4, self.company.price)
        self.company.price = 30

        self.assertEqual(self.portfolio.total_value({"ACME": self.company}), 520)

    def test_rejects_invalid_or_unaffordable_trades(self):
        for shares in (0, -1, 1.5, True):
            with self.subTest(shares=shares):
                with self.assertRaises(ValueError):
                    self.portfolio.buy("ACME", shares, 10)
        with self.assertRaises(ValueError):
            self.portfolio.buy("ACME", 51, 10)
        with self.assertRaises(ValueError):
            self.portfolio.sell("ACME", 1, 10)

    def test_fully_selling_position_removes_holding(self):
        self.portfolio.buy("ACME", 2, 25)
        self.portfolio.sell("ACME", 2, 25)

        self.assertNotIn("ACME", self.portfolio.holdings)


if __name__ == "__main__":
    unittest.main()
