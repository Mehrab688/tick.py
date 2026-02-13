from tkinter import*
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("Alert","Stop! Virus Found")
    
button = Button(root,text="Scan for virus",command=msg)
button.place(x=40,y=80)
    
root.mainloop()










import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.geometry("300x200")
root.title("AskQuestion Demo")

def confirm_action():
    result = messagebox.askquestion("Question Box","Do you want to comtiue?")

    if result == "yes":
        print("User chose YES")
    else:
        print("User chose NO")


btn = tk.Button(root,text="Show Question",command=confirm_action)
btn.pack(pady=50)

root.mainloop()



































