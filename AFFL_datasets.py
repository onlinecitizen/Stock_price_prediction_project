import yfinance as yf
import pandas as pd

# Define the ticker for Airtel Africa Plc on LSE
ticker = "AAF.L"

# Download historical data (daily prices)
data = yf.download(ticker, start="2020-01-01", end="2026-06-04")

# Preview the first few rows
print(data.head())

# Save to CSV for later use
data.to_csv("airtel_africa.csv")
print(data.shape)