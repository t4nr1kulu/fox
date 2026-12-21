import tkinter as tk

def main():
    root=tk.Tk()
    root.title("Label Styles")
    tk.Label(root, text="mIS203", font=("Comic Sans MS",28,"bold"),fg="navy").pack(pady=100)
    tk.Label(root, text="basic programing",font=("Comic Sans MS",14,"italic")).pack()
    tk.Label(root, text="white on dark green",bg="darkgreen",fg="black",padx=30,pady=5).pack(pady=10)
    tk.Label(root, text="line one\nLine two\nline three",justify="left").pack()
    tk.Label(
        root,
        text="Along sentence is wrapped automaticlly when it is wider than wraplength.",
        wraplength=200,
    ).pack(padx=20, pady=10)
    root.mainloop()


if __name__ == "__main__":
    main()