depo = {
    "çay": {"fiyat": 20, "stok": 10},
    "kahve": {"fiyat": 70, "stok": 3},
    "tost": {"fiyat": 90, "stok": 2}
}

siparisler = [
    ("çay", 3),
    ("kahve", 2),
    ("tost", 5),    # Stok yetmiyor!
    ("çay", 2),
    ("kola", 1)     # Menüde yok!
]

ciro = {}

for urun,sat in siparisler:
    if urun not in depo:
        print(f"{urun} menude yok")
    if urun in depo and sat > depo[urun]["stok"]:
        print(f"{urun} içinm yeterli stok yok")
    if urun in depo and sat <= depo[urun]["stok"]:
        depo[urun]["stok"] -= sat
        kazanc=depo[urun]["fiyat"]*sat
        ciro[urun]= ciro.get(urun, 0)+kazanc

print(ciro)