import matplotlib.pyplot as plt 

x = ["Jan", "Feb", "Mar","APr"]
y = [100, 200, 150,0]
# plt.plot(x,y)
# plt.bar(x,y)
plt.scatter(x,y)
plt.title("Monthly sales")
plt.show()