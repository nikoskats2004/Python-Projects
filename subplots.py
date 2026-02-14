import matplotlib.pyplot as plt

# Δεδομένα παικτών
players = ['Lionel Messi', 'Cristiano Ronaldo', 'Neymar Jr.', 'Kylian Mbappe', 'Robert Lewandowski']
goals = [36, 34, 21, 33, 41]
assists = [12, 7, 10, 7, 5]
dribbles = [174, 89, 142, 90, 41]

# Εύρεση index μέγιστων τιμών
max_goal_idx = goals.index(max(goals))
max_assist_idx = assists.index(max(assists))
max_dribble_idx = dribbles.index(max(dribbles))

# Δημιουργία υποδιαγραμμάτων 3x1 με κοινό άξονα x
fig, axes = plt.subplots(3, 1, figsize=(10, 12), sharex=True)

# --- Subplot 1: Goals ---
axes[0].bar(players, goals)
axes[0].set_title("Goals")
axes[0].set_ylabel("Goals")
axes[0].grid(True)
axes[0].annotate(
    f"Highest: {players[max_goal_idx]} ({goals[max_goal_idx]})",
    xy=(max_goal_idx, goals[max_goal_idx]),
    xytext=(max_goal_idx, goals[max_goal_idx] + 2),
    ha='center',
    arrowprops=dict(arrowstyle="->")
)

# --- Subplot 2: Assists ---
axes[1].bar(players, assists)
axes[1].set_title("Assists")
axes[1].set_ylabel("Assists")
axes[1].grid(True)
axes[1].annotate(
    f"Highest: {players[max_assist_idx]} ({assists[max_assist_idx]})",
    xy=(max_assist_idx, assists[max_assist_idx]),
    xytext=(max_assist_idx, assists[max_assist_idx] + 1.5),
    ha='center',
    arrowprops=dict(arrowstyle="->")
)

# --- Subplot 3: Successful Dribbles ---
axes[2].bar(players, dribbles)
axes[2].set_title("Successful Dribbles")
axes[2].set_ylabel("Dribbles")
axes[2].grid(True)
axes[2].annotate(
    f"Highest: {players[max_dribble_idx]} ({dribbles[max_dribble_idx]})",
    xy=(max_dribble_idx, dribbles[max_dribble_idx]),
    xytext=(max_dribble_idx, dribbles[max_dribble_idx] + 10),
    ha='center',
    arrowprops=dict(arrowstyle="->")
)

plt.xticks(rotation=15)
plt.tight_layout()
plt.show()
