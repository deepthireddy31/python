#std marks copy system 
import copy
std1={
    "name":'rahul',
    "marks":[80,90,85]
    }
#shallow copy
std1_scopy=copy.copy(std1)
#deepcopy 
std1_dcopy=copy.deepcopy(std1)
std1_scopy["marks"][0]=(95)
std1_dcopy["marks"][1]=(70)
print("original:",std1)
print("shallow:",std1_scopy)
print("deepcopy:",std1_dcopy)