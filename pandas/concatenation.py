import pandas as pd

df1 = pd.DataFrame({
  "name": ["Emil", "Tobias"],
  "age": [32, 28]
})

df2 = pd.DataFrame({
  "name": ["Linus", "Lene"],
  "age": [45, 39]
})

df=pd.concat([df1,df2],ignore_index=True)

df3 = pd.DataFrame({
  "name": ["Nora"],
  "calories": [310]
})

df=pd.concat([df1,df3],ignore_index=True)


df4 = pd.DataFrame({
  "calories": [409, 282]
})

df = pd.concat([df1, df4], axis=1)
print(df)