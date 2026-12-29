#deep copy 
import copy
x=[[10,20],[30,40]]
y=copy.deepcopy(x)
y[0].append(100)
print(x)
print(y)
