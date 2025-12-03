from tkinter import Tk, Button
from tkinter import messagebox

root = Tk()
root.title("Virus Scanner")
root.geometry("200x200")

def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found.")

btn = Button(root, text = "Scan For Virus", command = msg)
btn.place(x = 40, y = 80)


root.mainloop()