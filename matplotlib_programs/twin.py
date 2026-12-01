import matplotlib.pyplot as plt

fig, ax1 = plt.subplots()

x = [1, 2, 3, 4]
y1 = [15, 22, 20, 40]
y2 = [100, 200, 300, 400]

ax1.plot(x, y1, color="blue")
ax1.set_ylabel("Sales", color="blue")

ax2 = ax1.twinx()
ax2.plot(x, y2, color="red")
ax2.set_ylabel("Revenue", color="red")

plt.title("Twin Axes Example")
plt.savefig("twin_axes_example.png")
plt.show()