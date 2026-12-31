import pandas as pd

df = pd.read_csv("jobs_clean.csv")
good = df[df["start_wage"] >= 1230]
print(len(good))
print(good[["title", "start_wage"]])