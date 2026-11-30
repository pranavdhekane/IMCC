import threading
import time 

lock = threading.Lock()
balance = 1000

def deposit(amount):
    global balance
    time.sleep(1)
    lock.acquire()
    balance += amount
    lock.release()

t1 = threading.Thread(target=deposit, args=(500,))
t2 = threading.Thread(target=deposit, args=(300,))

t1.start()
t2.start()

t1.join()
t2.join()

print("final balance: ", balance)