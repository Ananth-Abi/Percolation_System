# Calling the module
import datetime
import random



# Write results to text file
def write_to_text_file(grid, percolation_status):
    "This block of code will display the output in text file"
    dat = datetime.datetime.now()
    filename = (str(dat.year) + '_' + str(dat.month).zfill(2) + '_' + str(dat.day).zfill(2) + '_' + str(random.randint(1000,9999)) + '.txt')
    with open(filename , "w") as file:
        for row in grid:
            for i in row:
                if i == '':
                    file.write('  ')
                else:
                    file.write(str(i))
                file.write(' ')
            file.write('\n')
        for j in percolation_status:
            file.write(j + ' ')


# Write results in html file
def write_to_html_file(grid, percolation_status):
    dat = datetime.datetime.now()
    html_filename = (str(dat.year) + '_' + str(dat.month).zfill(2) + '_' + str(dat.day).zfill(2) + '_' + str(random.randint(1000,9999)) + '.html')
    with open(html_filename, "w") as html_file:
        html_file.write("<html>\n")
        html_file.write("<head><title>Grid and Percolation Status</title>")
        html_file.write("<style>table { border-collapse: collapse; }")
        html_file.write("td, th { border: 1px solid black; padding: 8px; width: 20px; text-align: center; }</style>")
        html_file.write("</head>\n")
        html_file.write("<body>\n")
        html_file.write("<table>\n")
        for row in grid:
            html_file.write("<tr>")
            for i in row:
                if i != '':
                    html_file.write("<td>" + str(i) + "</td>")
                elif i == '':
                    html_file.write("<td>" + str(i) + "</td>")
            html_file.write("</tr>\n")
        html_file.write("<tr>")
        for j in percolation_status:
            html_file.write("<td>" + str(j) + "</td>")
        html_file.write("</tr>\n")
        html_file.write("</table>\n")
        html_file.write("</body>\n")
        html_file.write("</html>")
