import pandas as pd

df = pd.read_csv("jobs.csv")
print(df["wage"].head())

first = df["wage"].str.split("円").str[0]
print(first.head())

numbers = first.str.replace(",", "")
print(numbers.head())

df["start_wage"] = numbers.astype(int)
print(df["start_wage"].head())
print(df["start_wage"].dtype)

df.to_csv("jobs_clean.csv", index=False)