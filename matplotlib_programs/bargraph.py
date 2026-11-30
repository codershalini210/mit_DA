import matplotlib.pyplot as plt
import numpy as np
categories = ["A", "B", "C", "D"]
values = [10, 25, 15, 30]
values2=[12,26,21,35]
x = np.arange(len(categories))  # Numerical positions: [0, 1, 2, 3]
width = 0.35  
# Store each bar group in a variable
bars1 = plt.barh(x - width/2, values, width=width, label="P1", color="Green")
bars2 = plt.barh(x + width/2, values2, width=width, label="p2", color="Orange")

# Add data labels on top of each bar
plt.bar_label(bars1, padding=5)
plt.bar_label(bars2, padding=5)

plt.ylim(0, max(max(values), max(values2)) * 1.15)

plt.xticks(x, categories)
plt.title("Vertical Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.legend()
plt.show()