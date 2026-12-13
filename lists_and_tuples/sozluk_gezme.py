stok = {
    "çay": 50,
    "kahve": 0,
    "tost": 12
}

for urun,adet in stok.items():
    if adet > 0:
        print(f"{urun}:{adet} adet var")
    else:
        print(f"{urun}: tukendi")