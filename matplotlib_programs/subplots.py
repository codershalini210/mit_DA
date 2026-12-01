 import matplotlib.pyplot as plt
x = [1, 2, 3, 4]
y1 = [10, 20, 30, 40]
y2 = [40, 30, 20, 10]
plt.figure(figsize=(10, 8))
plt.subplot(2, 2, 1)
plt.plot(x, y1)
plt.title("Plot 1")

plt.subplot(2, 2, 2)
plt.plot(x, y2)
plt.title("Plot 2")

values = [80, 30, 30]
labels = ["A", "B", "C"]
explode = [0.1, 0, 0]
plt.subplot(2,2,3)
plt.pie(values, labels=labels,explode=explode,autopct="%1.2f%%",colors=["Red","Blue","Green"],startangle=30)
plt.title("Simple Pie Chart")


plt.subplot(2,2,4)
plt.scatter(x,y1)
plt.title("Eg Scatter")
plt.tight_layout()
plt.show()