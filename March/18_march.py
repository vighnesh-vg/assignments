"""
Assignment copied from: 18_march.pdf

18/03/2026
Assignment Name : Customer Segmentation
Description : Perform K-Means clustering on a mall dataset and describe customer groups.

Dataset
Mall customer data with:
• Age
• Annual Income (k$)
• Spending Score (1–100)

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
data = pd.read_csv("Mall_Customers.csv")
X = data[['Annual Income (k$)', 'Spending Score (1-100)']]
wcss = []
for i in range(1, 11):
    model = KMeans(n_clusters=i, random_state=0)
    model.fit(X)
    wcss.append(model.inertia_)
plt.plot(range(1, 11), wcss)
plt.xlabel("Clusters")
plt.ylabel("WCSS")
plt.show()
model = KMeans(n_clusters=5, random_state=0)
labels = model.fit_predict(X)
plt.scatter(X.iloc[:, 0], X.iloc[:, 1], c=labels)
plt.scatter(model.cluster_centers_[:, 0], model.cluster_centers_[:, 1], s=100)
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.show()
Customers are divided into different groups based on income and spending.

• Some customers spend more even with lower income
• Some have high income but low spending
• This helps businesses target customers better
"""


# Extracted Python code from the assignment PDF.
import pandas as pd

from sklearn.cluster import KMeans
data = pd.read_csv("Mall_Customers.csv")
X = data[['Annual Income (k$)', 'Spending Score (1-100)']]
wcss = []
for i in range(1, 11):
    model = KMeans(n_clusters=i, random_state=0)
    model.fit(X)
    wcss.append(model.inertia_)
plt.plot(range(1, 11), wcss)
plt.xlabel("Clusters")
plt.ylabel("WCSS")
plt.show()
model = KMeans(n_clusters=5, random_state=0)
labels = model.fit_predict(X)
plt.scatter(X.iloc[:, 0], X.iloc[:, 1], c=labels)
plt.scatter(model.cluster_centers_[:, 0], model.cluster_centers_[:, 1], s=100)
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.show()
