from market_data import load_market_data, get_closing_prices
from indicators import (
    average_price,
    highest_price,
    lowest_price,
    count_increases,
    daily_returns,
    moving_averages
)

from strategies import sma_crossover, ema_crossover

def main():
    records = load_market_data("data/aapl.csv")
    prices = get_closing_prices(records)
    returns = daily_returns(prices)
    averages = moving_averages(prices, 3)
    short_period = 20
    long_period = 50

    signals = sma_crossover(prices, short_period, long_period)
    emasignals = ema_crossover(prices, short_period, long_period)

    print("=== Market Price Analysis === ")
    print(f"Average price: {average_price(prices):.2f}")
    print(f"Highest price: {highest_price(prices):.2f}")
    print(f"Lowest price: {lowest_price(prices):.2f}")
    print(f"Price increases: {count_increases(prices)}")
    print(f"Latest 5 daily returns (%): {returns[-5:]}")
    print(f"Latest 5 moving averages: {averages[-5:]}")

    print("\n=== SMA Crossover Strategy ===")
    print(f"Total signals: {len(signals)}")
    print(f"Latest 5 signals: {signals[-5:]}")
    buysignals = signals.count("BUY")
    sellsignals = signals.count("SELL")
    holdsignals = signals.count("HOLD")
    print(f"There are {buysignals} buy signals in total")
    print(f"There are {sellsignals} sell signals in total")
    print(f"There are {holdsignals} hold signals in total")

    signal_records = records[long_period:]
    for record, signal in zip(signal_records, signals):
        if signal != "HOLD":
            print(f"{record['date']} | {signal} | ${record['close']:.2f}")

    print("\n=== EMA Crossover Strategy ===")
    print(f"Total signals: {len(emasignals)}")
    print(f"Latest 5 signals: {emasignals[-5:]}")
    emabuysignals = emasignals.count("BUY")
    emasellsignals = emasignals.count("SELL")
    emaholdsignals = emasignals.count("HOLD")
    print(f"There are {emabuysignals} buy signals in total")
    print(f"There are {emasellsignals} sell signals in total")
    print(f"There are {emaholdsignals} hold signals in total")
    
    for record, signal in zip(signal_records, emasignals):
        if signal != "HOLD":
            print(f"{record['date']} | {signal} | ${record['close']:.2f}")




if __name__ == "__main__":
    main()