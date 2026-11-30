import matplotlib.pyplot as plt 
x = ["Jan","Feb","Mar","April","May"]
y1 =[25,36,54,21,45]
y2=[55,65,24,54,36]

plt.plot(x,y1,label="P1",color="Red",linestyle="--",linewidth=2,marker="o",
         markerfacecolor="Blue")
# ,ds='steps-pre')
plt.plot(x,y2,label="p2",color="green",ls="-.",lw=3,marker="*", 
         mfc="Yellow",ms=15)
plt.xlabel("Month")
plt.ylabel("Sales in lakh")
plt.legend()
plt.box(on=False)
plt.grid(visible=True)
plt.title("Sales Trend")
plt.show()