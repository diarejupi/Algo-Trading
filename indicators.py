def average_price(prices):
    total = 0
    for price in prices:
        total += price

    average = total / len(prices)
    return average

def highest_price(prices):
    highest = prices[0]
    for price in prices:
        if price > highest:
            highest = price

    return highest

def lowest_price(prices):
    lowest = prices[0]
    for price in prices:
        if price < lowest:
            lowest = price

    return lowest

def count_increases(prices):
    count = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            count += 1

    return count

def daily_returns(prices):
    returns = []
    for i in range(1, len(prices)):
        current = prices[i]
        previous = prices[i - 1]
        percentage = (current - previous) / previous * 100
        returns.append(percentage)

    return returns

def moving_averages(prices, period):
    if period <= 0:
        raise ValueError("Period must be positive")
    elif period > len(prices):
        raise ValueError("Period cannot be greater than the number of prices")


    averages = []
    for i in range (len(prices) - period + 1):
        window = prices[i:i + period]
        average = average_price(window)
        averages.append(average)

    return averages 

def exponential_moving_averages(prices, period):
    if period <= 0 or period > len(prices):
        raise ValueError("Invalid period")

    alpha = 2 / (period + 1) 

    firstema = average_price(prices[:period])
    emas = [firstema]

    for i in range(period, len(prices)):
        currentprice = prices[i]
        previousema = emas[-1]
        newema = currentprice * alpha + previousema * (1 - alpha)
        emas.append(newema)

    return emas
