#basic json usind dumps method/function
import json
data={
    "name":"neha",
    "Age":30,
    "Branch":"ds",
    "skills":["python","java","sql"]
}
result=json.dumps(data)
print(result)
print(type(result))

#json.dump()
emp={
    "Emp_id":[1,2,3],
    "name":["sanju","ganesh","pavan"],
    "salary":[2500,4500,360],
    "skills":["java","python","sql"]
}
#print(result)
with open("emp.json","w")as file:
    json.dump(emp,file,indent=4)