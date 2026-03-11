import matplotlib.pyplot as plt

langages = ['Python', 'C', 'Java', 'C++', 'C#', 'VB', 'JS', 'PHP', 'Ass.']
popularite = [15.33, 14.08, 12.13, 8.01, 5.37, 5.23, 1.83, 1.79, 1.60]

plt.bar(langages, popularite, color='steelblue')
plt.title('Popularité des langages de programmation')
plt.xlabel('Langages')
plt.ylabel('Popularité')
plt.tight_layout()
plt.show()
