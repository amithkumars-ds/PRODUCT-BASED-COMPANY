import time
import random
import asyncio

async def download_file(filename:str):
    print(f"Downloading {filename}")
    await asyncio.sleep(random.uniform(1., 4.))
    print(f"{filename} downloaded")

async def main():
    await asyncio.gather(*(download_file(f"file_{i}") for i in range(1,11)))
    
start = time.perf_counter()

asyncio.run(main())

print(f"Execution time: {time.perf_counter() - start:.5f} seconds")
