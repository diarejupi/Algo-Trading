from indicators import moving_averages, exponential_moving_averages

def sma_crossover(prices, short_period=20, long_period=50):
    if short_period <= 0 or long_period <= 0:
        raise ValueError("Periods must be positive")
    if short_period >= long_period:
        raise ValueError("Short period must be smaller than long period")
    if len(prices) <= long_period:
        raise ValueError("Insufficient price data")
    
    short_ma = moving_averages(prices, short_period)
    long_ma = moving_averages(prices, long_period)
    offset = long_period - short_period
    short_ma = short_ma[offset:]

    signals = []
    for i in range(1, len(short_ma)):
        previous_short = short_ma[i - 1]
        previous_long = long_ma[i - 1]

        current_short = short_ma[i]
        current_long = long_ma[i]

        if previous_short <= previous_long and current_short > current_long:
            signals.append("BUY")
        elif previous_short >= previous_long and current_short < current_long:
            signals.append("SELL")
        else:
            signals.append("HOLD")

    return signals

def ema_crossover(prices, short_period=20, long_period=50):
    if short_period <= 0 or long_period <= 0:
        raise ValueError("Periods must be positive")
    if short_period >= long_period:
        raise ValueError("Short period must be smaller than long period")
    if len(prices) <= long_period:
        raise ValueError("Insufficient price data")

    shortema = exponential_moving_averages(prices, short_period)
    longema = exponential_moving_averages(prices, long_period)

    offset = long_period - short_period
    shortema = shortema[offset:]

    signals = []
    for i in range(1, len(shortema)):
        previous_shortema = shortema[i - 1]
        previous_longema = longema[i - 1]

        current_shortema = shortema[i]
        current_longema = longema[i]

        if previous_shortema <= previous_longema and current_shortema > current_longema:
            signals.append("BUY")
        elif previous_shortema >= previous_longema and current_shortema < current_longema:
            signals.append("SELL")
        else:
            signals.append("HOLD")

    return signals

