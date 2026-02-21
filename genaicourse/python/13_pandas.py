# Topic: Pandas
import pandas as pd

# Series & DataFrame
s = pd.Series([10, 20, 30], name="score")
df = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "city": [" NYC ", "LA", "NYC"]
})

# Data Cleaning
df["city"] = df["city"].str.strip()
df.rename(columns={"age": "Age"}, inplace=True)
df["Age"] = df["Age"].astype(int)

# Handling Missing Values
df2 = pd.DataFrame({"A": [1, None, 3], "B": [4, 5, None]})
filled = df2.fillna({"A": 0, "B": df2["B"].mean()})
dropped = df2.dropna(subset=["A"])

# GroupBy
avg_age_by_city = df.groupby("city")["Age"].mean()
counts_by_city = df.groupby("city")["name"].count()

# Merge & Join
left = pd.DataFrame({"name": ["Alice", "Bob"], "dept": ["IT", "HR"]})
right = pd.DataFrame({"name": ["Alice", "Charlie"], "salary": [100, 120]})
merged_inner = pd.merge(left, right, on="name", how="inner")
merged_left = pd.merge(left, right, on="name", how="left")
