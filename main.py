from indicators import (
    average_price,
    highest_price,
    lowest_price,
    count_increases,
    daily_returns,
    moving_averages
)

def main():
    prices = [100, 105, 110, 95, 115]

    print("=== Market Price Analysis === ")
    print(f"Average price: {average_price(prices):.2f}")
    print(f"Highest price: {highest_price(prices):.2f}")
    print(f"Lowest price: {lowest_price(prices):.2f}")
    print(f"Price increases: {count_increases(prices)}")
    print(f"Daily returns (%): {daily_returns(prices)}")
    print(f"3-day moving averages: {moving_averages(prices, 3)}")

if __name__ == "__main__":
    main()