import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("library_transactions.csv").dropna()
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()
df["Day"] = df["Date"].dt.day_name()

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

top_books = df["Book Title"].value_counts().head(5)
axes[0, 0].bar(top_books.index, top_books.values, color="skyblue")
axes[0, 0].set_title("Top 5 Most Borrowed Books")

plt.tight_layout()
plt.show()