import matplotlib.pyplot as plt

assists = [20, 15, 18, 23, 22]

plt.figure(figsize=(10,6))
plt.boxplot(assists, vert=False)
plt.title('Distribution of Assists')
plt.xlabel('Assists')
plt.show()