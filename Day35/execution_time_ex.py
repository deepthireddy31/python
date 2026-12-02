#Create a decorator that prints "Function is running" before executing a function called calculate().
def my_decorator(func):
    def wrapper():
        print("function is running")
        func()
    return wrapper
    
@my_decorator
def calculate():
     for i in range(1,6):
         print(i)
calculate()

