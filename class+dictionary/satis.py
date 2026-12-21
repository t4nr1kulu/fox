satislar = [
    {"tur": "Plak", "urun": "Rock LP", "adet": 1, "fiyat": 400, "durum": "tamam"},
    {"tur": "Poster", "urun": "Turne Posteri", "adet": 3, "fiyat": 100, "kupon": 50, "durum": "tamam"},
    {"tur": "Tişört", "urun": "Logo Tişört", "adet": 2, "fiyat": 200, "kupon": 50, "hediye_paketi": 20, "durum": "tamam"},
    {"tur": "Plak", "urun": "Metal LP", "adet": 2, "fiyat": 300, "durum": "iade"},
    {"tur": "Poster", "urun": "İmzalı Poster", "adet": 1, "fiyat": 200, "hediye_paketi": 50, "durum": "tamam"},
    {"tur": "Tişört", "urun": "Hoodie", "adet": 1, "fiyat": 500, "kupon": 100, "durum": "tamam"},
    {"tur": "Plak", "urun": "Klasik LP", "adet": 1, "fiyat": 300, "kupon": 50, "durum": "tamam"},
    {"tur": "Tişört", "urun": "Baskılı Tişört", "adet": 1, "fiyat": 150, "durum": "iptal"}
]


tur_ciro = {}
toplam_ciro = 0
en_buyuk = 0
en_buyuk_tur=""
for s in satislar:
    hediye_paketi= s.get("hediye_paketi",0)
    kupon = s.get("kupon",0)
    if s["durum"] =="tamam":
        toplam = (s["adet"]*s["fiyat"])+hediye_paketi-kupon
        toplam_ciro+=toplam
        tur = s["tur"]
        if tur in tur_ciro:
            tur_ciro[tur]+=toplam
        else:
            tur_ciro[tur]=toplam
        if tur_ciro[tur]>en_buyuk:
            en_buyuk = tur_ciro[tur]
            en_buyuk_tur = tur
            
print(tur_ciro)
print(toplam_ciro)
print(en_buyuk_tur,en_buyuk)