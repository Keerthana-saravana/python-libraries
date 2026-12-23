import pandas as pd
data=pd.read_csv("pandas-dataset.csv")
df=pd.DataFrame(data)
print(df.corr())