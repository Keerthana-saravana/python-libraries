import pandas as pd

workouts = pd.DataFrame({
  "name": ["Emil", "Lene", "Emil", "Linus"],
  "calories": [409, 374, 300, 195]
})

people = pd.DataFrame({
  "name": ["Emil", "Tobias", "Lene"],
  "age": [32, 28, 39]
})

df=people.merge(workouts,on='name',how='outer')


#columns with diff names

people = people.rename(columns={"name": "person"})

df = workouts.merge(
  people,
  left_on="name",
  right_on="person"
)

print(df)