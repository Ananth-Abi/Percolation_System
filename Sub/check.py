def check_percolation(grid):
    "This block of code is to check whether the percolation is possible"
    # Declaring a list to get the status
    result = []
    # Iterate loop for columns
    for col in range(len(grid[0])):
        percolation_possible = 'OK'
        for row in range(len(grid)): # Irerate loop for rows
            if grid[row][col] == '':
                percolation_possible = 'NO'
                break
        result.append(percolation_possible)
    return result
