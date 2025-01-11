#87.	Create a GUI program using tkinter with a button that displays "Hello, World!" when clicked.
import tkinter as tk

def show_message():
    tk.Label(root, text="Hello, World!").pack()

# Create the main application window
root = tk.Tk()
root.title("Hello, World!")

# Add a button
tk.Button(root, text="Click Me", command=show_message).pack(pady=20)

# Run the application
root.mainloop()




