'''
Problems around grids and traversing grids

'''
# There is a robot sitting on the top left corner of a two dimensional grid
# with m rows and n columns. The robot is trying to get to the bottom right corner.
# You can give the robot only two types of operations, move right or move down.
# Write a program that will calculate how many possible paths there are.

# look into a memiozation solution eg: functools.lrucache

def unique_paths(rows, cols):
    # Initialize the first row with 1s
    row = [1] * cols
    # Update the row n-1 times
    for i in range(rows - 1):
        new_row = [1] * cols
        for j in range(1, cols):
            # Current cell = cell above + cell to the left -> (row[j]) + new_row[j-1]
            new_row[j] = new_row[j-1] + row[j]
        row = new_row
    return row[-1]


def print_grid(g :list) :
    for i in range(len(g)) :
        print(g[i])


def unique_paths_2(m :int, n :int) -> int :
    if m <= 0 or n <= 0 :
        return 0
    elif m == 1 and n == 1 :
        return 1
    # setup grid
    grid = [ [0] * n for _ in range(m)]
    for i in range(n) :
        grid[0][i] = 1
    for j in range(m) :
        grid[j][0] = 1
    # iterate over grid and add top and left cell
    for i in range(1, m) :
        for j in range(1, n) :
            grid[i][j] = grid[i-1][j] + grid[i][j-1]
    #print_grid(grid)
    return grid[m-1][n-1]

import functools

@functools.lru_cache
def unique_paths_recursive(m :int, n :int) -> int:
    if m == 0 or n == 0 :
        return 0
    elif m == 1 and n == 1 :
        return 1
    else :
        return unique_paths_recursive (m-1 , n) + unique_paths_recursive(m , n-1)



print(f"paths for {3, 3} grid: {unique_paths(3, 3)}")

print(f"paths for {5, 5} grid: {unique_paths(5, 5)}")

print(f"paths for {5, 10} grid: {unique_paths(5, 10)}")

print(f"paths for {10, 10} grid: {unique_paths(10, 10)}")

print(f"paths for {12, 11} grid: {unique_paths(11, 12)}")

print(f"paths for {12, 12} grid: {unique_paths(12, 12)}")

print(f"paths for {15, 15} grid: {unique_paths(15, 15)}")

print ("------- iter/dp -------")

print(f"iter/dp result for {3, 3} grid : {unique_paths_2(3, 3)}")

print(f"iter/dp result for {5, 5} grid : {unique_paths_2(5,5)}")

print(f"iter/dp result for {5, 10} grid : {unique_paths_2(5,10)}")

print(f"iter/dp result for {12, 11} grid : {unique_paths_2(11,12)}")

print(f"iter/dp result for {12, 12} grid : {unique_paths_2(12,12)}")

print(f"iter/dp result for {15, 15} grid : {unique_paths_2(15,15)}")

print ("------- recursive -------")

print(f"resursive result for {3, 3} grid : {unique_paths_recursive(3,3)}")

print(f"resursive result for {5, 5} grid : {unique_paths_recursive(5,5)}")

print(f"resursive result for {5, 10} grid : {unique_paths_recursive(5,10)}")

print(f"resursive result for {12, 11} grid : {unique_paths_recursive(11,12)}")

print(f"resursive result for {12, 12} grid : {unique_paths_recursive(12,12)}")

print(f"resursive result for {1, 14} grid : {unique_paths_recursive(1,14)}")