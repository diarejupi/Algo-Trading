import math
import csv
from datetime import datetime


def validate_record(record):
    try:
        datetime.strptime(record["date"], "%Y-%m-%d")
    except ValueError:
        raise ValueError(f"Invalid date: {record['date']}")
    
    for key in ["open", "high", "low", "close"]:
        price = record[key]

        if not math.isfinite(price):
            raise ValueError("Price must be finite")

        if price <= 0:
            raise ValueError("Price must be positive")

    if record["high"] < record["low"]:
        raise ValueError("High cannot be below low")
    if record["open"] > record["high"]:
        raise ValueError("Open cannot be above high")
    if record["close"] > record["high"]:
        raise ValueError("Close cannot be above high")
    if record["open"] < record["low"]:
        raise ValueError("Open cannot be below low")
    if record["close"] < record["low"]:
        raise ValueError("Close cannot be below low")
    if record["volume"] < 0:
        raise ValueError("Volume cannot be lower than zero")

    if "adj_close" in record:
        if not math.isfinite(record["adj_close"]) or record["adj_close"] <= 0:
            raise ValueError("Invalid adjusted closing price")
                
    if "dividends" in record:
        if not math.isfinite(record["dividends"]) or record["dividends"] < 0:
            raise ValueError("Invalid dividend value")

    if "stock_splits" in record:
        if not math.isfinite(record["stock_splits"]) or record["stock_splits"] < 0:
            raise ValueError ("Invali stock split value")

def validate_dates(records):
    for i in range(1, len(records)):
        current = datetime.strptime(records[i]["date"], "%Y-%m-%d")
        previous = datetime.strptime(records[i - 1]["date"], "%Y-%m-%d")

        if current == previous:
            raise ValueError("Duplicate date")

        if current < previous:
            raise ValueError("Dates must be in chronological order")

def load_market_data(filename):
    records = []
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        required_columns = ["date", "open", "high", "low", "close", "volume"]
        if reader.fieldnames is None:
            raise ValueError("Csv file is empty")

        for column in required_columns:
            if column not in reader.fieldnames:
                raise ValueError(f"Missing required column: {column}")

        for row in reader:
            record = {
                "date": row["date"],
                "open": float(row["open"]),
                "high": float(row["high"]),
                "low": float(row["low"]),
                "close": float(row["close"]),
                "volume": int(row["volume"])
            }
            if "adj_close" in row:
                record["adj_close"] = float(row["adj_close"])

            if "dividends" in row:
                record["dividends"] = float(row["dividends"])

            if "stock_splits" in row:
                record["stock_splits"] = float(row["stock_splits"])


            validate_record(record)
            records.append(record)


    if records == []:
        raise ValueError("No market data found in the CSV file")
    
    validate_dates(records)
    
    return records



def get_closing_prices(records):
    prices = []

    for record in records:
        closing = record["close"]
        prices.append(closing)

    return prices
            

def load_prices(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"Market data file not found: {filename}")

    lines = content.splitlines()
    prices = []

    for line in lines:
        line = line.strip()
        
        if line == "":
            continue
        try: 
            newnumber = float(line)
        except ValueError:
            raise ValueError(f"Invalid price: {line}")

        if not math.isfinite(newnumber):
            raise ValueError("Price must be finite")

        if newnumber <= 0:
            raise ValueError("Price must be positive")

        
        prices.append(newnumber)

    if prices == []:
        raise ValueError("No prices found in file")

    return prices


