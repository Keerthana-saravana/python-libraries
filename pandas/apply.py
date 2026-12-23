import pandas as pd

data = {
  "name": ["Emil", "Tobias", "Linus", "Lene"],
  "age": [32, 28, 45, 39],
  "duration": [60, 45, 30, 60],
  "calories": [409, 282, 195, 374]
}

df = pd.DataFrame(data)

def level(minutes):
  if minutes >= 60:
    return "long"
  return "short"

df["level"] = df["duration"].apply(level)

sizes = {30: "short", 45: "medium", 60: "long"}
df['sizes']=df['duration'].map(sizes)


def sentence(row):
  return row["name"] + " is " + str(row["age"])

df["text"] = df.apply(sentence, axis=1)

print(df["text"])
df["name"] = df["name"].str.strip().str.title()

print(df)