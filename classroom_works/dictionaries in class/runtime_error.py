puanlar_dict= {"A":40,"C":30,"B":85}

puanlar_list=[40,30,85]

#for deger,puan in puanlar_dict.items():
#    if puan < 50:
#        del puanlar_dict[deger]
#
#
#print(puanlar_dict)

#for p in puanlar_list:
#    if p <50:
#        puanlar_list.remove(p)
#    
#print(puanlar_list)

for k in list(puanlar_dict.keys()):
    if puanlar_dict[k]<50:
        del puanlar_dict[k]

print(puanlar_dict)