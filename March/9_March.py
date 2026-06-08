"""
Assignment copied from: 9_March.pdf

09/03/2026
Assignment Name: House Price Predictor
Description: Train a Linear Regression model, predict prices, and test with new
input.

from sklearn.linear_model import LinearRegression
import numpy as np

size = np.array([500, 800, 1000, 1200, 1500]).reshape(-1,1)
price = np.array([100, 150, 200, 230, 300])

model = LinearRegression()
model.fit(size, price)

predicted_prices = model.predict(size)

print("Predicted Prices:")
for s, p in zip(size, predicted_prices):
    print("Size:", s[0], "Predicted Price:", round(p,2))

new_size = np.array([[1100]])
prediction = model.predict(new_size)

print("\nPredicted price for 1100 sq ft house:", round(prediction[0],2))

Explanation
• A Linear Regression model is trained using house size and price data.
• The model learns the relationship between house size (feature) and price (label).
• After training, the model predicts prices for existing data and also for a new house
size (1100 sq ft).

Expected Result
The model predicts house prices based on the pattern in the dataset.
For example, if a house size is 1100 sq ft, the predicted price will be approximately around
215–220 (thousand) depending on the learned relationship.
"""


# Extracted Python code from the assignment PDF.
from sklearn.linear_model import LinearRegression

size = np.array([500, 800, 1000, 1200, 1500]).reshape(-1,1)
price = np.array([100, 150, 200, 230, 300])

model = LinearRegression()
model.fit(size, price)

predicted_prices = model.predict(size)

print("Predicted Prices:")
for s, p in zip(size, predicted_prices):
    print("Size:", s[0], "Predicted Price:", round(p,2))

new_size = np.array([[1100]])
prediction = model.predict(new_size)

print("\nPredicted price for 1100 sq ft house:", round(prediction[0],2))
