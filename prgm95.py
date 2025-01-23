#Write a program to plot a scatter plot using random data points.
import matplotlib.pyplot as plt
import numpy as np

# Generate random data points
x = np.random.rand(50)  # 50 random numbers for x-axis
y = np.random.rand(50)  # 50 random numbers for y-axis

# Create the scatter plot
plt.scatter(x, y)

# Add title and labels
plt.title("Random Data Points Scatter Plot")
plt.xlabel("X values")
plt.ylabel("Y values")

# Show the plot
plt.show()
