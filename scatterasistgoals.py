import matplotlib.pyplot as plt
import numpy as np

goals = [45, 52, 48, 42, 50]
assists = [20, 15, 18, 23, 22]
minutes = [2800, 2900, 2750, 2700, 2850]

data=np.array([goals,assists,minutes])
corr_matrix=np.corrcoef(data)
plt.figure(figsize=(12,6))
plt.scatter(goals,assists,c=minutes,cmap='viridis',s=100)
plt.colorbar(label='Minutes Played')
plt.title('Player Performance: Goals vs Assists')
plt.xlabel('Goals')
plt.ylabel('Assists')
plt.grid(True)
plt.show()