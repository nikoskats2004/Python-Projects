import matplotlib.pyplot as plt
import numpy as np

players = ["Lionel Messi", "Cristiano Ronaldo", "Robert Lewandowski", "Kylian Mbappe", "Erling Haaland"]
assists = [5, 6, 4, 7, 5]

# Θέσεις στον x-άξονα
x = np.arange(len(players))

plt.figure(figsize=(10,6))
plt.bar(x, assists, color='skyblue', width=0.4)  # x = θέσεις, assists = ύψη

# Προσαρμογή ticks και labels
plt.xticks(ticks=x, labels=players, rotation=30)  # Περιστροφή για να φαίνονται καθαρά
plt.xlabel('Players')
plt.ylabel('Assists')
plt.title('Top Assisters in UCL')

# Προσαρμογή ορίων άξονα y για καλύτερη οπτικοποίηση
plt.ylim(0, max(assists)+2)

plt.grid(axis='y')  # Grid μόνο στον y-άξονα
plt.show()
