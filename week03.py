import pandas as pd
import seaborn as sns

mpg = sns.load_dataset('mpg')
print(mpg.head(3))
print(mpg.iat[1, 8])
# print(mpg.iloc[:, [0, 1]])
# print(mpg.iloc[2:5, [0, 1]])
# print(mpg.loc[:, 'model_year':'origin'])


# items = [
#     [100, 95, 70],
#     [80, 75, 100],
#     [90, 85, 99]
# ]
# df_items = pd.DataFrame(items, index=[1, 2, 3], columns=['a', 'b', 'c'])
# print(df_items)
# df_items_melt = pd.melt(df_items).rename(columns={'variable':'var', 'value':'val'}).query('val >= 85')
# print(df_items_melt)





import numpy as np

#items = [40, 7, 99, -3]
#items_new = []
#for item in items:
    #items_new.append(item + 5)
#print(items_new)

#items = [40, 7, 99, -3]
#items = list(map(lambda  i: i*5, items))
#print(items)

#data1 = np.array([40, 7, 99, -3])
#print(data1 + 5)

#data1 = np.array([40, 7, 99, -3])
#print(data1 + 5)
#print(data1 * 5)
#print(data1 > 14)

#items = [40, 7, 99, -3]
#print(np.sum(items))
#print(np.mean(items))
#print(np.max(items))
#print(np.min(items))
#print(np.median(items))
#print(np.var(items))
#print(np.std(items))


import pandas as pd

#items = {'a': [100, 80, 90],
        #'b': [100, 80, 90],
       #'c': [100, 80, 90]
#}

#items = {
#        [100, 80, 90],
#        [100, 80, 90],
#        [100, 80, 90]
#}
#df_items = pd.DataFrame(items, index = [1, 2, 3], columns = [ "a", "b", "c"])
#print(df_items)

import seaborn as sns

mpg = sns.load_dataset("mpg")
print(mpg.head(3))
print(mpg.at[4, 'model_year'])
#print(mpg.tail(3))
#print(mpg.query('mpg>27.9'))
#mpg_asc = mpg.sort_values('mpg')
print(mpg.head(3))
#print(mpg.iloc[:, [0, 1]])
#print(mpg.iloc[2:5, [0, 1]])
#print(mpg.loc[:, 'model_year':'origin']) #loc는 label기반

