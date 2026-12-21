depo = {
    "E-101": {"ad": "Kulaklık", "kategori": "Ses", "fiyat": 600, "stok": 3},
    "E-102": {"ad": "Mikrofon", "kategori": "Ses", "fiyat": 1000, "stok": 2, "indirim": 100},
    "E-103": {"ad": "Klavye", "kategori": "Çevre", "fiyat": 800, "stok": 0},
    "E-104": {"ad": "Mouse", "kategori": "Çevre", "fiyat": 500, "stok": 4, "indirim": 50},
    "E-105": {"ad": "Monitör", "kategori": "Görüntü", "fiyat": 3000, "stok": 1},
    "E-106": {"ad": "Hoparlör", "kategori": "Ses", "fiyat": 400, "stok": 0},
}


depo["E-101"]["stok"]-=1
depo["E-103"]["stok"]+=2
depo["E-105"]["indirim"]=200

kategori_deger = {}
toplam_deger = 0
tukenenler = []
en_buyuk = 0 
en_buyuk_kat = ""

for kod,urun in depo.items():
    fiyat = urun["fiyat"]
    stok = urun["stok"]
    kat = urun["kategori"]
    indirim = urun.get("indirim",0)
    if stok > 0:
        toplam = (fiyat-indirim)*stok
        toplam_deger+=toplam
        if kat in kategori_deger:
            kategori_deger[kat] += toplam
        else:
            kategori_deger[kat]=toplam
        if kategori_deger[kat]>en_buyuk:
            en_buyuk = kategori_deger[kat]
            en_buyuk_kat = kat
    else:
        tukenenler.append(kod)
        