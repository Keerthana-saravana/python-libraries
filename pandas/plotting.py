import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('pandas-dataset.csv')
# df.plot(kind='scatter',x="Duration",y='Calories')
df['Duration'].plot(kind='hist')
plt.show()