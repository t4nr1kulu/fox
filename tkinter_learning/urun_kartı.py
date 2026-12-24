import tkinter as tk

urun = {
    "ad": "Mekanik Klavye",
    "fiyat": "1450 TL",
    "stok": 3,
}

root = tk.Tk()
root.title("URUN KARTI")
root.geometry("500x500")
root.resizable(False,False)
cart = tk.Frame(root,bg="white",relief="raised",borderwidth=3)
cart.pack(padx=10,pady=10,fill="x")
tk.Label(cart,text="Urun bilgisi",font=("ariel",14,"bold"),fg="darkred",bg="white").pack(fill="x")
for key,value in urun.items():
    tk.Label(cart,
             text=f"{key}:{value}",
             anchor = "w"
             ).pack(fill="x")
mesaj = tk.StringVar(value=urun["stok"])
tk.Label(root,textvariable=mesaj,).pack(pady=10)
button= tk.Button(root,text="1 Adet Sat" ,command=lambda:(
    urun.update({"stok":urun["stok"]-1})if urun["stok"] >0 else None,
    mesaj.set(urun["stok"])
)).pack()

root.mainloop()


