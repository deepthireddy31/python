#reading a csv file in python uisng csv module
import csv
with open(r"C:\Users\deept\python project\python practise2\Day41_handling_csv_module\stds.csv","r")as file:
    data=csv.reader(file)
    for row in data:
        print(row)#displays each row with lists and values as str

