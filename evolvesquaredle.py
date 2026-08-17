# -*- coding: utf-8 -*-
"""
Created on Sun Mar 12 21:29:48 2023

@author: aidan
"""

import random
import string
import copy
from wordsingrid import all_words_in_grid
import matplotlib.pyplot as plt

alphabet = string.ascii_lowercase

'''
print(all_words_in_grid([['m', 'r', 'n', 't'],
                         ['p', 'a', 'e', 'i'],
                         ['t', 's', 'l', 'd'],
                         ['w', 'o', 'n', 'b']], 'lst')) #476 words
'''

class ScoredGrid: #A ScoredGrid contains a grid of digits and a fitness value

    def __init__(self, grid, fitness):
        self.grid = grid
        self.fitness = fitness

    def mutate_grid(self):
        output = copy.deepcopy(self.grid)
        for i in range (random.randint(0,8)):
            output[random.randint(0,3)][random.randint(0,3)] = random.choice(alphabet)
        return ScoredGrid(output, 0)


def refill_population(population, cutoffpercent):
    newpopulation = copy.deepcopy(population)
    copies = int(1 / (1 - cutoffpercent) - 1)
    for scored_grid in population:
        newpopulation.extend([scored_grid.mutate_grid() for i in range(copies)]) 
    return newpopulation

def create_population(population_size):
    population = []
    for i in range (population_size):
        grid_data = [[random.choice(alphabet) for j in range(4)] for i in range(4)]
        new_grid = ScoredGrid(grid_data, 0) #initialise grid with score of 0
        population.append(new_grid)
    print(f'Generated {population_size} random grids.')
    return population

def evolve_grids(population_size, gens=100, cutoffpercent = 4/5, return_type = 'grid'):
    #create a random population
    population = create_population(population_size)
    best_scores = []

    #evaluate the population
    for i in range (gens):
        for j, grid_object in enumerate(population):
            #print(f'evaluating gen {i}, grid {j}.')
            grid_object.fitness = all_words_in_grid(grid_object.grid)
            #rank the population by word count
        population = sorted(population, key=lambda x: x.fitness)

        #display highest scoring board and its word count 
        best_scores.append(population[-1].fitness)
        best_grid = population[-1].grid

        print(f'Generation {i+1}. Max fitness: {population[-1].fitness}. \n Best grid: {best_grid}')

        #cut down to smaller population
        cutoff = int(population_size*cutoffpercent)
        small_population = population[cutoff:]


        #kill off the bottom 80%
        #breed and randomly mututate the remaining 20%

        population = refill_population(small_population, cutoffpercent)
        #repeat
    
    match return_type:
        case 'grid':
            return best_grid
        case 'score_evolution':
            return best_scores

#evolve_grids(40, 40, 4/5) #pop size 40, 40 gens, 4/5 dieoff

