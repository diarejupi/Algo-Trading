from market_data import load_market_data, get_closing_prices
from indicators import (
    average_price,
    highest_price,
    lowest_price,
    count_increases,
    daily_returns,
    moving_averages
)

def main():
    records = load_market_data("data/aapl.csv")
    prices = get_closing_prices(records)
    returns = daily_returns(prices)
    averages = moving_averages(prices, 3)

    print("=== Market Price Analysis === ")
    print(f"Average price: {average_price(prices):.2f}")
    print(f"Highest price: {highest_price(prices):.2f}")
    print(f"Lowest price: {lowest_price(prices):.2f}")
    print(f"Price increases: {count_increases(prices)}")
    print(f"Latest 5 daily returns (%): {returns[-5:]}")
    print(f"Latest 5 moving averages: {averages[-5:]}")

if __name__ == "__main__":
    main()