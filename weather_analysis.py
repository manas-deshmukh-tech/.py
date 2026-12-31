import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("weather.csv")
print(df.head())
# Average temperature
print(df['Temperature'].mean())
# Maximum temperature
print(df['Temperature'].max())
# Minimum temperature
print(df['Temperature'].min())
# Missing values
print(df.isnull().sum())
# Fill missing temperature using mean
df['Temperature'] = df['Temperature'].fillna(
    df['Temperature'].mean())
# Find temperature above 35
print(df[df['Temperature'] > 35])
# Sort temperature
print(df.sort_values(by='Temperature'))
# Line plot
plt.plot(df['Date'], df['Temperature'], marker='o')
plt.title("Daily Temperature")
plt.xlabel("Date")
plt.ylabel("Temperature")
plt.show()
# Scatter plot
plt.scatter(df['Temperature'], df['Humidity'])
plt.title("Temperature vs Humidity")
plt.xlabel("Temperature")
plt.ylabel("Humidity")
plt.show()
# Histogram
plt.hist(df['Temperature'], bins=5)
plt.title("Temperature Distribution")
plt.show()
