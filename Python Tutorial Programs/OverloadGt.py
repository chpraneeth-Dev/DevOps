class Book:
    def	_init__ (self):
        title = ""
        publisher = ""
        price = 0
    def set(self, title, publisher, price):
        self.title = title
        self.publisher = publisher
        self.price = price
    def display(self):
        print("TITLE : ", self.title)
        print("PUBLISHER : ", self.publisher)
        print("PRICE : ", self.price)
    def __gt__ (self, B):
        if self.price > B.price:
            return True
        else:
            return False
B1 = Book()
B1.set("OOP with C++", "Oxford University", 560)

B2 = Book()
B2.set("Python Programming", "Oxford University", 1560)

if B1 > B2:
    print("B1 book has more knowledge..")
    B1.display()
else:
    print("B2 book has more knowledge..")
    B2.display()
