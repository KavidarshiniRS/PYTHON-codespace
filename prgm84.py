#84.	Write a program to create a 2D array and calculate the sum of its rows and columns.
import numpy as np

# Create a 2D array (you can customize the size and values)
rows, cols = 4, 5  # Dimensions of the array
array = np.random.randint(1, 10, size=(rows, cols))  # Random integers between 1 and 9
print("2D Array:")
print(array)

# Calculate the sum of each row
row_sums = np.sum(array, axis=1)
print("\nSum of rows:")
for i, row_sum in enumerate(row_sums):
    print(f"Row {i + 1}: {row_sum}")

# Calculate the sum of each column
col_sums = np.sum(array, axis=0)
print("\nSum of columns:")
for j, col_sum in enumerate(col_sums):
    print(f"Column {j + 1}: {col_sum}")
