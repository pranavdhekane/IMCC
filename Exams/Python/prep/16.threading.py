import threading
import time

def square(n):
    time.sleep(1)
    print("Sqaure: ", n*n)

def cube(n):
    time.sleep(2)
    print("cube: ", n**3)

t1 = threading.Thread(target=cube, args=(5,))
t2 = threading.Thread(target=square, args=(5,))

t1.start()
t2.start()
t1.join()
t2.join()
print("calculation done")