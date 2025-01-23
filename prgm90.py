#Create GUI with a menu bar that includes options like "File","Edit", and "Help"
import tkinter as tk
from tkinter import Menu

def new_file():
    print("New File")

def open_file():
    print("Open File")

def save_file():
    print("Save File")

def cut_text():
    print("Cut Text")

def copy_text():
    print("Copy Text")

def paste_text():
    print("Paste Text")

def about():
    print("About this application")

parent = tk.Tk()
parent.title("Tkinter Application")

# Create a menu bar
menu_bar = Menu(parent)
parent.config(menu=menu_bar)

# Create File menu and submenu items
file_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=parent.quit)

# Create Edit menu and submenu items
edit_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Edit", menu=edit_menu)
edit_menu.add_command(label="Cut", command=cut_text)
edit_menu.add_command(label="Copy", command=copy_text)
edit_menu.add_command(label="Paste", command=paste_text)
# Create Help menu and submenu items
help_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Help", menu=help_menu)
help_menu.add_command(label="About", command=about)
parent.mainloop()
