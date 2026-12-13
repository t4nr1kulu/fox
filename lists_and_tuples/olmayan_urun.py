menu = {
    "çay": 20,
    "kahve": 70,
    "tost": 90
}

siparis = [("çay", 2), ("kola", 1), ("ahmet", 1)]
toplam = 0

for urun, adet in siparis:
    if urun in menu:
        total = menu[urun]*adet
        toplam+= total
    else:
        print("elimizde yok",(urun,adet))

print(toplam)
    