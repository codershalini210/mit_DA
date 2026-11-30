import pandas as pd

df = pd.DataFrame({
    "Date": ["2024-01-01", "2024-01-02", "2024-01-03","2025-02-01", "2024-03-02", "2025-02-03"],
    "Sales": [100, 150, 200,10,20,30]
})

df["Date"] = pd.to_datetime(df["Date"])
df.set_index("Date", inplace=True)
print(df["Sales"].rolling(window=3).mean())
# # dfMonths = df.resample("ME").sum()
# # print(dfMonths)
# dfyears= df.resample("YE").sum()
# print(dfyears)
