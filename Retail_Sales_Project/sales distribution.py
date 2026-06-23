import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
data = pd.read_csv("retail_sales.csv")

plt.figure(figsize=(8,6))

plt.pie(
    data["Units_Sold"],
    labels=data["Month"],
    autopct="%1.1f%%"
)

plt.title("Sales Distribution by Month")

plt.savefig("sales_distribution.png")

plt.show()
