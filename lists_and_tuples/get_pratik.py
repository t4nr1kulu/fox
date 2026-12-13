fiyatlar = {
    "elma": 30,
    "armut": 40,
    "muz": 60
}

sepet = ["elma", "muz", "kivi", "elma", "çilek"]
toplam_tutar = 0
adetler = {}


for meyve in sepet:
    toplam_tutar += fiyatlar.get(meyve,0)
    meyve = adetler.get(meyve, 0) +1

print(toplam_tutar, meyve )