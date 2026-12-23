#pivot table-3 arguments-index,columns,values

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
table=df.pivot_table(
    index="name",
    columns="sport",
    values="calories",
    aggfunc="sum",
    fill_value=0,
    margins=True
)
print(table)