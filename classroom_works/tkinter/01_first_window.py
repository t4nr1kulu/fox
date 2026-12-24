import tkinter as tk

def main():
    root = tk.Tk()
    root.title("MIS203 First Window")
    tk.Label(root, text="Hello, MIS203!",padx=2400000,pady=240).pack()
    root.mainloop()
    
if __name__ == "__main__":
    main()