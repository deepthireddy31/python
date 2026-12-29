
import json
with open("emp.json","r")as file:
    emp=json.load(file)
    print(emp)
#update salary and add college
emp["salary"]=[3000,5000,4000]
emp["college"]="sri indu"
with open("emp.json","a+")as file:
    json.dump(emp,file,indent=4)
    print(emp)
