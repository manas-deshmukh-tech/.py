import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("sales.csv")
# Display dataset
print(df.head())
# Calculate sales if not already provided
df['Sales'] = df['Quantity'] * df['Price']
# Total sales
print("Total Sales:", df['Sales'].sum())
# Average sales
print("Average Sales:", df['Sales'].mean())
# Best selling product by sales value
print(df.loc[df['Sales'].idxmax()])
# Missing values
print(df.isnull().sum())
# Fill missing values
df['Price'] = df['Price'].fillna(df['Price'].median())
# Sort sales
print(df.sort_values(by='Sales', ascending=False))
# Top 5 products
print(df.nlargest(5, 'Sales'))
# Product-wise sales
plt.bar(df['Product'], df['Sales'])
plt.title("Product Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()
# Category-wise pie chart
df.groupby('Category')['Sales'].sum().plot(
    kind='pie',
    autopct='%1.1f%%')
plt.title("Category Sales")
plt.ylabel("")
plt.show()
