# self assessment
# 1. a boolean filter only keeps rows that meet a certain condition.
# 2. df["revenue"] returns a series while df[["revenue"]] returns a dataframe.
# 3. pandas saves time by automating tasks instead of doing them manually in excel.

import pandas as pd

# exercise 1 - load the csv
df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# exercise 2 - filter by region
south = df[df["region"] == "South"]

print(len(south))
print(south.head())

# exercise 3 - top 5 by revenue
top_five = df.sort_values("revenue", ascending=False).head(5)

print(top_five)

# exercise 4 - two condition filter
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print(len(big_south))
print(big_south.head())

# exercise 5 - create a new column
df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())
print(df["per_unit"].mean())

# exercise 6 - unique values
print(df["region"].unique())
print(df["region"].value_counts())

# exercise 7 - select columns
selected = df[["region", "product", "revenue"]]

print(selected.shape)

# exercise 8 - save the csv
df.to_csv("data/explored.csv", index=False)

