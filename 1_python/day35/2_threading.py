"""
You have a Python application that needs to download data from 10 different APIs. 
Each API takes 2 seconds to respond.

Question: Why might sequential execution be inefficient here?

A thread is an execution path inside a process.
A process is an instance of a running program.

Think of a Python process as a restaurant:
- Process = restaurant.
- Threads = workers.
- Tasks = orders.
"""
import threading
import time


def calculate():
    total = 0
    for i in range(20_000_000):
        total += i
    return total


start = time.perf_counter()
calculate()
calculate()
print("Sequential:", time.perf_counter() - start)


start = time.perf_counter()

t1 = threading.Thread(target=calculate)
t2 = threading.Thread(target=calculate)

t1.start()
t2.start()

t1.join()
t2.join()

print("Threaded:", time.perf_counter() - start)

