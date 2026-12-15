#Create a recursive function to print numbers from 1 to 10.
def numbers(num):
    if num<=10: #base case
        print(num)
        numbers(num+1)
numbers(1)

#Create a recursive function to calculate the factorial of a number.
def factorial(fact):
    if fact==0 or fact==1:
        return 1
    else:
         return fact * factorial(fact-1)
print(f"factorial is :{factorial(6)}")  

#Sum of numbers
def numbers(n):
    if n==0:
        return 0
    return n+ numbers(n-1)
print(numbers(90))

#Create a recursive function to reverse a string.
def reverse(course):
    if len(course)<=1:
        return course
    return course[-1]+reverse(course[:-1])
course="python"
print(reverse(course))

#Create a recursive function to calculate the nth Fibonacci number.
def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(6))



