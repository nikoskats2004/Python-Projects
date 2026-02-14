import matplotlib.pyplot as plt

goals = [45, 52, 48, 42, 50]

plt.figure(figsize=(10,6))
plt.hist(goals,bins=5,color='blue',edgecolor='black')
plt.xlabel('Goals Scored')
plt.ylabel('Numbers of players')
plt.title('Distribution of goals scored by players in UCL')
plt.show()
