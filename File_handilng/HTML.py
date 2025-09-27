def html(File_Name, Grid, cell, row, perc_stts):
    
    Grid.append(perc_stts) #Merging 2 lists to a one list to insert into a HTML File
    
    HTML='html'
    File=f"{File_Name}.{HTML}" #Creating the File name and the extension (.HTML)

    HTML_Data=(f'<html><head><title>{File}</title></head><body>') #Create Title Name

    HTML_Data+=("<table border='1' cellpadding='5' style='border-collapse: collapse;'>")

    for row in Grid:
        HTML_Data+="<tr>" 
        for cell in row:
            HTML_Data+="<td>{}</td>\n".format(cell) #Adding content to the Table
        HTML_Data+="</tr>\n"

    HTML_Data+="</table></body></html>" #Closing HTML tags

    with open(File,'w') as HTML_file:
        HTML_file.write(HTML_Data)
    return(HTML_file,HTML_Data,File)