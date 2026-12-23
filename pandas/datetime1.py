import pandas as pd

data = {
  "date": [
    "2025-01-15", "2025-02-03",
    "2025-02-20", "2025-03-14"
  ],
  "calories": [409, 282, 195, 374]
}

df = pd.DataFrame(data)
df["date"] = pd.to_datetime(df["date"])

print(df.dtypes)
df["weekday"] = df["date"].dt.day_name()

print(df)

first = df["date"].min()
df["days"] = (df["date"] - first).dt.days

print(df)