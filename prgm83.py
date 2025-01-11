#83.	Generate a 1D array of 10 random numbers and calculate their mean, median, and standard deviation.
import numpy as np

x = np.random.randint(0, 10, size=10)
print("Array:", x)

mean = np.mean(x)
print("Mean:", mean)

med = np.median(x)
print("Median:", med)

std = np.std(x)
print("Standard deviation:", std)
