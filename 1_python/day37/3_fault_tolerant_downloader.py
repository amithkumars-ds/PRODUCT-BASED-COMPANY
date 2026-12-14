import time
from concurrent.futures import ThreadPoolExecutor

def download_file(filename:str):
    time.sleep(2)
    
    if "_7" in filename or "_13" in filename:
        raise RuntimeError("Download failed")

    return f"{filename} downloaded"

files = [f"file_{i}" for i in range(1,21)]

with ThreadPoolExecutor(max_workers=5) as executor:
    results = []

    for file in files:
        result = executor.submit(download_file, file)
        results.append(result)
        
    for result in results:
        try:
            print(result.result())
        except Exception as e:
            print(e)

