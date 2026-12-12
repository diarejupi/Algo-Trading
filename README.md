# Algo-Trading
A python based algorithmic trading bot featuring quantitative analysis, backtesting, risk management and automated paper trading.


### Implemented Features

- Historical market data retrieval using Yahoo Finance.
- Support for OHLCV financial data.
- Adjusted closing prices, dividends and stock splits.
- CSV and text file loading.
- Missing-value detection.
- Financial data validation.
- Duplicate date detection.
- Chronological order validation.
- Reusable market data processing functions.
- CSV export.
- 51 automated tests across financial indicators and market data.

### Dependencies

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

### Download Historical Market Data

```bash
python download_data.py
```

### Run Financial Analysis

```bash
python main.py
```

### Run All Tests

```bash
python -m unittest discover -v
```