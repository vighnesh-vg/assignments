"""
Assignment copied from: 24_Feb.pdf

24/02/2026
Assignment Name: Dataset Detective
Description: Load a dataset, display top rows, find highest value column, count
missing values, and share 5 insights.

import pandas as pd

data = {
"Name": ["Asha", "Rahul", "Meena", "Kiran", "Arjun"],
"Math": [85, 72, 91, 67, 78],
"Science": [88, 70, 95, None, 80],
"English": [82, 75, 89, 60, None]
}

df = pd.DataFrame(data)

print("Top Rows:")
print(df.head())

print("\nHighest Values in Each Column:")
print(df.max(numeric_only=True))

print("\nMissing Values Count:")
print(df.isnull().sum())

5 Insights
1. The dataset contains 5 students and their marks in three subjects.
2. Science has the highest score (95) among all subjects.
3. Some values are missing in Science and English columns.
4. Meena has the highest marks overall compared to other students.
5. The dataset can be further analyzed to calculate average marks and student
performance trends.
"""


# Extracted Python code from the assignment PDF.
import pandas as pd

data = {
"Name": ["Asha", "Rahul", "Meena", "Kiran", "Arjun"],
"Math": [85, 72, 91, 67, 78],
"Science": [88, 70, 95, None, 80],
"English": [82, 75, 89, 60, None]
}

df = pd.DataFrame(data)

print("Top Rows:")
print(df.head())

print("\nHighest Values in Each Column:")
print(df.max(numeric_only=True))

print("\nMissing Values Count:")
print(df.isnull().sum())
