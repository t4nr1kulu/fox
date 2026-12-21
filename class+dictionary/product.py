products = [
    {"code": "P-101", "name": "Notebook", "price": 75.0, "stock": 12},
    {"code": "P-102", "name": "Pen", "price": 12.5, "stock": 40},
    {"code": "P-103", "name": "Eraser", "price": 8.0}  # dikkat: "stock" yok!
]

product2= [{"code":"P-104","name":"Marker","price":25.0,"stock":15}]

products.extend(product2)
fiyatlar={}
toplam_stok=0

for product in products:
    code = product["code"]
    name = product["name"]
    stock=product.get("stock",0)
    price = product["price"]
    toplam_stok = stock
    print(f"code={code}|stock={stock}|name={name}")
    fiyatlar[code]=price
print(fiyatlar)

