import tkinter as tk
#lambda:message.set("selected")
def main():
    root = tk.Tk()
    message = tk.StringVar(value="select the button")
    tk.Label(root,textvariable=message).pack(padx=20,pady=10 )
    tk.Button(root, text="Select",
              command=lambda:message.set("selected")).pack(pady=10)
    root.mainloop()
    
    def on_click():
        message.set("selected!!")
        
if __name__ == "__main__":
    main()