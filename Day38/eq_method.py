#using __eq__()
class employee():
    def __init__(self,employee_id,name):
        self.employee_id=employee_id
        self.name=name
    def __eq__(self, other):
        return self.employee_id==other.employee_id
e1=employee(1,"ardarsh")
e2=employee(2,"mohan")
e3=employee(1,"tanvi")
print(e1==e2)
print(e1==e3)