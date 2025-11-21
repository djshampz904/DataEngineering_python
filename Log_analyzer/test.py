import asyncio
import random
import time
import aiofiles
import glob


async def read_file(path):
    async with aiofiles.open(path, mode='r') as f:
        contents = await f.read()
        return contents

def get_files(path, extension):
    files = glob.glob(f"{path}/*.{extension}")
    return files


async def main():
        start_time = time.perf_counter()

        paths = get_files("logs/loghub/Hadoop", "csv")

        results = await asyncio.gather(*(read_file(path) for path in paths))

        stop = time.perf_counter()

        elapsed_time = stop - start_time 

        print(results[0])

        print(f"Elapsed time {elapsed_time:.2f}s")



asyncio.run(main())




