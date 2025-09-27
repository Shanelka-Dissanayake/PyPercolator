import prettytable

def textfile(File_Name, Grid, row, perc_stts):
    textfile_table=prettytable.PrettyTable() #create a table to Align numbers properly
    textfile_table.header=False #Hiding the Table borders according to the prefered output
    textfile_table.border=False

    txt="txt"
    File=f"{File_Name}.{txt}" #Creating the text file extension(.txt) and the Name

    with open(File,'w') as Save_file:
        for row in Grid:
            textfile_table.add_row(row)
        textfile_table.add_row(perc_stts)
        Save_file.write(f'{str(textfile_table)}')
    return(textfile_table,Save_file,File)