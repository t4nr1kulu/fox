siparisler = {
    "S-101": {"urun": "Kablo", "fiyat": 150, "adet": 2},
    "S-102": {"urun": "Tuner", "fiyat": 300, "adet": 1, "indirim": 50},
    "S-103": {"urun": "Stand", "fiyat": 600, "adet": 1},
    "S-104": {"urun": "Askı", "fiyat": 200, "adet": 2, "indirim": 40},
}


siparisler["S-103"]["adet"]+=1
net=float("inf")
net_sozluk=[]
net_tutar_name=""
for code,name in siparisler.items():
    urun = name["urun"]
    fiyat=name["fiyat"]
    adet = name["adet"]
    indirim = name.get("indirim",0)
    net_tutar=(fiyat*adet)-indirim
    print(f"{code} ({urun} - {net_tutar})")
    if net_tutar<350:
        net_sozluk.append(code)
    if net_tutar<net:
        net = net_tutar
        net_tutar_name = code
print(f"350 altı sioarişler{net_sozluk}")
print(f"en duşuk sipariş: {net_tutar_name} - {net}")

