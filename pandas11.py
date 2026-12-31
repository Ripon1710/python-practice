import pandas as pd

def get_brand(title):
    if "ハートイン" in title:
        return "Heart-In"
    if "キヨスク" in title:
        return "Kiosk"
    if "セブン" in title:
        return "Seven-Eleven"
    return "Other"

df = pd.read_csv("jobs_clean.csv")
df["brand"] = df["title"].apply(get_brand)
print(df.groupby("brand")["start_wage"].mean())
print(df.groupby("brand")["start_wage"].count())