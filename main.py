import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import statsmodels.api as sm
from textblob import TextBlob
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

# Generate synthetic website traffic data
np.random.seed(42)
dates = [datetime(2023, 1, 1) + timedelta(days=i) for i in range(100)]
traffic = np.random.randint(1000, 5000, size=100)
website_data = pd.DataFrame({'date': dates, 'traffic': traffic})

# Generate synthetic social media data (sentiment scores)
social_media_dates = [datetime(2023, 1, 1) + timedelta(days=i) for i in range(100)]
sentiment_scores = np.random.uniform(-1, 1, size=100)  # Sentiment scores between -1 and 1
social_media_data = pd.DataFrame({'date': social_media_dates, 'sentiment': sentiment_scores})

# Merge the two datasets based on date
merged_data = pd.merge(website_data, social_media_data, on='date', how='left')
merged_data['sentiment'] = merged_data['sentiment'].fillna(0) # Fill missing sentiment with 0

# Feature Engineering (example: day of the week)
merged_data['day_of_week'] = merged_data['date'].dt.dayofweek

# Prepare data for the model
X = merged_data[['sentiment', 'day_of_week']]
y = merged_data['traffic']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model (example: R-squared)
r_squared = model.score(X_test, y_test)
print(f"R-squared: {r_squared}")

# Future date range for prediction
future_dates = [datetime(2023, 4, 10) + timedelta(days=i) for i in range(10)]
future_sentiment = np.random.uniform(-0.5, 0.5, size=10) # Example future sentiment scores
future_day_of_week = [date.weekday() for date in future_dates]

future_data = pd.DataFrame({'sentiment': future_sentiment, 'day_of_week': future_day_of_week})

# Predict future traffic
future_predictions = model.predict(future_data)

# Print future predictions
print("Future Traffic Predictions:")
for i, prediction in enumerate(future_predictions):
    print(f"{future_dates[i].strftime('%Y-%m-%d')}: {prediction:.2f}")

# Plotting (optional)
plt.figure(figsize=(10, 6))
plt.plot(merged_data['date'], merged_data['traffic'], label='Historical Traffic')

future_dates_plot = [datetime(2023, 4, 10) + timedelta(days=i) for i in range(10)]
plt.plot(future_dates_plot, future_predictions, marker='o', linestyle='-', label='Predicted Traffic')

plt.xlabel('Date')
plt.ylabel('Traffic Volume')
plt.title('Website Traffic Forecasting')
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()