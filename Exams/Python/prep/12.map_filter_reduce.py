from functools import reduce 

marks = [35, 50, 72, 28, 90, 40]
marks = list(filter(lambda x : x >= 40, marks))
print(marks)
marks = list(map(lambda x: x + 5, marks))
print(marks)
print(reduce(lambda x, y : x + y, marks))