import asyncio

async def worker(name, lock):
    print(f"{name} waiting")

    # one thread may have multiple coroutines
    # allows only one coroutine to enter the block at a time
    async with lock:
        print(f"{name} acquired")
        await asyncio.sleep(1)
        print(f"{name} releasing")

async def main():
    lock = asyncio.Lock()
    await asyncio.gather(worker("A", lock), worker("B", lock), worker("C", lock))

asyncio.run(main())
