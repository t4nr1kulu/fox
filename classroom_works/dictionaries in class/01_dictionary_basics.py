product= {
    "code": "P-101",
    "name":"Notebook",
    "price":75.0
}

print(product["name"])

product["stock"]=12

product["price"]=80.0
print(product)

ogrenci = {
    "ad":"Ayse",
    "numara":2026104,
    "bolum": "YBS",
    "ortalama": 3.45
}

ayarlar = {
    "tema":"koyu",
    "dil":"tr",
    "bildirim":True
}


not_listesi = [("matematik",85),("algoritma",92)]
notlar=dict(not_listesi)
print(notlar)



stok={
    "kalem":50,
    "defter":20
}

print(stok["kalem"])
print(stok.get("silgi"))
print(stok.get("silgi",0))
#print(stok["silgi"])


stok["silgi"]=35
stok["kalem"]=45
stok.update({"cetvel":10,"defter":25})

silinen_adet= stok.pop("cetvel")
guvenli_sil=stok.pop("olmayan",None)
del stok["dosya"]
son_eklenen=stok.popitem()
stok.clear()


