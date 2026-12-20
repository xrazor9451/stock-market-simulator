import random
import unittest

from stock_market.market import StockMarket, create_default_market
from stock_market.models import Company, MarketEvent, MarketRegime


class StockMarketTests(unittest.TestCase):
    def test_advancing_turn_tracks_history_for_every_company(self):
        market = create_default_market(rng=random.Random(3), event_probability=0)

        result = market.advance_turn()

        self.assertEqual(result.turn, 1)
        self.assertIsNone(result.event)
        for company in market.companies.values():
            self.assertEqual(len(company.history), 2)
            self.assertEqual(result.prices[company.symbol], company.price)
            self.assertGreaterEqual(company.price, 0.01)

    def test_bull_and_bear_regimes_apply_drift(self):
        bull = StockMarket(
            [Company("TEST", "Test Company", "Test", 100, 0)],
            regime=MarketRegime.BULL,
            event_probability=0,
            rng=random.Random(1),
        )
        bear = StockMarket(
            [Company("TEST", "Test Company", "Test", 100, 0)],
            regime=MarketRegime.BEAR,
            event_probability=0,
            rng=random.Random(1),
        )

        self.assertGreater(bull.advance_turn().prices["TEST"], 100)
        self.assertLess(bear.advance_turn().prices["TEST"], 100)

    def test_random_event_is_reported_and_affects_matching_sector(self):
        market = StockMarket(
            [
                Company("ENER", "Energy Company", "Energy", 100, 0),
                Company("TECH", "Tech Company", "Technology", 100, 0),
            ],
            event_probability=1,
            rng=random.Random(1),
        )
        market.rng.choice = lambda events: MarketEvent(
            "Energy breakthrough", 0.1, "Energy"
        )

        result = market.advance_turn()

        self.assertEqual(result.event.name, "Energy breakthrough")
        self.assertEqual(result.prices["ENER"], 110)
        self.assertEqual(result.prices["TECH"], 100)

    def test_market_requires_companies_and_valid_event_probability(self):
        with self.assertRaises(ValueError):
            StockMarket([])
        company = Company("A", "A Company", "Test", 1)
        for probability in (-0.1, 1.1, float("nan")):
            with self.subTest(probability=probability):
                with self.assertRaises(ValueError):
                    StockMarket([company], event_probability=probability)
        with self.assertRaises(ValueError):
            StockMarket([company, Company("a", "Another Company", "Test", 1)])


if __name__ == "__main__":
    unittest.main()
