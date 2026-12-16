import asyncio

async def download_file(filename):
    if "_7" in filename or "_13" in filename:
        raise RuntimeError(f"Download failed: {filename}")

    print(f"Downloading {filename}")
    await asyncio.sleep(2)
    print(f"{filename} downloaded")


async def main():
    tasks = []

    for i in range(1,21):
        task = asyncio.create_task(download_file(f"file_{i}"))
        tasks.append(task)

    print("Downloads scheduled!")

    for completed in asyncio.as_completed(tasks):
        try:
            await completed
        except Exception as e:
            print(f"Download failes: {e}")

    print("Downloads complete")


asyncio.run(main())
