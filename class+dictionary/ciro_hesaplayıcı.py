siparisler = [
    {"kategori": "Aksesuar", "urun": "Kablo", "adet": 2, "fiyat": 100, "durum": "tamam"},
    {"kategori": "Giyim", "urun": "Tişört", "adet": 1, "fiyat": 300, "indirim": 50, "durum": "tamam"},
    {"kategori": "Aksesuar", "urun": "Kılıf", "adet": 1, "fiyat": 200, "indirim": 20, "durum": "tamam"},
    {"kategori": "Giyim", "urun": "Şapka", "adet": 2, "fiyat": 150, "durum": "iptal"},
    {"kategori": "Kitap", "urun": "Roman", "adet": 3, "fiyat": 100, "indirim": 30, "durum": "tamam"},
    {"kategori": "Giyim", "urun": "Çorap", "adet": 2, "fiyat": 50, "durum": "tamam"},
    {"kategori": "Aksesuar", "urun": "Askı", "adet": 1, "fiyat": 150, "durum": "iptal"}
]

kategori_ciro ={}
toplam_ciro =0
en_buyuk = 0
en_buyuk_kat = ""
for siparis in siparisler:
    indirim = siparis.get("indirim",0)
    if siparis["durum"]=="tamam":
        toplam = (siparis["adet"]*siparis["fiyat"]-indirim)
        kat = siparis["kategori"]
        toplam_ciro += toplam
        if kat in kategori_ciro:
            kategori_ciro[kat] = kategori_ciro[kat] + toplam
        else:
            kategori_ciro[kat]=toplam
        if kategori_ciro[kat]>en_buyuk:
            en_buyuk = kategori_ciro[kat]
            en_buyuk_kat = kat


print(kategori_ciro)
print(toplam_ciro)
print(f"{en_buyuk_kat} - {en_buyuk}")