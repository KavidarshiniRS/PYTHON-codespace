#81.	Write a program to create a 3x3 matrix using numpy and calculate its transpose.
import numpy as np
mat=np.matrix([[1,2,3],[4,5,6]])
trans_mat=mat.transpose()
print("Original Matrix:")
print(mat)
print("Transposed Matrix:")
print(trans_mat)