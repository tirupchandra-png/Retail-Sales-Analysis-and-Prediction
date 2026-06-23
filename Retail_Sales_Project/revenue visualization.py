import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
data = pd.read_csv("retail_sales.csv")

# Calculate Revenue
data["Revenue"] = (
    data["Units_Sold"] *
    data["Price"]
)

# Revenue Chart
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
