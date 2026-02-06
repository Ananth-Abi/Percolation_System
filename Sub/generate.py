# Calling the module random
import random

def generate_grid(rows, cols, empty_chance):
    "This block of code is to generate a grid with random numbers and emplty slots"
    # Creating a list to store the random values
    grid = []
    for i in range (rows):
        row = []
        for j in range (cols):
            if random.random() < empty_chance:
                row.append('') # Empty cell
            else:
                row.append(random.randint(10,99)) # Rnadom 2 digit number
        grid.append(row)
    return grid
