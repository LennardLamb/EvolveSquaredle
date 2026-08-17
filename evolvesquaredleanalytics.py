
#Different analytical tools to test best parameters

from evolvesquaredle import evolve_grids
import matplotlib.pyplot as plt
import numpy as np

steps = 2
step_size = 5

#average best grid at fixed population size after given number of generations
gens = 20
avg_score_progress = np.zeros(gens)

for j in range(10):
    score_progress = np.array(evolve_grids(5, gens, 4/5, 'score_evolution'))
    avg_score_progress += score_progress
avg_score_progress *= 1/20
plt.plot(avg_score_progress)
plt.show()




'''
#effect of population size on average best grid per generation
for i in range(5, 5 + steps*step_size, step_size):
    avg_score_progress = np.zeros(20)
    for j in range(3):
        score_progress = np.array(evolve_grids(i, 20, 4/5, 'score_evolution'))
        avg_score_progress += score_progress
    avg_score_progress *= 1/3
    plt.plot(score_progress, color=plt.cm.rainbow((i/step_size-1) / (steps - 1)), label=f'{i} generations')
plt.show()
'''
