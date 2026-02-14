import numpy as np
import matplotlib.pyplot as plt

players = ['Lionel Messi', 'Cristiano Ronaldo', 'Robert Lewandowski', 'Kylian Mbappe', 'Erling Haaland']
player_indices = np.arange(len(players))  # the x locations for the players
goals = np.array([45, 52, 48, 42, 50])
assists = np.array([20, 15, 18, 23, 22])

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

for i, player in enumerate(player_indices):
    ax.bar3d(i, goals[i], 0, 0.4, 0.8, assists[i], color='b')

ax.set_title('3D Bar Plot of Player Performance')
ax.set_xticks(player_indices)
ax.set_xticklabels(players, rotation=45, horizontalalignment='right')
ax.set_xlabel('Players')
ax.set_ylabel('Goals')
ax.set_zlabel('Assists')
plt.show()