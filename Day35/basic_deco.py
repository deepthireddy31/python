#basic decorator:
def main_decorator(func):
        def my_function():
            print("starting function")
            func("Arjun!")
        return my_function
@main_decorator
def welcome(name):
        print("welcome to the college",name)
welcome()

