import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("employees.csv")
print(df.head())
# Average salary
print(df['Salary'].mean())
# Highest salary
print(df['Salary'].max())
# Lowest salary
print(df['Salary'].min())
# Missing values
print(df.isnull().sum())
# Fill missing salary using median
df['Salary'] = df['Salary'].fillna(df['Salary'].median())
# Employees earning above 50000
print(df[df['Salary'] > 50000])
# Sort salary
print(df.sort_values(by='Salary', ascending=False))
# Rank employees
df['Rank'] = df['Salary'].rank(ascending=False)
# Department-wise salary bar chart
df.groupby('Department')['Salary'].mean().plot(kind='bar')
plt.title("Department Wise Salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()
# Salary histogram
plt.hist(df['Salary'], bins=5)
plt.title("Salary Distribution")
plt.show()
