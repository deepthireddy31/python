#coding challenge:std_marks_matrix
import numpy as np
marks=np.array([78,85,92,67,88,95])
print("Array:",marks)
matrix=marks.reshape(2,3)
print("2:3 reshape:\n",matrix)
#accesing a matrix element
print("first_row first col element:",matrix[0,0])#[row_index,col_index]
print("first row:",matrix[0])#first row
print("first two columns:",matrix[ :, :2])#first two columns