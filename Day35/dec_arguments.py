#Decorator with arguments
def multiply_function(func): #function
    def wrapper(*args):
        print("function started")
        result=func(*args)
        return result
    return wrapper
@multiply_function
def multiply(a,b): #function
    return a*b
print(multiply(5,34))
    
