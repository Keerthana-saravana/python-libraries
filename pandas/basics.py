# import pandas as pd
# mydataset = {
#   'cars': ["BMW", "Volvo", "Ford"],
#   'passings': [3, 7, 2]
# }
# data=pd.DataFrame(mydataset)
# print(data)

#pandas series

# import pandas as pd
# a=[1,2,3]
# data=pd.Series(a,index=["x","y","z"])
# print(data)
# print(data['z'])

import pandas as pd

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories, index = ["day1", "day2"])

print(myvar)