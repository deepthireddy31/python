#read using DictReader
import csv 
marks=0
std_count=0
with open(r"C:\Users\deept\python project\python practise2\Day41_handling_csv_module\stds.csv","r")as file:
    data=csv.DictReader(file)
    print(data.fieldnames)
    for row in data:
        print(row)
        print(row['name'], row['marks'])
        #calculate average
        marks+=int(row['marks'])
        std_count+=1
if std_count>0:
    avg_marks=marks/std_count
    print(f"avg marks:{avg_marks:.2f}")  
else:
    print("No student records found")      


