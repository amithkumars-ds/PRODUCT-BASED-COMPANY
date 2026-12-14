import time
from concurrent.futures import ThreadPoolExecutor

def download_file(filename:str):
    print(f"Downloading {filename}")
    time.sleep(2)

    return f"{filename} downloaded successfully!"


files = [f"file_{i}" for i in range(1,21)]

start = time.perf_counter()

with ThreadPoolExecutor(max_workers=5) as executor:
    results = []

    for file in files:
        result = executor.submit(download_file, file)
        results.append(result)

    for future in results:
        print(future.result())

print(f"Total Execution Time: {time.perf_counter() - start:.3f} seconds")
