import matplotlib.pyplot as plt
import numpy as np


goals = [45, 52, 48, 42, 50]
assists = [20, 15, 18, 23, 22]
minutes = [2800, 2900, 2750, 2700, 2850]


data = np.array([goals, assists, minutes])


corr_matrix = np.corrcoef(data)


plt.figure(figsize=(8, 6))
plt.imshow(corr_matrix, cmap='hot', interpolation='nearest')
plt.colorbar(label='Correlation')


labels = ['Goals', 'Assists', 'Minutes']
plt.xticks(range(3), labels)
plt.yticks(range(3), labels)

plt.title('Correlation Heatmap')
plt.show()
