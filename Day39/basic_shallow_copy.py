#basic copy module ex
a=[10,20,30]
b=a
b.append(40)
print(a)
print(b)

#shallow copy
import copy
a=[5,10,15,20,25]
b=copy.copy(a)
b.append(30)
print(a)
print(b)

#shallow copy with nested lists
a=[[10,20],[30,40]]
b=copy.copy(a)
b[0].append(50)
print(a)
print(b)