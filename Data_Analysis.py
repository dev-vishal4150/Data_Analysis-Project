import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Sample Data
data = {
    'Age': [25, 30, 47, 35, 43, 28, 22, 39, np.nan, 45],
    'Salary': [50000, 60000, 80000, 65000, np.nan, 52000, 48000, 72000, 58000, 85000],
    'Experience': [2, 5, 15, 7, 12, 3, 1, 9, 6, 14]
}
df = pd.DataFrame(data)

print("--- Dataset Head ---")
print(df.head())

# Missing values fill karna
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

print("\n--- Statistical Summary ---")
print(df.describe()) 
