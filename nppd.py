import pandas as pd
import numpy as np  
df = pd.read_csv("data.csv")
print(df.to_string())
#print(df.info())
#mean and group by
x = df.groupby("Maxpulse")["Duration"].mean()
print("mean of max pulse is: ",x)
# filter
arr = np.array(df["Pulse"])
filter_arr = []
for i  in arr:
    if i  % 2 == 0:
        filter_arr.append(True)
    else:
        filter_arr.append(False)
newarr = arr[filter_arr]
print("filtered values in pulse are : ",newarr)        
    
