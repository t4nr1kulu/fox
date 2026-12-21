import tkinter as tk

def main():
    root=tk.Tk()
    root.title("Pack Layout")
    root.geometry("400x300")
    tk.Label(root, text="TOP(FİLL X)", bg="tomato",pady=5).pack(side="top",fill="x")
    tk.Label(root, text= "bottom",bg = "gold").pack(side="bottom",fill="x")
    tk.Label(root, text="left (fill y)",bg="lightblue",padx=50).pack(side="left",fill="y")
    tk.Label(root, text="right",bg="plum").pack(side="right",fill="y")
    tk.Label(root, text="file the rest",bg="lightgreen").pack(fill="both",expand=True)
    root.mainloop()
    
if __name__ == "__main__":
    main()