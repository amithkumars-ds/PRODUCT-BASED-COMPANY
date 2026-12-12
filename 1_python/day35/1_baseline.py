import time


def check_num(nums:list[int]):
    start_time = time.perf_counter()

    for num in nums:
        time.sleep(1)
        print(type(num)) 

    end_time = time.perf_counter()

    print(f"Total time taken: {end_time - start_time:.6f} seconds")

if __name__ == "__main__":
    nums = [i for i in range(1, 11)]
    check_num(nums=nums)
