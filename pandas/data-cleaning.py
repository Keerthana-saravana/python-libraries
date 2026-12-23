# import pandas as pd
# df=pd.read_csv("pandas-dataset.csv")
# #cleaning empty cell
# df=df.dropna(inplace=True)
# #fill missing value
# # df=df.fillna({"calories":120},inplace=True)
# # df=df['pulse'].fillna(df['pulse'].mean())
# # df=df['pulse'].fillna(df['pulse'].median())
# # df=df['pulse'].fillna(df['pulse'].mode())
# #correcting datatype formatt

# df['Date'] = pd.to_datetime(df['Date'], format='mixed')
# print(df)

import pandas as pd

df = pd.read_csv("pandas-dataset.csv")

df = df.dropna()

df['Date'] = pd.to_datetime(df['Date'], format='mixed')

df=df.drop_duplicates()
print(df.duplicated())