import yfinance as yf

ticker = yf.Ticker("AAPL")
tData = ticker.history(period="1mo")
print(tData['open'])