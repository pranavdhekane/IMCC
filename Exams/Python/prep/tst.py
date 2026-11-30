# import sys
# for i in sys.path:
#     print(i)


##################################################


import math
import threading
import inspect

# 1. List everything inside a module
print("--- dir(math) ---")
print(dir(math))

# 2. Print full documentation of a specific function
print("\n--- help(math.ceil) ---")
help(math.ceil)

# 3. Print just the short description (__doc__)
print("\n--- math.sqrt.__doc__ ---")
print(math.sqrt.__doc__)

# 4. Print exact parameters of a function or class
print("\n--- inspect.signature(threading.Thread) ---")
print(inspect.signature(threading.Thread))