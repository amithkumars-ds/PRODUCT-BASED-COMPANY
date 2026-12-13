"""
Imagine you're building a data pipeline that downloads 3 files from 3 different
servers. Each download takes 3 seconds.

With,
a. sequential execution:
    1st file download - 3 seconds
    2nd file download - 3 seconds
    3rd file download - 3 seconds

b. concurrent execution:
    1st file + 2nd file + 3rd file - 3 seconds
"""

import time, threading

def download_file(filename:str):
    print(f"[info] Starting download {filename}...")
    time.sleep(2) # simulating download time
    print(f"[info] {filename} download complete!")

def sequential_execution():
    files = [f"file{i}.csv" for i in range(1,21)]

    start = time.perf_counter()

    for file in files:
        download_file(file)

    print(f"Total time: {time.perf_counter() - start:.2f} seconds")

def concurrent_execution():
    # create threads
    threads = [threading.Thread(target=download_file,
                                args=(f"file{i}.csv",)) for i in range(1,21)]
    print(threads)

    # start timer 
    start = time.perf_counter()

    # start threads
    for thread in threads:
        thread.start()

    # joining the threads
    for thread in threads:
        thread.join()

    print(f"Total time: {time.perf_counter() - start:.2f} seconds")


if __name__ == "__main__":
    print("Starting sequential execution")
    print("-"*80, "\n")
    sequential_execution()

    print("\nStarting concurrent execution")
    print("-"*80, "\n")
    concurrent_execution()
