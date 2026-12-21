import pandas as pd

data = {
  "age": [32, 28, 45, 39],
  "duration": [60, 45, 30, 60],
  "calories": [409, 282, 195, 374]
}

names = ["Emil", "Tobias", "Linus", "Lene"]

df = pd.DataFrame(data, index=names)

print(df)