# Import necessary libraries
from tkinter import *
from tkinter import messagebox

# Setup Tkinter window
root = Tk()
root.geometry("200x200")

# Function for displaying Warning message
# This will be called once the button is clicked
# messageox.showwarning("Window name", "Text to displayed")
def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found.")

# Adding Button Widget to Window
button = Button(root, text="Scan for virus", command=msg)
button.place(x=40,y=40)

# Entering main event loop
root.mainloop()