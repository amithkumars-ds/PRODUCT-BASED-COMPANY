import threading
import time
import statistics


def calculate():
    total = 0
    for i in range(20_000_000):
        total += i
    return total


sequential_times = []
threaded_times = []

for _ in range(5):
    start = time.perf_counter()
    calculate()
    calculate()
    sequential_times.append(time.perf_counter() - start)

    start = time.perf_counter()

    t1 = threading.Thread(target=calculate)
    t2 = threading.Thread(target=calculate)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    threaded_times.append(time.perf_counter() - start)

print("Sequential average:", statistics.mean(sequential_times))
print("Threaded average:", statistics.mean(threaded_times))
