import tkinter as tk

def main():
    student={
        "name":"Ayse yılmaz",
        "id":"2024001",
        "department":"mıs",
        "year":2
    }
    
    root = tk.Tk()
    root.title("Student Card")
    root.resizable(False,False)
    
    card = tk.Frame(root,bg="white",padx=20,pady=15,relief="raised",borderwidth=15)
    card.pack(padx=10, pady=10)
    tk.Label(card, text="Student Card",
             bg="white",fg="darkred",font=("Arial",14,"bold")).pack()
    
    for key ,value in student.items():
        tk.Label(card,
                 text=f"{key}:{value}",
                 bg="white",
                 fg="black",
                 anchor = "w").pack(fill="x")
    root.mainloop()
    
    
    
if __name__ == "__main__":
    main()