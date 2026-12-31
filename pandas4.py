import pandas as pd

df = pd.read_csv("jobs.csv")
heart = df[df["title"].str.contains("ハートイン")]
print(heart[["title", "wage"]])
print(len(heart))