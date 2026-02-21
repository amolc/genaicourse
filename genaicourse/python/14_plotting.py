# Topic: Matplotlib & Seaborn
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# Line Plot
x = np.arange(0, 5)
y = x ** 2
plt.figure()
plt.plot(x, y, marker="o")
plt.title("Line Plot")
plt.xlabel("x")
plt.ylabel("x^2")
# plt.show() # Commented out to avoid blocking execution

# Bar Chart
cats = ["A", "B", "C"]
vals = [5, 7, 3]
plt.figure()
plt.bar(cats, vals)
plt.title("Bar Chart")
# plt.show()

# Histogram
data = np.random.normal(loc=0, scale=1, size=200)
plt.figure()
plt.hist(data, bins=20)
plt.title("Histogram")
# plt.show()

# Box Plot (Seaborn)
try:
    tips = sns.load_dataset("tips")
    plt.figure()
    sns.boxplot(data=tips, x="day", y="total_bill")
    plt.title("Box Plot by Day")
    # plt.show()

    # Heatmap (Seaborn)
    corr = tips[["total_bill", "tip", "size"]].corr()
    plt.figure()
    sns.heatmap(corr, annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap")
    # plt.show()
except:
    print("Could not load tips dataset (requires internet)")
