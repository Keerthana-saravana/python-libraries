import pandas as pd

data = {
  "name": ["Emil", "Lene", "Emil",
           "Lene", "Emil", "Lene"],
  "sport": ["Run", "Swim", "Run",
            "Bike", "Swim", "Run"],
  "duration": [30, 45, 40, 60, 55, 35],
  "calories": [300, 350, 360, 420, 410, 330]
}

df = pd.DataFrame(data)


# groups=df.groupby('sport')
# print(groups['calories'].mean())
# print(df.groupby('sport').size())

# cols = ["duration", "calories"]

# print(df.groupby("sport")[cols].mean())

# groups=df.groupby('sport')
# print(groups['calories'].agg(['min','max']))

total = df.groupby("sport")["calories"].sum()

print(total.sort_values(ascending=False))