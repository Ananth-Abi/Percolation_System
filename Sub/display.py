# Calling the module prettytable
import prettytable


def display_grid(grid, percolation_status):
    "This block of code is to display grid with percolation status"
    # Declaring the variable for pretty table module
    table = prettytable.PrettyTable()
    table.set_style(prettytable.SINGLE_BORDER)
    table.hrules = prettytable.ALL
    table.left_padding_width = 2
    table.header = False  # Set header to False to treat the first row as a data row

    # Add the values to the prettytable
    for row in grid:
        table.add_row(row)
    print(table)
    # printing the persolation status according the values
    for status in percolation_status:
        print(end = '  ')
        print(status ,end = '  ')
