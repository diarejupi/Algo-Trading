import unittest
from indicators import (
    average_price,
    highest_price,
    lowest_price,
    count_increases,
    daily_returns,
    moving_averages,
    exponential_moving_averages
)

class TestIndicators(unittest.TestCase):

    def test_average_price(self):
        self.assertEqual(average_price([10, 20, 30]), 20.0)

    def test_highest_price(self):
        self.assertEqual(highest_price([100, 150, 90, 120]), 150.0)

    def test_lowest_price(self):
        self.assertEqual(lowest_price([100, 150, 90, 120]), 90)
        self.assertEqual(lowest_price([50, 40, 30, 20]), 20)
        self.assertEqual(lowest_price([75]), 75)

    def test_count_increases(self): 
        self.assertEqual(count_increases([100, 105, 110, 95, 115]), 3)
        self.assertEqual(count_increases([40, 30, 20, 10]), 0)
        self.assertEqual(count_increases([10, 20, 30, 40]), 3)
        self.assertEqual(count_increases([50, 50, 50]), 0)
        self.assertEqual(count_increases([100]), 0) 

    def test_daily_returns(self):
        self.assertEqual(daily_returns([100, 120, 90]), [20.0, -25.0])
        self.assertEqual(daily_returns([100, 200, 400]), [100.0, 100.0])
        self.assertEqual(daily_returns([100, 50, 25]), [-50.0, -50.0])
        self.assertEqual(daily_returns([100, 100, 100]), [0.0, 0.0])
        self.assertEqual(daily_returns([100]), [])
        self.assertEqual(daily_returns([]), [])

        result = daily_returns([105, 110])
        self.assertAlmostEqual(result[0], 4.76, places=2)

    def test_moving_averages(self):
        self.assertEqual(moving_averages([10, 20, 30, 40], 2), [15.0, 25.0, 35.0])
        self.assertEqual(moving_averages([10, 20, 30, 40], 1), [10.0, 20.0, 30.0, 40.0])
        self.assertEqual(moving_averages([10, 20, 30, 40], 3), [20.0, 30.0])
        self.assertEqual(moving_averages([10, 20, 30, 40], 4), [25.0])
        self.assertEqual(moving_averages([50], 1), [50.0])

    def test_invalid_period(self):
        with self.assertRaises(ValueError):
            moving_averages([10, 20, 30, 40], 0)

        with self.assertRaises(ValueError):
            moving_averages([10, 20, 30, 40], -2)

        with self.assertRaises(ValueError):
            moving_averages([10, 20, 30, 40], 5)

        with self.assertRaises(ValueError):
            moving_averages([], 3)

    def test_exponential_moving_averages(self):
        prices = [100, 105, 110, 115, 120]

        result = exponential_moving_averages(prices, 3)

        self.assertEqual(result, [105.0, 110.0, 115.0])

    def test_ema_price_changes(self):
        prices = [100, 100, 100, 120, 90]

        result  = exponential_moving_averages(prices, 3)

        self.assertEqual(result, [100.0, 110.0, 100.0])

    def test_ema_constant_prices(self):
        prices = [100, 100, 100, 100, 100]

        result = exponential_moving_averages(prices, 3)

        self.assertEqual(result, [100.0, 100.0, 100.0])

    def test_ema_period_one(self):
        prices = [100, 105, 110, 95, 120]

        result = exponential_moving_averages(prices, 1)

        self.assertEqual(result, prices)

    def test_ema_full_period(self):
        prices = [100, 105, 110, 115, 120]

        result = exponential_moving_averages(prices, 5)

        self.assertEqual(result, [110.0])

    def test_ema_invalid_period(self):
        prices = [100, 105, 110, 115, 120]

        with self.assertRaises(ValueError):
            exponential_moving_averages(prices, 0)

        with self.assertRaises(ValueError):
            exponential_moving_averages(prices, -3)

        with self.assertRaises(ValueError):
            exponential_moving_averages(prices, 6)

    def test_ema_empty_prices(self):
        prices = []
        with self.assertRaises(ValueError):
            exponential_moving_averages(prices, 3)

    def test_ema_fractional_values(self):
        prices = [100, 105, 110, 120, 95]
        result = exponential_moving_averages(prices, 3)
        self.assertEqual(result, [105.0, 112.5, 103.75])


if __name__ == "__main__":
    unittest.main()