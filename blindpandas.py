import pandas as pd

def get_brand(place):
    if "中央区" in place:
        return "Tyouooku"
    return "Other"


df = pd.read_csv("jobs_clean.csv")
df["brand"] = df["place"].apply(get_brand)
print(df.groupby("brand")["start_wage"].mean())
print(df.groupby("brand")["start_wage"].max())
print(df.groupby("brand")["start_wage"].count())
print(len(df))

top = df.sort_values("start_wage", ascending=False)
print(top[["title", "start_wage"]].head(3))