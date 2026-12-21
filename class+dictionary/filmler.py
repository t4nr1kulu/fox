kitaplar = {
    "B-1": {"ad": "Dune", "tur": "Bilim Kurgu", "fiyat": 200, "stok": 3},
    "B-2": {"ad": "Simyacı", "tur": "Roman", "fiyat": 100, "stok": 0},
    "B-3": {"ad": "Vakıf", "tur": "Bilim Kurgu", "fiyat": 250, "stok": 2},
    "B-4": {"ad": "Sefiller", "tur": "Roman", "fiyat": 150, "stok": 4},
}

kitaplar["B-2"]["stok"]+=2
bk_stok=0
rekor_fiyat = 0
rekor_kitap = ""
for code,books in kitaplar.items():
    tur = books["tur"]
    fiyat = books["fiyat"]
    stok = books["stok"]
    toplam = fiyat*stok
    if tur == "Bilim Kurgu":
        bk_stok +=stok
    print(f"{books["ad"]} - {toplam}")
    if fiyat > rekor_fiyat:
        rekor_fiyat = fiyat
        rekor_kitap = books["ad"]
    else:
        continue
print(rekor_fiyat,rekor_kitap)
print("Bilim kurgu",bk_stok)