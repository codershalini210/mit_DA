import pandas as pd

df = pd.read_csv("./files/customer.csv")
print(df.head())
pt_state = df.pivot_table(values="CustomerName",index="State",aggfunc="count" )
pt_state.columns = ["No of Customers"]
print(pt_state)
# df = pd.DataFrame({
#     "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
#     "City":["Vapi","Vapi","Ahmedabad","Ahmedabad","Vapi","Rajkot"],
#     "Employee": ["A", "B", "C", "D", "E", "F"],
#     "Salary": [50000, 40000, 60000, 70000, 45000, 55000]
# })
# pt_department =df.pivot_table(values="Salary",index="Department",
#                               aggfunc=["sum","max","min"])
# pt_department.columns=["Total ","MAX","MIN"]
# print(pt_department)
