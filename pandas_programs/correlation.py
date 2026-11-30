import pandas as pd

df = pd.DataFrame({
    "Category": ["A", "B", "A", "C", "B"],
    "Sales": [100, 200, 150, 300, 250],
    # "Profit": [0.8,1,0.3,2,1.2]
    "Profit":[10,20,15,30,25],
    "Discount":[5,6,4,2,1]
})
# print(df.corr(numeric_only=True))
print(df[["Sales", "Profit"]].corr())