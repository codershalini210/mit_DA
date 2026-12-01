# import pandas as pd
# import matplotlib.pyplot as plt

# df = pd.DataFrame({
#     "Product": ["A", "B", "A", "C", "B"],
#     "Sales": [100, 200, 150, 300, 250]
# })

# grouped = df.groupby("Product")["Sales"].sum()
# # print(grouped)
# # grouped.plot(kind="bar", color="skyblue")
# plt.bar(grouped.index, grouped.values, color="skyblue")
# plt.title("Product-wise Sales")
# plt.xlabel("Product")
# plt.ylabel("Total Sales")

# plt.show()

# -----------------------------
# import matplotlib.pyplot as plt

# fig, ax = plt.subplots()

# x = [1, 2, 3, 4]
# y = [10, 20, 30, 40]

# ax.plot(x, y)
# ax.set_title("Object Oriented Plot")
# ax.set_xlabel("X Axis")
# ax.set_ylabel("Y Axis")

# plt.show()
# -----------------------


import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2, figsize=(10, 4))

ax[0].plot([1, 2, 3], [10, 20, 30])
ax[0].set_title("Plot 1")

ax[1].bar(["A", "B", "C"], [5, 10, 15])
ax[1].set_title("Plot 2")

plt.tight_layout()
plt.show()