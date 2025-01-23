#Plot a sine and cosine wave on the same graph with proper legends and labels.
import matplotlib.pyplot as plt
import numpy as np

# Generate x values from 0 to 2*pi
x = np.linspace(0, 2 * np.pi, 100)

# Compute sine and cosine values for x
y_sin = np.sin(x)
y_cos = np.cos(x)

# Create the plot
plt.plot(x, y_sin, label="Sine", color='b')  # Sine wave in blue
plt.plot(x, y_cos, label="Cosine", color='r')  # Cosine wave in red

# Add title and labels
plt.title("Sine and Cosine Waves")
plt.xlabel("x (radians)")
plt.ylabel("y")

# Add a legend to differentiate between the two waves
plt.legend()

# Display the plot
plt.show()
