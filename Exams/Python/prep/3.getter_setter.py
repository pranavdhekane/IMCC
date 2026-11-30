class Product:
    def __init__(self):
        self.__price = 0

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, price):
        if price < 0:
            print("invalid price")
            return
        self.__price = price

p = Product()
print(p.price)
p.price = 10
print(p.price)
p.price = -1
print(p.price)