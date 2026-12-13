notlar = {
    "Ali": 85,
    "Ayşe": 90,
    "Mehmet": 70
}

arananlar = ["Ali", "Veli", "Ayşe", "Can"]

for isim in arananlar:
    sonuc = notlar.get(isim,"sınava girmedi")
    print(isim,sonuc)
