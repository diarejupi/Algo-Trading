import unittest
from strategies import sma_crossover, ema_crossover

class TestStrategies(unittest.TestCase):
    def test_sma_hold_signals(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        signals = sma_crossover(prices, 3, 5)

        self.assertEqual(signals, ["HOLD", "HOLD"])

    def test_sma_buy_sell_signals(self):
        prices = [100, 90, 80, 90, 100, 110, 100, 90, 80]

        signals = sma_crossover(prices, 2, 3)

        self.assertEqual(signals, ["HOLD", "BUY", "HOLD", "HOLD", "SELL", "HOLD"])

    def test_zero_short_period(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        with self.assertRaises(ValueError):
            sma_crossover(prices, 0, 5)

    def test_negative_short_period(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        with self.assertRaises(ValueError):
            sma_crossover(prices, -3, 5)

    def test_zero_long_period(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        with self.assertRaises(ValueError):
            sma_crossover(prices, 3, 0)

    def test_equal_periods(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        with self.assertRaises(ValueError):
            sma_crossover(prices, 3, 3)

    def test_short_greater_than_long(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        with self.assertRaises(ValueError):
            sma_crossover(prices, 5, 3)

    def test_insufficient_prices(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        with self.assertRaises(ValueError):
            sma_crossover(prices, 3, 10)

    def test_constant_prices(self):
        prices = [100, 100, 100, 100, 100, 100, 100]

        signals = sma_crossover(prices, 3, 5)

        self.assertEqual(signals, ["HOLD", "HOLD"])

    def test_negative_long_periods(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        with self.assertRaises(ValueError):
            sma_crossover(prices, 3, -5)

    def test_empty_prices(self):
        prices = []

        with self.assertRaises(ValueError):
            sma_crossover(prices, 3, 5)

    def test_minimum_prices(self):
        prices = [100, 105, 110, 115, 120, 125]

        signals = sma_crossover(prices, 3, 5)

        self.assertEqual(signals, ["HOLD"])

    def test_signal_length(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        signals = sma_crossover(prices, 3, 5)

        self.assertEqual(len(signals), len(prices) - 5)

    def test_prices_equal_long_period(self):
        prices = [100, 105, 110, 115, 120]

        with self.assertRaises(ValueError):
            sma_crossover(prices, 3, 5)


    def test_buy_after_equality(self):
        prices = [100, 100, 100, 110]
        signals = sma_crossover(prices, 2, 3)

        self.assertEqual(signals, ["BUY"])


    def test_sell_after_equality(self):
        prices = [100, 100, 100, 90]
        signals = sma_crossover(prices, 2, 3)

        self.assertEqual(signals, ["SELL"])

    def test_current_equality(self):
        prices = [100, 90, 80, 100]
        signals = sma_crossover(prices, 2, 3)

        self.assertEqual(signals, ["HOLD"])

    def test_ema_buy_signal(self):
        prices = [100, 100, 100, 110]

        signals = ema_crossover(prices, 2, 3)

        self.assertEqual(signals, ["BUY"])

    def test_ema_sell_signal(self):
        prices = [100, 100, 100, 90]

        signals = ema_crossover(prices, 2, 3)

        self.assertEqual(signals, ["SELL"])

    def test_ema_hold_signal(self):
        prices = [100, 100, 100, 100]

        signals = ema_crossover(prices, 2, 3)

        self.assertEqual(signals, ["HOLD"])

    def test_ema_multiple_signals(self):
        prices = [100, 100, 100, 110, 90]

        signals = ema_crossover(prices, 2, 3)

        self.assertEqual(signals, ["BUY", "SELL"])

    def test_ema_invalid_periods(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        with self.assertRaises(ValueError):
            ema_crossover(prices, 0, 5)

        with self.assertRaises(ValueError):
            ema_crossover(prices, -3, 5)

        with self.assertRaises(ValueError):
            ema_crossover(prices, 3, 0)

        with self.assertRaises(ValueError):
            ema_crossover(prices, 3, -5)

        with self.assertRaises(ValueError):
            ema_crossover(prices, 3, 3)

        with self.assertRaises(ValueError):
            ema_crossover(prices, 5, 3)

    def test_ema_insufficient_prices(self):
        prices = [100, 105, 110, 115]

        with self.assertRaises(ValueError):
            ema_crossover(prices, 3, 5)

    def test_ema_empty_prices(self):
        prices = []

        with self.assertRaises(ValueError):
            ema_crossover(prices, 3, 5)

    def test_ema_minimum_prices(self):
        prices = [100, 105, 110, 115, 120, 125]

        signals = ema_crossover(prices, 3, 5)

        self.assertEqual(signals, ["HOLD"])

    def test_ema_signal_length(self):
        prices = [100, 105, 110, 95, 115, 120, 125]

        signals = ema_crossover(prices, 3, 5)
        self.assertEqual(len(signals), len(prices) - 5)




if __name__ == "__main__":
    unittest.main()
    