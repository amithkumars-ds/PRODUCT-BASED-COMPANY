"""
In standard GIL-enabled CPython, the Global Interpreter Lock (GIL) 
generally allows only one thread at a time to execute Python bytecode within a process.

So even if you create four threads for four CPU-heavy calculations, 
they generally won't execute Python bytecode in parallel.

That's where multiprocessing helps.
"""

import time

def calculate_squares(n):
    total = 0

    for i in range(n):
        total += i**2

    print(f"Total: {total}")


if __name__ == "__main__":
    start = time.perf_counter()

    calculate_squares(20_000_000)
    calculate_squares(20_000_000)
    calculate_squares(20_000_000)
    calculate_squares(20_000_000)

    print(f"Execution Time: {time.perf_counter() - start:.5f} seconds")
