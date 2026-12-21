kamp = {
    "K-201": {"ad": "Çadır", "kategori": "Barınma", "fiyat": 1500, "stok": 2},
    "K-202": {"ad": "Uyku Tulumu", "kategori": "Barınma", "fiyat": 800, "stok": 0, "indirim": 100},
    "K-203": {"ad": "Kamp Ocağı", "kategori": "Mutfak", "fiyat": 500, "stok": 3, "indirim": 50},
    "K-204": {"ad": "Termos", "kategori": "Mutfak", "fiyat": 400, "stok": 5},
    "K-205": {"ad": "Kafa Lambası", "kategori": "Aydınlatma", "fiyat": 300, "stok": 0},
    "K-206": {"ad": "Fener", "kategori": "Aydınlatma", "fiyat": 800, "stok": 5, "indirim": 100},
}


kamp["K-201"]["stok"] -= 1
kamp["K-202"]["stok"]+=3
kamp["K-204"]["indirim"] = 50
kamp["K-206"]["fiyat"] += 100

kategori_ciro ={}
toplam_ciro =0
tukenenler = []
en_buyuk = 0
en_buyuk_kat = ""

for kod,urun in kamp.items():
    kat = urun["kategori"]
    fiyat = urun["fiyat"]
    stok = urun["stok"]
    indirim = urun.get("indirim",0)
    if stok>0:
        toplam=(fiyat-indirim)*stok
        toplam_ciro+=toplam
        if kat in kamp:
            kategori_ciro += toplam
        else:
            kategori_ciro[kat]=toplam
        if kategori_ciro[kat]>en_buyuk:
            en_buyuk = kategori_ciro[kat]
            en_buyuk_kat = kat

    else:
        tukenenler.append(kod)
