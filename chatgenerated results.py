import yfinance as yf
from prophet import Prophet
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd

# Step 1: Fetch historical data
ticker = yf.Ticker("AAPL")
data = ticker.history(period="1y")
data.reset_index(inplace=True)

# Step 2: Remove timezone from 'Date'
data['Date'] = pd.to_datetime(data['Date']).dt.tz_localize(None)

# Step 3: Prepare data for Prophet
df = data[['Date', 'Close']].rename(columns={'Date': 'ds', 'Close': 'y'})

# Step 4: Fit Prophet model
model = Prophet(daily_seasonality=True)
model.fit(df)

# Step 5: Make future dataframe and forecast
future = model.make_future_dataframe(periods=30)
forecast = model.predict(future)

# Step 6: Plot forecast with weekly ticks and vertical labels
fig = model.plot(forecast)
ax = fig.gca()

# Format x-axis to show weekly ticks (every Monday)
ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO, interval=1))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))

# Rotate dates vertically
for label in ax.get_xticklabels():
    label.set_rotation(90)

plt.title('AAPL Stock Price Forecast - Weekly View')
plt.xlabel('Date')
plt.ylabel('Price')
plt.grid(True)
plt.tight_layout()
plt.show()
