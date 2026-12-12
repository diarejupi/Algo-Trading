import unittest
import tempfile
import os

from market_data import(
    load_prices,
    load_market_data,
    get_closing_prices,
    validate_record,
    validate_dates
)

class TestMarketData(unittest.TestCase):
    records = [
        {"close" : 105.0},
        {"close" : 110.0},
        {"close" : 95.0}
    ]
    def test_closing(self):
        self.assertEqual(get_closing_prices(self.records), [105.0 , 110.0, 95.0])


    def test_validate_record(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000
        }

        validate_record(record)

    def test_negative_price(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": -50.0,
            "volume": 50000
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_zero_price(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 0.0,
            "volume": 50000
        }
        with self.assertRaises(ValueError):
            validate_record(record)

    def test_negative_volume(self):
        record={
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": -500
        }
        with self.assertRaises(ValueError):
            validate_record(record)

    def test_close_above_high(self):
        record={
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 120.0,
            "volume": 50000
        }
        with self.assertRaises(ValueError):
            validate_record(record)

    def test_infinite_price(self):
        record={
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": float("inf"),
            "volume": 50000
        }
        with self.assertRaises(ValueError):
            validate_record(record)

    def test_nan_price(self):
        record={
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": float("nan"),
            "volume": 50000
        }
        with self.assertRaises(ValueError):
            validate_record(record)

    def test_invalid_date(self):
        record = {
            "date": "2026-02-30",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_valid_dates(self):
        records = [
            {"date": "2026-12-07"},
            {"date": "2026-12-08"},
            {"date": "2026-12-09"}
        ]

        validate_dates(records)

    def test_duplicate_dates(self):
        records = [
            {"date": "2026-12-07"},
            {"date": "2026-12-07"},
            {"date": "2026-12-09"}
        ]
        with self.assertRaises(ValueError):
            validate_dates(records)

    def test_incorrect_date_order(self):
        records = [
            {"date": "2026-12-08"},
            {"date": "2026-12-07"},
            {"date": "2026-12-09"}
        ]

        with self.assertRaises(ValueError):
            validate_dates(records)

    def test_load_prices(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("100\n105\n110\n95\n115")
            filename = file.name

        try:
            result = load_prices(filename)
            self.assertEqual(result, [100.0, 105.0, 110.0, 95.0, 115.0])
        finally:
            os.remove(filename)

    def test_load_prices_empty_lines(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("100\n\n105\n\n110")
            filename = file.name

        try:
            result = load_prices(filename)
            self.assertEqual(result, [100.0, 105.0, 110.0])
        finally:
            os.remove(filename)

    def test_load_prices_invalid(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("100\nhello\n105")
            filename = file.name

        try:
           with self.assertRaises(ValueError):
               load_prices(filename)

        finally:
            os.remove(filename)

    def test_load_prices_empty(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("")
            filename = file.name

        try:
            with self.assertRaises(ValueError):
                load_prices(filename)
        finally:
            os.remove(filename)

    def test_load_prices_negative(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("100\n-50\n105")
            filename = file.name
    
        try:
            with self.assertRaises(ValueError):
                load_prices(filename)
        finally:
            os.remove(filename)

    def test_load_prices_zero(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("100\n0\n105")
            filename = file.name
        
        try:
            with self.assertRaises(ValueError):
                load_prices(filename)
        finally:
            os.remove(filename)

    def test_load_prices_nan(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("100\nnan\n105")
            filename = file.name
            
        try:
            with self.assertRaises(ValueError):
                load_prices(filename)
        finally:
            os.remove(filename)

    def test_load_prices_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            filename = os.path.join(directory, "missing.txt")

            with self.assertRaises(FileNotFoundError):
                load_prices(filename)

    def test_load_market_data(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("date,open,high,low,close,volume\n")
            file.write("2026-12-07,100,108,98,105,50000\n")
            filename = file.name

        expected = [
            {
                "date": "2026-12-07",
                "open": 100.0,
                "high": 108.0,
                "low": 98.0,
                "close": 105.0,
                "volume": 50000
            }
        ]
        try:
            result = load_market_data(filename)
            self.assertEqual(result, expected)
        finally:
            os.remove(filename)

    def test_csv_missing_column(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("date,open,high,low,close\n")
            file.write("2026-12-07,100,108,98,105\n")
            filename = file.name

        try:
            with self.assertRaises(ValueError):
                load_market_data(filename)
        finally:
            os.remove(filename)

    def test_csv_empty(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("")
            filename = file.name
        try:
            with self.assertRaises(ValueError):
                load_market_data(filename)
        finally:
            os.remove(filename)

    def test_csv_header_only(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
                file.write("date,open,high,low,close,volume\n")
                filename = file.name
        try:
            with self.assertRaises(ValueError):
                load_market_data(filename)
        finally:
            os.remove(filename)

    def test_csv_invalid_record(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("date,open,high,low,close,volume\n")
            file.write("2026-12-07,100,108,98,120,50000\n")
            filename = file.name

        try:
            with self.assertRaises(ValueError):
                load_market_data(filename)
        finally:
            os.remove(filename)

    def test_csv_invalid_date(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
                file.write("date,open,high,low,close,volume\n")
                file.write("2026-02-30,100,108,98,105,50000\n")
                filename = file.name
        try:
            with self.assertRaises(ValueError):
                load_market_data(filename)
        finally:
            os.remove(filename)

    def test_csv_duplicate_dates(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("date,open,high,low,close,volume\n")
            file.write("2026-12-07,100,108,98,105,50000\n")
            file.write("2026-12-07,105,112,103,110,65000\n")
            filename = file.name

        try:
            with self.assertRaises(ValueError):
                load_market_data(filename)
        finally:
            os.remove(filename)

    def test_csv_incorrect_date_order(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
                file.write("date,open,high,low,close,volume\n")
                file.write("2026-12-08,100,108,98,105,50000\n")
                file.write("2026-12-07,105,112,103,110,65000\n")
                filename = file.name
        try:
            with self.assertRaises(ValueError):
                load_market_data(filename)
        finally:
            os.remove(filename)

    def test_csv_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filename = os.path.join(directory, "missing.csv")

            with self.assertRaises(FileNotFoundError):
                load_market_data(filename)

    def test_valid_additional_fields(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": 0.25,
            "stock_splits": 0.0
        }
        validate_record(record)

    def test_zero_adjusted_close(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 0.0
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_negative_adjusted_close(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": -10.0
        }
    
        with self.assertRaises(ValueError):
            validate_record(record)

    def test_negative_dividends(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": -1.0,
            "stock_splits": 0.0
        }
        with self.assertRaises(ValueError):
            validate_record(record)


    def test_zero_dividends(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": 0.0,
            "stock_splits": 0.0
        }
        validate_record(record)

    def test_negative_stock_splits(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": 0.25,
            "stock_splits": -2.0
        }
        with self.assertRaises(ValueError):
            validate_record(record)

    def test_zero_stock_splits(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": 0.25,
            "stock_splits": 0.0
        }
        validate_record(record)

    def test_fractional_stock_split(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": 0.25,
            "stock_splits": 0.5
        }
        validate_record(record)

    def test_nan_adjusted_close(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": float("nan"),
            "dividends": 0.25,
            "stock_splits": 0.0
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_infinite_adjusted_close(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": float("inf"),
            "dividends": 0.25,
            "stock_splits": 0.0
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_nan_dividends(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": float("nan"),
            "stock_splits": 0.0
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_infinite_dividends(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": float("inf"),
            "stock_splits": 0.0
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_nan_stock_splits(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": 0.25,
            "stock_splits": float("nan")
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_infinite_stock_splits(self):
        record = {
            "date": "2026-12-07",
            "open": 100.0,
            "high": 108.0,
            "low": 98.0,
            "close": 105.0,
            "volume": 50000,
            "adj_close": 104.0,
            "dividends": 0.25,
            "stock_splits": float("inf")
        }

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_csv_additional_fields(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
            file.write("date,open,high,low,close,volume,adj_close,dividends,stock_splits\n")
            file.write("2026-12-07,100,108,98,105,50000,104,0.25,0.0\n")
            filename = file.name

        try:
            records = load_market_data(filename)

            self.assertEqual(len(records), 1)
            self.assertEqual(records[0]["adj_close"], 104.0)
            self.assertEqual(records[0]["dividends"], 0.25)
            self.assertEqual(records[0]["stock_splits"], 0.0)

        finally:
            os.remove(filename)

if __name__ == "__main__":
    unittest.main()

    



        

    

        




        