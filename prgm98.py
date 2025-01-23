#Create a histogram using matplotlib to show the ditribution of test scores of students.
import matplotlib.pyplot as plt
import numpy as np

# Example test scores of students
test_scores = [88, 92, 79, 85, 90, 94, 78, 85, 82, 95, 
               87, 91, 76, 88, 84, 92, 89, 78, 93, 80, 
               77, 86, 91, 90, 79, 83, 89, 81, 94, 95]

# Create a histogram
plt.hist(test_scores, bins=10, edgecolor='black', alpha=0.7)

# Add title and labels
plt.title("Distribution of Test Scores")
plt.xlabel("Test Scores")
plt.ylabel("Number of Students")

# Show the plot
plt.show()
