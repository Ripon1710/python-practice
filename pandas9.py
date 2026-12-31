import pandas as pd

df = pd.read_csv("jobs_clean.csv")
print(df["start_wage"].mean())
print(df["start_wage"].max())