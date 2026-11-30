from math import *
from random import *
from datetime import datetime, timedelta 

print(randint(3, 6))
print(factorial(5))
print(datetime.today())
print((datetime.today() + timedelta(days = 7)).date())

l = [1, 2, 3, 4, 5]
print(choice(l))
shuffle(l)
print(l)
print(random())