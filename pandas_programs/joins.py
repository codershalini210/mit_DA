import pandas as pd
# df =pd.read_excel("",sheet_name="")
df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Amit", "Neha", "Raj"]
})

df2 = pd.DataFrame({
    "ID": [1, 2, 4],
    "Marks": [80, 90, 85]
})
# mergeddf = pd.merge(df1,df2,how="inner",on="ID")
mergeddf = pd.merge(df1,df2,how="cross")
print(mergeddf)
