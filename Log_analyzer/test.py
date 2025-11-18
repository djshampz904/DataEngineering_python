import asyncio
import random
import time
import aiofiles
import glob


async def read_file(path):
    async with aiofiles.open(path, mode='r') as f:
        contents = await f.read()
        print(contents)

def get_files(path, extension):
    files = glob.glob(f"{path}/*.{extension}")
    return files


async def main():
        start_time = time.time()

        paths = get_files("logs/loghub/Hadoop", "csv")

        retults = await asyncio.gather(*(read_file(path) for path in paths))




