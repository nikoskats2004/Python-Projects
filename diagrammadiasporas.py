import matplotlib.pyplot as plt
import numpy as np

goals = [45, 52, 48, 42, 50]
assists = [20, 15, 18, 23, 22]
minutes_played = [2800, 2900, 2750, 2700, 2850]

fig = plt.figure(figsize=(10,6))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(goals, assists, minutes_played, c='red', marker='o')
ax.set_title('3D Scatter Plot of Goals, Assists and Minutes Played')
ax.set_xlabel('Goals')
ax.set_ylabel('Assists')
ax.set_zlabel('Minutes Played')
plt.show()