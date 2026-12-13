menu = {
    "çay": 20,
    "kahve": 70,
    "tost": 90
}

siparis = [("çay", 2), ("tost", 1), ("kahve", 3)]
toplam = 0

for urun,adet in siparis:
    a=menu[urun]*adet
    toplam+=a

print(toplam)