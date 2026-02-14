import matplotlib.pyplot as plt
import numpy as np

players = ["Lionel Messi", "Cristiano Ronaldo", "Robert Lewandowski", "Kylian Mbappe", "Erling Haaland"]
teams = ["PSG", "Manchester United", "Bayern Munich", "PSG", "Borussia Dortmund"]
goals = [12, 15, 16, 13, 14]
assists = [5, 6, 4, 7, 5]
games_played = [10, 10, 10, 10, 10]

plt.figure(figsize=(10,6))
plt.plot(players,goals,marker='o',color='yellow',linewidth=2)
plt.xlabel('Players')
plt.ylabel('Goald Scored')
plt.title('Top Scorers in Champions league')
plt.grid()
plt.legend(['Goals'])
plt.show()