import matplotlib.pyplot as plt
import numpy as np

categories = ["A", "B", "C", "D"]
values = [10, 25, 15, 30]
values2 = [12, 26, 21, 35]

x = np.arange(len(categories))
width = 0.35

# Create horizontal grouped bars
bars1 = plt.barh(x - width/2, values, height=width,
                 label="P1", color="Green")

bars2 = plt.barh(x + width/2, values2, height=width,
                 label="P2", color="Orange")

# Add data labels
plt.bar_label(bars1, padding=5)
plt.bar_label(bars2, padding=5)

# Set category labels on Y-axis
plt.yticks(x, categories)

# Add chart title and axis labels
plt.title("Horizontal Bar Chart")
plt.xlabel("Values")
plt.ylabel("Categories")

plt.legend()
plt.tight_layout()
plt.show()