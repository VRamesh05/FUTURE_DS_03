import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset.csv")

print("Dataset Loaded Successfully")

# Total Visitors
print("Total Visitors:", len(df))

# Average Revenue
print("Average Revenue:", df["PredictedLogRevenue"].mean())

# Top 10 Visitors
top_visitors = df.sort_values(
    "PredictedLogRevenue",
    ascending=False
).head(10)

print("\nTop 10 Visitors:")
print(top_visitors)

# Bar Chart
plt.figure(figsize=(10,5))

plt.bar(
    top_visitors["fullVisitorId"].astype(str),
    top_visitors["PredictedLogRevenue"]
)

plt.title("Top 10 Visitors by Predicted Revenue")
plt.xlabel("Visitor ID")
plt.ylabel("Predicted Revenue")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("revenue_chart.png")

plt.show()