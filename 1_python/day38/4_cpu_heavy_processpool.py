import time
from concurrent.futures import ProcessPoolExecutor 

def calculate_squares(n):
    total = 0

    for i in range(n):
        total += i**2

    print(f"Total: {total}")


if __name__ == "__main__":
    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = [
                executor.submit(calculate_squares, 20_000_000)
                for i in range(4)
                ]

    print(f"Execution Time: {time.perf_counter() - start:.5f} seconds")
