import tkinter as tk

root=tk.Tk()
root.title("Durum paneli")
root.geometry("380x260")
root.resizable(False,True)
root.minsize(320,200)
root.configure(bg="gray20")
tk.Label(root,text="Kontrol paneli" ,font=("Arial",14,"bold"),fg="white",bg="navy",padx=20,pady=20).pack(fill="x")
card= tk.Frame(root, bg="white", padx=20, pady=15, relief="raised", borderwidth=5)
card.pack(fill="x")

tk.Label(card,text="Başlık",bg="white").pack(fill="x")
mesaj=tk.StringVar(value = "Durum bekjliyor")
tk.Label(root,textvariable=mesaj).pack(padx=50,pady=20)
tk.Button(root, text = "Başlat", command = lambda:mesaj.set("Durum:Çalışıyor")).pack(side=tk.LEFT,padx=50)
tk.Button(root,text="durdur",command=lambda:mesaj.set("Durum:Durduruldu")).pack(side=tk.RIGHT,padx=50)
root.mainloop()