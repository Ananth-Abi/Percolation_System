# Importing required module
import sys
import Sub.calculation

try:
    # Check if command-line arguments are provided
    if len(sys.argv) > 1:
        dimension = sys.argv[1]
        if len(dimension) == 3 and dimension[1] == 'x':
            rows = int(dimension[0])
            cols = int(dimension[2])
            if 3 <= rows <= 9 and 3 <= cols <= 9:
                empty_chance = 0.1  # Declaring chance for empty cells
                Sub.calculation.calculate(rows, cols, empty_chance)  # Calling the function
            else:
                raise ValueError("Dimension is not suitable. Dimension should be between 3x3 to 9x9")
        else:
            raise ValueError("Invalid dimension format. Please use the format NxM, where N and M are integers.")

    else:
        rows, cols = 5, 5  # Default dimension
        empty_chance = 0.1  # Declaring chance for empty cells
        Sub.calculation.calculate(rows, cols, empty_chance)

except ValueError as i:
    print("Error:", i)
except:
    print("Error: An unexpected error occurred")

