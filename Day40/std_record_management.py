#student record maangement
import json
std=[
    {"name": "Arjun", "rollno": 1, "branch": "AIML", "marks": 34},
    {"name": "Sanju", "rollno": 3, "branch": "DS", "marks": 56},
    {"name": "Nani", "rollno": 4, "branch": "CS", "marks": 87}
]
result=json.dumps(std)
print(result)#json
print(std)
with open("std.json","w")as file:
   json.dump(std,file,indent=4)

with open("std.json","r")as file:
   output=json.load(file)
for student in output:
   print("Name:", student["name"])
   print("Roll No:", student["rollno"])
   print("Branch:", student["branch"])
   print("Marks:", student["marks"])
   print("----------------")
#avg
total=0
for student in output:
   total+=student["marks"]