#wrtie into csv file using csv.writer()
import csv
with open("marks.csv","w",newline="")as file:
    marks=csv.writer(file)
    marks.writerow([56,78])
    marks.writerow([2,5])
    #marks.writerows--to write multiple rows
#print(marks)