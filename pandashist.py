import pandas as pd
import matplotlib.pyplot as plt


data = {
    'Player': ['Lionel Messi', 'Cristiano Ronaldo', 'Neymar Jr.', 'Kylian Mbappe', 'Robert Lewandowski'],
    'Games Played': [38, 40, 35, 39, 34],
    'Goals': [36, 34, 21, 33, 41],
    'Assists': [12, 7, 10, 7, 5],
    'Successful Dribbles': [174, 89, 142, 90, 41],
    'Yellow Cards': [3, 5, 6, 2, 1]
}

df = pd.DataFrame(data)
plt.figure(figsize=(10,6))
plt.hist(df['Yellow Cards'],bins=5,color='Teal',edgecolor='black')
plt.title('Distribution of Yellow Cards among Top Football Players',fontsize=14)
plt.xlabel('Number of Yellow Cards',fontsize=12)
plt.ylabel('Number of Players',fontsize=12)
plt.grid(axis='y',alpha=0.75)
plt.show()