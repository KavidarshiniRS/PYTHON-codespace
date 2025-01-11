#85.	Solve a system of linear equations using numpy.linalg functions
import numpy as np

# Coefficient matrix (A)
A = np.array([[2, 1, -1],
              [-3, -1, 2],
              [-2, 1, 2]])

# Constant terms (B)
B = np.array([8, -11, -3])

# Solve the system of equations
solution = np.linalg.solve(A, B)

# Print the solution
print("Solution:")
print(f"x = {solution[0]:.2f}, y = {solution[1]:.2f}, z = {solution[2]:.2f}")
