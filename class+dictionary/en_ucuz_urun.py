menu = {
    "M-1": {"ad": "Türk Kahvesi", "tur": "Sıcak", "fiyat": 70, "stok": 10},
    "M-2": {"ad": "Limonata", "tur": "Soğuk", "fiyat": 90, "stok": 4},
    "M-3": {"ad": "Çay", "tur": "Sıcak", "fiyat": 30, "stok": 20},
    "M-4": {"ad": "Soğuk Kahve", "tur": "Soğuk", "fiyat": 120, "stok": 5},
}

menu["M-2"]["stok"]+=2
s_stok= 0
en_kucuk = float("inf")
en_buyuk_n=""
for code,name in menu.items():
    tur = name["tur"]
    fiyat = name["fiyat"]
    stok = name["stok"]
    toplam = fiyat * stok
    print(toplam,name["ad"])
    if tur == "Soğuk":
        s_stok += stok
    if fiyat<en_kucuk:
        en_kucuk=fiyat
        en_buyuk_n =name["ad"]
        
        
print(f"soğuık toplam {s_stok}")
print(f"en ucuz urun {en_buyuk_n}-{en_kucuk}")
