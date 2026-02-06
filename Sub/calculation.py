# Calling the modules
import Sub.generate
import Sub.check
import Sub.result
import Sub.display




def calculate(rows, cols, empty_chance):
    "This block of code will helpful in managing the modules"

    # Generate grid
    grid = Sub.generate.generate_grid(rows, cols, empty_chance)

    # Check percolation
    percolation_status = Sub.check.check_percolation(grid)

    # Percolation status
    Sub.display.display_grid(grid, percolation_status)

    # Write to text file
    Sub.result.write_to_text_file(grid, percolation_status)

    # Write to html file
    Sub.result.write_to_html_file(grid, percolation_status)

    
