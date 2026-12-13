satislar = {
    "Latte": 4,
    "Çay": 10,
    "Tost": 2
}

toplam_satislar=0

toplam_satislar = sum(satislar.values())

for isim,sat in satislar.items():
    if sat>3:
        print(isim,sat)
print(toplam_satislar)