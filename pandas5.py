import pandas as pd

df = pd.read_csv("jobs.csv")
heart = df[df["title"].str.contains("ハートイン")]
print(len(heart))
print(heart["title"].nunique())