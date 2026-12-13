turlar = [
    ("Ali", 10),
    ("Veli", 25),
    ("Ali", 15),
    ("Ayşe", 30),
    ("Veli", 5)
]

toplam_puan = {}

for isim, puan in turlar:
    toplam_puan[isim] = toplam_puan.get(isim,0)+puan

print(toplam_puan)