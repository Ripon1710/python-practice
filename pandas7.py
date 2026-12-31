import pandas as pd

df = pd.read_csv("jobs_clean.csv")
print(df["start_wage"].max())
print(df["start_wage"].min())
print(df["start_wage"].mean())

top = df.sort_values("start_wage", ascending=False)
print(top[["title", "start_wage"]].head())