#wa pandas program to merge 2 dataframes on a single column id.

import pandas as pd
df1=pd.DataFrame({
    'ID':[1,2,3],
    'Name':['kalpana','srusti','manshi']
})

df2=pd.DataFrame({
    'ID':[4,5,6],
    'age':[22,23,24]
})

merged_df=pd.merge(df1,df2,on='ID', how='right')
print(merged_df)