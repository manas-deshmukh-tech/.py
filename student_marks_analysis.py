import numpy as np
import pandas as pd
# Create NumPy array
marks = np.array([80, 90, 70, 85, 95])
# Create Pandas DataFrame using NumPy array
df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D', 'E'],
    'Marks': marks})
print(df)
# NumPy operations
print("Mean:", np.mean(marks))
print("Maximum:", np.max(marks))
# Pandas operations
print("Average:", df['Marks'].mean())
print(df.sort_values(by='Marks', ascending=False))
