import numpy as np
import pandas as pd 

df  = pd.read_csv("library_transactions.csv").drop_duplicates().dropna()

days=np.array(df["Borrowing Duration (Days)"])
print("Average:", round(np.mean(days),2))
print("max:", np.max(days))
print("Min:", np.min(days))

print(df.groupby("Genre")["Borrowing Duration (Days)"].agg(["count","mean"]))

print(df["Book Title"].value_counts())