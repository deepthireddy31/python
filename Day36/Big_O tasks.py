#For each code snippet, identify its time complexity.
numbers=[10,20,30,40]
print(numbers[2])
#O(1)
#Identify the time complexity in terms of n, where n is the number of loop iterations
for i in range(10):
    print(i)
#O(n)

#Identify the time complexity.
for i in range(12):
    for j in range(12):
        print(i,j)
#O(n^2)