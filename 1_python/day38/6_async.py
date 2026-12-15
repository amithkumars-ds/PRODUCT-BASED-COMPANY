"""
Workload	                        Preferred approach
---------------------------------   ------------------
Multiple API calls	                AsyncIO
Blocking database/file operations	ThreadPoolExecutor
Heavy Python calculations	        ProcessPoolExecutor
"""

import time
import asyncio

async def download_file(filename):
    print(f"Starting {filename}")
    await asyncio.sleep(2)
    print(f"Completed {filename}")


async def main():
    await asyncio.gather(
            download_file("file_1"),
            download_file("file_2"),
            download_file("file_3"),
            download_file("file_4"),
            download_file("file_5")
            )


start = time.perf_counter()
asyncio.run(main())
print(f"Execution time: {time.perf_counter() - start:.5f} seconds")
