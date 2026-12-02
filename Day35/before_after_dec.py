#Create a decorator that prints:Before and after
def my_decorator(func):
    def my_function():
        print("Before execution")
        func("python")
        print("after execution")
    return my_function
@my_decorator
def greet(course):
    print("Hello",course)
greet()
