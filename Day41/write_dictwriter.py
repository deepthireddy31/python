#write in to csv as dictionaries usinf csv.DictWriter()
import csv
with open("emp.csv","w",newline="")as file:
    columns=(['id','name','salary'])
    data=csv.DictWriter(file,fieldnames=columns)
    data.writeheader()#writes the col headings
    data.writerow({
        'id':3,
        'name':'bob',
        'salary':5600
    })
    data.writerow({
            'id':1,
            'name':'david',
            'salary':74000
        })