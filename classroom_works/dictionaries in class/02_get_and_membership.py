#stock ={
#    "P-101":12,
#    "P-102":0
#}
#
#code = input("Product code: ").strip().upper()
#
#if code in stock:
#    print("Stock", stock[code])
#else:
#    print("Unknown code")
#    
    
    
ders_kredileri = {
    "YBS101":4,
    "YBS102":3,
    "YBS103":5
}

for kod in ders_kredileri:
    print(kod)

for kredi in ders_kredileri.values():
    print(kredi)

for kod,kredi in ders_kredileri.items():
    print(f"{kod} dersin kredisi {kredi}")
    
    
anahtarlar= ders_kredileri.keys()
ders_kredileri["YBS401"] = 4
print(anahtarlar)
    