import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.linear_model import LinearRegression
import numpy as np

# Load Dataset
data = pd.read_csv("retail_sales.csv")

print("\nDATASET")
print(data)

# Revenue Calculation
data["Revenue"] = data["Units_Sold"] * data["Price"]

print("\nTOTAL REVENUE")
print(data["Revenue"].sum())

print("\nSTATISTICAL SUMMARY")
print(data.describe())

# -----------------------
# SALES TREND GRAPH
# -----------------------

plt.figure(figsize=(8,5))

plt.plot(
    data["Month"],
    data["Units_Sold"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Units Sold")

plt.savefig("sales_trend.png")

plt.show()

# -----------------------
# REVENUE GRAPH
# -----------------------

plt.figure(figsize=(8,5))

plt.bar(
    data["Month"],
    data["Revenue"]
)

plt.title("Monthly Revenue")

plt.xlabel("Month")
plt.ylabel("Revenue")

plt.savefig("revenue_chart.png")

plt.show()

# -----------------------
# SALES PREDICTION
# -----------------------

months = np.arange(1,13).reshape(-1,1)

sales = data["Units_Sold"]

model = LinearRegression()

model.fit(months,sales)

future_month = np.array([[13]])

prediction = model.predict(future_month)

print(
    "\nPredicted Sales Next Month:",
    round(prediction[0])
)
