#Create a decorator that calls a function and returns its result.
def square(func):
    def wrapper(*args):
        print("square of a number:")
        result=func(*args)
        return result
    return wrapper
@square
def my_function(n):
    return n*n
print(my_function(26))
