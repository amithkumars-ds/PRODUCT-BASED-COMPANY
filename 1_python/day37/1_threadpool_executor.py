"""
Instead of creating one thread per file, you control how many workers are available.

Python provides a higher-level abstraction through concurrent.futures.

Think of a thread pool as a group of reusable workers.
"""

import time
from concurrent.futures import ThreadPoolExecutor

def download_file(filename):
    print(f"Downloading {filename}...")
    time.sleep(2)
    print(f"{filename} downloaded!")


files = [f"file{i}" for i in range(1,21)]

start = time.perf_counter()

with ThreadPoolExecutor(max_workers=5) as executor:
    executor.map(download_file, files)

print(f"Execution time: {time.perf_counter() - start:.2f} seconds")
