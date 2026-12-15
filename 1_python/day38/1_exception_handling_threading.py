import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def download_file(filename:str):
    print(f"Starting download: {filename}")

    time.sleep(2)

    if "_7" in filename or "_13" in filename:
        raise RuntimeError(f"Download failed for {filename}")

    return f"{filename} download complete"


files = [f"file_{i}" for i in range(1,21)]

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [
            executor.submit(download_file, file)
            for file in files
            ]

    for future in as_completed(futures):
        try:
            print(future.result())
        except Exception as e:
            print(e)
