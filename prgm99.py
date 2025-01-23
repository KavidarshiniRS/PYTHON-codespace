#Plot a bar chart or line graph from a data frame using the integrated plotting feature of pandas.
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Create a sample DataFrame
data = {
    'Subjects': ['Math', 'Science', 'History', 'English', 'Art'],
    'Scores': [88, 92, 79, 85, 91]
}

df = pd.DataFrame(data)

# Plot a bar chart
df.plot(kind='bar', x='Subjects', y='Scores', color='skyblue', legend=False)
plt.title("Bar Chart of Student Scores")
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.show()

# Plot a line graph
df.plot(kind='line', x='Subjects', y='Scores', marker='o', color='green', legend=False)
plt.title("Line Graph of Student Scores")
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.show()
