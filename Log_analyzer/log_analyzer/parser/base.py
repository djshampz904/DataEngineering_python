import asyncio
import glob
from multiprocessing import Pool

async def async_read(path):
    async with aiofiles.open(path, 'r') as f:
        return await f.read()


def cpu_parse(content):
    return content.upper()

async def process_file(path, executor):
    content = await async_read(path)
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(executor, cpu_parse, content)

def get_files(path, extension):
    files = glob.glob(f"{path}/*.{extension}")
    return files

print(get_files("logs/loghub/Hadoop", "csv"))


