#87.	Create a GUI program using tkinter with a button that displays "Hello, World!" when clicked.
import tkinter as tk

def show_message():
    tk.Label(root, text="Hello, World!").pack()
root = tk.Tk()
root.title("Hello, World!")
tk.Button(root, text="Click Me", command=show_message).pack(pady=20)
root.mainloop()




