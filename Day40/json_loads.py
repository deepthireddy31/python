#json using loads
import json
data='{"name":"nithin","branch":"AIML"}'
details=json.loads(data) 
print(details)
print(type(details))

#json.load()
with open("emp.json","r")as file:
    emp=json.load(file)
print(emp)
print(emp["name"])
print(emp["salary"])

 