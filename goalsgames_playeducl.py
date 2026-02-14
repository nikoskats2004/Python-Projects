import matplotlib.pyplot as plt
import numpy as np

players = ["Lionel Messi", "Cristiano Ronaldo", "Robert Lewandowski", "Kylian Mbappe", "Erling Haaland"]
teams = ["PSG", "Manchester United", "Bayern Munich", "PSG", "Borussia Dortmund"]
goals = [12, 15, 16, 13, 14]
assists = [5, 6, 4, 7, 5]
games_played = [10, 10, 10, 10, 10]
colors = ['red', 'blue', 'green', 'orange', 'purple']
markers = ['o', 's', '^', 'D', 'v']
plt.figure(figsize=(10,6))
for i in range(len(players)):
    plt.scatter(games_played[i], goals[i], color=colors[i], marker=markers[i], s=100, label=players[i])
plt.xlabel('Games Played')
plt.ylabel('Goals Scored')
plt.title('Top Football Scorers-Games vs Goals')
plt.legend()
plt.grid(True)
plt.show()