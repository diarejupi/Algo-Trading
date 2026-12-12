import yfinance as yf

def download_market_data(ticker, period="1y"):

    data = yf.download(
        ticker, 
        period=period,
        interval="1d",
        auto_adjust = False,
        multi_level_index=False,
        actions=True
    )

    if data.empty:
        raise ValueError("No market data downloaded")

    missing_values = data.isna().sum().sum()
    if missing_values > 0:
        raise ValueError("Market data contains missing values")
    return data

def analyse_corporate_actions(data):
    dividends = data[data["Dividends"] > 0]
    stock_splits = data[data["Stock Splits"] > 0]

    total_dividends = data["Dividends"].sum()
    number_of_dividends = len(dividends)
    number_of_splits = len(stock_splits)

    return {
        "total_dividends": total_dividends,
        "number_of_dividends": number_of_dividends,
        "number_of_splits": number_of_splits
    }

def format_market_data(data):
    data = data.reset_index()

    data.columns = data.columns.str.lower()
    data.columns = data.columns.str.replace(" ", "_")

    data = data[
        [
            "date",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "adj_close",
            "dividends",
            "stock_splits"
        ]
    ]
    return data 

def save_market_data(data, filename):
    data.to_csv(filename, index=False)

def main():
    data = download_market_data("AAPL")
    corporate_actions = analyse_corporate_actions(data)

    print(f"Total dividends per share: ${corporate_actions['total_dividends']:.2f}")
    print(f"Number of dividends: {corporate_actions['number_of_dividends']}")
    print(f"Number of stock splits: {corporate_actions['number_of_splits']}")

    data = format_market_data(data)

    save_market_data(data, "data/aapl.csv")

    print(f"Successfully exported {len(data)} trading records")

if __name__ == "__main__":
    main()