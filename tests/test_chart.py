import unittest

from stock_market.chart import render_chart


class ChartTests(unittest.TestCase):
    def test_renders_price_range_and_points(self):
        chart = render_chart([10, 15, 12], width=5, height=3)

        self.assertIn("15.00", chart)
        self.assertIn("10.00", chart)
        self.assertEqual(chart.count("*"), 3)

    def test_constant_prices_and_invalid_inputs(self):
        self.assertEqual(render_chart([5, 5], height=4).count("*"), 2)
        with self.assertRaises(ValueError):
            render_chart([])
        with self.assertRaises(ValueError):
            render_chart([1], width=1)


if __name__ == "__main__":
    unittest.main()
