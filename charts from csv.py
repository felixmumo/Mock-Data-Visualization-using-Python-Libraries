import pandas as pd
import matplotlib.pyplot as plt
import os

# 1️⃣ Generate mock data & save to CSV (only if it doesn't already exist)
csv_file = "mock_sales_data.csv"
if not os.path.exists(csv_file):
    mock_data = {
        "Category": ["Electronics", "Clothing", "Food", "Books", "Toys"],
        "Sales": [1500, 900, 1200, 600, 400],
        "Profit": [300, 180, 240, 120, 80]
    }
    pd.DataFrame(mock_data).to_csv(csv_file, index=False)
    print(f"✅ Created mock CSV: {csv_file}")

# 2️⃣ Fetch data from the CSV file
df = pd.read_csv(csv_file)

# 3️⃣ Create Pie Chart & Bar Graph using subplots
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# 🥧 Pie Chart: Sales Distribution
axes[0].pie(
    df["Sales"], 
    labels=df["Category"], 
    autopct="%1.1f%%", 
    startangle=140, 
    colors=plt.cm.Paired.colors,
    textprops={"fontsize": 11}
)
axes[0].set_title("Sales Distribution by Category", fontsize=14, pad=15)
axes[0].axis("equal")  # Ensures the pie is circular

# 📊 Bar Graph: Sales vs Profit
x = range(len(df["Category"]))
width = 0.35
axes[1].bar(x, df["Sales"], width, label="Sales", color="#4C72B0", edgecolor="black")
axes[1].bar([i + width for i in x], df["Profit"], width, label="Profit", color="#DD8452", edgecolor="black")
axes[1].set_xticks(x)
axes[1].set_xticklabels(df["Category"], fontsize=11)
axes[1].set_ylabel("Amount ($)", fontsize=12)
axes[1].set_title("Sales & Profit by Category", fontsize=14, pad=15)
axes[1].legend(fontsize=11)

# Layout & Display
plt.tight_layout()
plt.show()