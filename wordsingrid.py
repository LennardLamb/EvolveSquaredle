# -*- coding: utf-8 -*-
"""
Created on Sun Mar 12 19:02:27 2023

@author: aidan
"""

def get_adjacencies(gridref,gridsize=3):
    adjacencies = []
    if gridref[0] > 0:
        adjacencies.append([gridref[0]-1,gridref[1]]) #above
        if gridref[1] > 0:
            adjacencies.append([gridref[0]-1,gridref[1]-1]) #up-left
        if gridref[1] < gridsize:
            adjacencies.append([gridref[0]-1,gridref[1]+1]) #up-right
    if gridref[0] < gridsize:
        adjacencies.append([gridref[0]+1,gridref[1]]) #down
        if gridref[1] > 0:
            adjacencies.append([gridref[0]+1,gridref[1]-1]) #down-left
        if gridref[1] < gridsize:
            adjacencies.append([gridref[0]+1,gridref[1]+1]) #down-right
    if gridref[1] > 0:
        adjacencies.append([gridref[0],gridref[1]-1]) #left
    if gridref[1] < gridsize:
        adjacencies.append([gridref[0],gridref[1]+1]) #right         
    return adjacencies

def search_grid(letter, grid):
    locations = []
    for row in grid:
        if letter in row: #search for appropriate start points
            locations.append([grid.index(row), row.index(letter)])
    return(locations)

def is_word_in_grid(word,grid):
    for letter in word:
        if search_grid(letter, grid) == []:
            #print(letter + ': not in grid')
            return False
    else:
        #print('all letters in grid. proceeding...')
        pass
    

    for i, letter in enumerate(word):
        if i == 0: #find the start points, and set them as routes
            start_locations = search_grid(word[0],grid) 
            routes = []
            for start_location in start_locations:
                routes.append([start_location])
            #print('start positions: ', routes)
        else:
            if len(routes) == 0:
                return False
            newroutes = [] #clear output list
            #print('input list: ', routes)
            for route in routes: #load input list
                #print('current route: ', route)
                adjacencies = get_adjacencies(route[-1]) #get adjacent square co-ords
                for adjacent_square in adjacencies:
                    if letter == grid[adjacent_square[0]][adjacent_square[1]]:
                        if not adjacent_square in route:
                            newroute = route
                            newroute.append(adjacent_square)
                            newroutes.append(newroute)
                            #print('adding new route: ',newroute)
            routes = newroutes #copy output to input
            #print('output list: ', newroutes)
    if len (routes) != 0:
        return True
    else:
        return False


#is_word_in_grid('abgh',grid)


def all_words_in_grid(grid, return_type = 'num'):
    words = open("words.txt", encoding='utf8')
    lines = words.read()
    lines = lines.split()
    
    total_words = 0
    word_list = []
    for word in lines:
        if is_word_in_grid(word,grid):
            total_words += 1
            word_list.append(word)
    if return_type == 'num':
        return total_words
    elif return_type == 'lst':
        return word_list
    else:
        raise ValueError('Unknown return_type')


'''
print(all_words_in_grid(
    [['a','b','c','d'],
     ['e','a','g','h'],
     ['i','j','a','l'],
     ['m','n','o','p']]
    ))
'''


#take each previous route 
#find adjacent squares to the final square visited in each
#add all the ones that visit the next letter as a possible new route
#discount ones that visit squares already visited in this route
#copy data into an 'old routes' grid
#repeat
