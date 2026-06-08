"""
Assignment copied from: 26_Feb.pdf

26/02/2026
Assignment Name: Data Doctor
Description: Clean a dataset by handling missing values, removing duplicates,
standardizing text, and explaining why cleaning matters.

import pandas as pd

data = {
"Name": ["asha", "Rahul", "MEENA", "Kiran", "Rahul"],
"Math": [85, 72, None, 67, 72],
"Science": [88, None, 95, 67, None]
}

df = pd.DataFrame(data)

df["Math"].fillna(df["Math"].mean(), inplace=True)
df["Science"].fillna(df["Science"].mean(), inplace=True)

df = df.drop_duplicates()

df["Name"] = df["Name"].str.capitalize()

print("Cleaned Dataset:")
print(df)

Why Data Cleaning Matters
1. Improves data quality by fixing missing or incorrect values.
2. Removes duplicate records, making analysis more accurate.
3. Standardizes text formatting so data is consistent.
4. Helps machine learning models perform better with clean data.
5. Ensures reliable insights and decisions from the dataset.
"""


# Extracted Python code from the assignment PDF.
import pandas as pd

data = {
"Name": ["asha", "Rahul", "MEENA", "Kiran", "Rahul"],
"Math": [85, 72, None, 67, 72],
"Science": [88, None, 95, 67, None]
}

df = pd.DataFrame(data)

df["Math"].fillna(df["Math"].mean(), inplace=True)
df["Science"].fillna(df["Science"].mean(), inplace=True)

df = df.drop_duplicates()

df["Name"] = df["Name"].str.capitalize()

print("Cleaned Dataset:")
print(df)
