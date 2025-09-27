#Import modules
import random
import prettytable
import sys
import datetime

#importng packages and modules
import File_handilng.HTML
import File_handilng.TXT

#Creating Tables
Table_Grid= prettytable.PrettyTable()
Number_confirmation= prettytable.PrettyTable()

#MCustomizing the Grids
Table_Grid.set_style(prettytable.SINGLE_BORDER)
Table_Grid.header=False
Number_confirmation.header=False
Number_confirmation.border=False
Number_confirmation.left_padding_width=2

# Getting the user input in the cmd
try:
    Grid_size = sys.argv[1]
    Grid_dimention = Grid_size.split("x") #Splitting the inputs besides the x to get the rows and columns
    if Grid_size=="": #Creating a constant value if the user didn't input anything
        rows=5
        columns=5
    else:   # Taking Grid dimentions according to the inputs
        rows = int(Grid_dimention[0])
        columns = int(Grid_dimention[1])

        if rows < 3 or columns < 3 or rows > 9 or columns > 9:
            print("Error: Grid dimention should be in the range of 3x3 to 9x9")  #Error message for grid size out of range
            exit()

except ValueError:
    print ("Error: Please follow the format 'ROWS'x'COLUMNS'") #Error message for not following the correct format
    exit()

#Default grid
except IndexError:
    rows=5
    columns=5

#Generating the grid
Grid = []
for row in range(rows):
    Grid_row = [] #Rows of the final grid
    for x in range(columns):
        if random.random() <0.20: #Random generation of empty cells
            cell = ""
        else:
            cell = str(random.randint(10,99)) #Random generation of 2 digit numbers
        Grid_row.append(cell)
    Grid.append(Grid_row)

#Checking status of percolation process
perc_stts=[] #List for perscolation status
for columns in range (columns):
    if any (Grid[row][columns]==""for row in  range(rows)):
        #Checking...
        perc_stts.append('NO')
    else:
        perc_stts.append('OK')

def displaying_Tables():
    #Displaying the Grid Table
    for row in Grid:
        Table_Grid.add_row(row)
    print(Table_Grid)

    #Diplaying the Percolation list Table
    Number_confirmation.add_row(perc_stts)
    print(Number_confirmation)

displaying_Tables()

#File Rename Format creating
Date= datetime.datetime.now()
Year = (Date.strftime("%Y"))
Month = (Date.strftime("%m"))
Day = (Date.strftime("%d"))
random_num = random.randint(1000,9999)

File_Name= f"{Year}_{Month}_{Day}_{random_num}" # Format

File_handilng.HTML.html(File_Name, Grid, cell, row,perc_stts)
File_handilng.TXT.textfile(File_Name,Grid,row,perc_stts)