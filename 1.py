#Dataframe 
import pandas as pd
di={'Pankaj' : 100, 'Meghna' : 200, 'David' : "" , 'Lisa' : ""}
s1=pd.Series(di)
print(s1)
import numpy as np
L=[['Pankaj', 'Meghna', 'David', 'Lisa'],['CEO', np.nan, np.nan, np.nan],[100,200,np.nan,np.nan]]
df=pd.DataFrame(L)
print(df)
print(df.info())

df=df.fillna('***')
print(df)
df=df.dropna(axis=1)
print(df)
