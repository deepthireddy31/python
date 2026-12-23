#Task 5 – Method overriding
class Employee():
    def work(self):
        pass
class Developer(Employee):
    def work(self):
        print("Developer writes code")
class DataAnalyst(Employee):
    def work(self):
        print("Data Analyst analyzes data")
d1=Developer()
da1=DataAnalyst()
d1.work()
da1.work() 