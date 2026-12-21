import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Window settings")
    root.geometry("400x250")
    root.minsize(300, 150)
    root.resizable(True,False)
    root.configure(bg="darkred")
    tk.Label(root, text="Try resizing window",bg="green",padx=30,pady=30).pack(pady=20)
    tk.Label(root, text="İç boşluk",bg="gold",padx=30,pady=15).pack()
    tk.Label(root, text="Dış boşluk",bg="skyblue").pack(padx=10, pady=15)
    root.mainloop()
    
if __name__=="__main__":
    main()