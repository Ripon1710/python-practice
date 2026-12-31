import pandas as pd

data = {
    "name": ["coffee", "tea", "biryani", "ramen"],
    "price": [150, 120, 800, 900]
}

df = pd.DataFrame(data)
print(df)
print(df["name"])
print(df.shape)