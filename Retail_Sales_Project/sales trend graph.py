import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
data = pd.read_csv("retail_sales.csv")

# Sales Trend
plt.figure(figsize=(8,5))

plt.plot(
    data["Month"],
    data["Units_Sold"],
    marker='o'
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Units Sold")

plt.grid(True)

plt.savefig("sales_trend.png")

plt.show()
