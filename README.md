# EvolveSquaredle
*Evolution algorithm to find the 4x4 grids of letters that contain the most words*

I made this project due to my interest in the daily word game **Squaredle** (https://squaredle.app/). I wanted to find out how effective evolution simulations such as **Carykh's** (https://www.youtube.com/watch?v=GOFws_hhZs8) at generating 'Good' Squaredle puzzles- those with lots of unique words.

You can run the project by calling evolve_grids inside evolve_squaredle.py. 

evolve_grids takes 3 arguments:
1. Population size
2. Number of generations
3. Cutoff percentage - what proportion of the population dies each generation

## How it works
1. Generate a population of 4x4 grids uniformly at random
2. Sort the population according to the number of words they contain (using all_words_in_grid())
3. Cut down the population to only the top (1-cutoff)% best grids
4. Duplicate these grids to fill the original population size
5. Mutate the added grids by randomly changing 0-8 different letters to new ones, uniformly at random

## Analytics

You can also run evolvesquaredleanalytics.py to investigate:
1. The average number of words in the best found square after n generations (approximate log distribution)
2. The effect that the following have on the rate of convergence to a high-scoring grid:
    1. population size
    2. cutoff percentage (Not yet implemented)
    3. probability distribution for the number of mutated letters (uniform 0-n, Gaussian, exponential) (Not yet implemented)
3. The proportion of the time that each letter in the alphabet is found in a high-scoring grid (Not yet implemented)
