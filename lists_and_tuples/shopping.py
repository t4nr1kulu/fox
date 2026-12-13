icecekler = ["çay", "kahve", "çay", "çay", "su"]
sayac = {}

for i in icecekler:
    if i in icecekler:
        sayac[i] = sayac.get(i,0)+1

    else:
        sayac[i] = 1

print(sayac)


