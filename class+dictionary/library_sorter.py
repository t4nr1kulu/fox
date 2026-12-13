class book:
    def __init__(self,code,title,stock):
        self.code = code
        self.title = title
        self.stock = stock

    def borrow(self):
        if self.stock>0:
            self.stock -= 1
            return True
        else:
            return False

    def __str__(self):
        return f"{self.code} - {self.title}({self.stock})"


library = {
    "B01" : book("B01","dune",3),
    "B02" : book("B02","For whom the bells tolls",7)
}

book1 = library["B01"]
book1.borrow()
print(book1)