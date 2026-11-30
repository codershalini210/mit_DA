import matplotlib.pyplot as plt

values = [80, 30, 30]
labels = ["A", "B", "C"]
explode = [0.1, 0, 0]
plt.pie(values, labels=labels,explode=explode,autopct="%1.2f%%",colors=["Red","Blue","Green"],startangle=30)

plt.title("Simple Pie Chart")
plt.show()