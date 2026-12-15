import time
from functools import wraps
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def calculate_squares(n):
    total = 0

    for i in range(n):
        total += i**2

    print(f"Total: {total}")

def measure_exec_time(func):
    @wraps(func)
    def wrapper():
        start = time.perf_counter()
        func()
        print(f"Execution time: {time.perf_counter() - start:.2f} seconds")
    return wrapper

@measure_exec_time
def sequential_execution():
    calculate_squares(20_000_000)
    calculate_squares(20_000_000)
    calculate_squares(20_000_000)
    calculate_squares(20_000_000)

    return None

@measure_exec_time
def threadpoolexecution():
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [
                executor.submit(calculate_squares, 20_000_000)
                for i in range(4)
                ]

@measure_exec_time
def processpoolexecution():
    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = [
                executor.submit(calculate_squares, 20_000_000)
                for i in range(4)
                ]

def main():
    # 1: Establish basline via Sequential Execution
    sequential_execution()

    # 2. Run the same experiment with ThreadPoolExecutor
    threadpoolexecution()

    # 3. Run the same experiment with ProcessPoolExecutor
    processpoolexecution()


if __name__ == "__main__":
    main()
