orders = [
    {"id": 101, "customer": "Ali", "item": "Kulaklık", "price": 500.0, "discount": 50.0},
    {"id": 102, "customer": "Zeynep", "item": "Mouse", "price": 300.0},  # discount yok
    {"id": 103, "customer": "Ali", "item": "Klavye", "price": 700.0, "discount": 100.0},
    {"id": 104, "customer": "Mert", "item": "Kablo", "price": 150.0}  # discount yok
]


orders.append({"id":105,"customer":"Zeynep","item":"Mousepad","price":200.0,"discount":20.0})

harcama = {}
toplam_ciro=0
for order in orders:
    if order["id"] == 104:
        order["price"] = 180
        break

for order in orders:
    discount=order.get("discount",0)
    net = order["price"]-discount

    toplam_ciro += net

    if net >= 300:
        print(f"{order['id']} - {order['customer']} ({order['item']}): {net} TL")

    musteri = order["customer"]
    harcama[musteri] = harcama.get(musteri, 0) + net

print(f"Toplam ciro: {toplam_ciro}")
print(harcama)



print(orders)