import pandas as pd

data = {
  "name": ["Emil", "Tobias", "Linus"],
  "age": [32, 28, 45]
}

df = pd.DataFrame(data)

# df.to_csv("people.csv")
# print(df.to_csv())

print(df.to_json(orient="records"))