import matplotlib.pyplot as plt
import numpy as np

# Δεδομένα Premier League
players = ["Harry Kane", "Mo Salah", "Bruno Fernandes", "Jamie Vardy", "Son Heung-min"]
teams = ['Tottenham Hotspur', 'Liverpool', 'Manchester United', 'Leicester City', 'Tottenham Hotspur']
goals = [23, 25, 21, 22, 19]  # Γκολ (σεζόν)
assists = [8, 7, 11, 6, 10]   # Ασίστ (σεζόν)
games = [34, 33, 34, 35, 33]  # Αγώνες που έπαιξαν (σεζόν)
team_points = [65, 74, 70, 64, 65]  # Βαθμοί ομάδας (σεζόν)

plt.figure(figsize=(12,6))
plt.plot(players,goals,label='Season Goals By Player',linestyle='--',color='red',marker='o')
plt.xlabel('Players')
plt.ylabel('Goals')
plt.title('Premier League Top Scorers -Season Goals')
plt.grid()
plt.legend()
plt.show()
