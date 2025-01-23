#Generate a pie chart to display the percentage distribution of grades(A,B,C,D) in a class.
import matplotlib.pyplot as plt

# Data for the grades distribution
grades = ['A', 'B', 'C', 'D']
distribution = [40, 30, 20, 10]  # Example percentages for each grade

# Create the pie chart
plt.pie(distribution, labels=grades, autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])

# Add a title
plt.title("Grade Distribution in Class")

# Show the plot
plt.show()
