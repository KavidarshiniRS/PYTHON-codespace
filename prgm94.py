#Create a bar chart using matplotlib to represent the scales of a company over 5 years.
import matplotlib.pyplot as plt

# Data
years = [2020, 2021, 2022, 2023, 2024]
revenue = [50, 70, 90, 110, 130]

# Create the bar chart
plt.figure(figsize=(10,6))
plt.bar(years, revenue, color='skyblue')

# Add title and labels
plt.title('Company Revenue Over 5 Years', fontsize=16)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Revenue (in millions)', fontsize=12)

# Show the plot
plt.show()
