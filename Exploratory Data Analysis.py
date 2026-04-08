import pandas as pd
import matplotlib.pyplot as plt
data = pd.DataFrame({
    'Date': ['2024-01-01','2024-01-01','2024-01-02','2024-01-02','2024-01-03'],
    'Product': ['Laptop','Mobile','Laptop','Tablet','Mobile'],
    'Sales': [50000,20000,55000,15000,22000],
    'Customer_Age': [25,30,28,35,22]
})
print("DATA:")
print(data)
print("\nMissing Values:")
print(data.isnull().sum())
print("\nStatistics:")
print(data.describe())
print("\nProduct Count:")
print(data['Product'].value_counts())
data['Date'] = pd.to_datetime(data['Date'])
data.groupby('Date')['Sales'].sum().plot()
plt.title("Sales Over Time")
plt.show()
data['Product'].value_counts().plot(kind='bar')
plt.title("Product Sales")
plt.show()