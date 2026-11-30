class Car:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price 

    def show_details(self):
        print("Brand : ", self.brand)
        print("Price : ", self.price)

car_1 = Car("toyota", 12343434343)
car_2 = Car("koneigsegg", 232323567)
car_1.show_details()
car_2.show_details()