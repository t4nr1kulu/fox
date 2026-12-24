import tkinter as tk

#create main window
root = tk.Tk()

#set title 
root.title("My first")

#set window size
root.geometry("300x200")
label = tk.Label(root,text="hello tkinter")
label.place(x=110,y=40)
button = tk.Button(root,text="Clicl me", command = lambda: label.config(text="you clicked the button"))
button.place(x=110,y=80)


#starting this
root.mainloop()