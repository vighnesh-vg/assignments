"""
Assignment copied from: 11_March.pdf

11/03/2026
Assignment Name: Customer Segmentation
Description: Perform K-Means clustering on a mall dataset and describe
customer groups.

import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
data = {
    "Age":[19,22,35,26,40,28,33,45,23,31],
    "Income":[15,16,60,20,80,25,55,90,18,50],
    "Spending":[39,81,6,77,40,76,6,5,94,3]
}
df = pd.DataFrame(data)
kmeans = KMeans(n_clusters=3)
df["Cluster"] = kmeans.fit_predict(df)
print(df)
plt.scatter(df["Income"], df["Spending"], c=df["Cluster"])
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()

Customer Groups
After applying K-Means clustering, customers can be divided into groups such as:
1. High Income – High Spending
Customers who earn a lot and spend frequently. These are valuable customers.
2. High Income – Low Spending
Customers with high income but low spending habits.
3. Low Income – High Spending
Customers with limited income but who spend more on shopping.
"""


# Extracted Python code from the assignment PDF.
import pandas as pd

import matplotlib.pyplot as plt
data = {
    "Age":[19,22,35,26,40,28,33,45,23,31],
    "Income":[15,16,60,20,80,25,55,90,18,50],
    "Spending":[39,81,6,77,40,76,6,5,94,3]
}
df = pd.DataFrame(data)
kmeans = KMeans(n_clusters=3)
df["Cluster"] = kmeans.fit_predict(df)
print(df)
plt.scatter(df["Income"], df["Spending"], c=df["Cluster"])
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()
