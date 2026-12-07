import asyncio
import httpx


print('start ...')
# with async, sleeper is now a coroutine, a function that can pause itself
# after calling sleeper() a coroutine object is returned from sleeper()
async def sleeper():
    # await only works inside an async function
    # while paused other coroutines can run
    await asyncio.sleep(2)
    return "sleeper complete"


print('waiting on sleeper ...')
# the coroutine object requires a runner; in this case asyncio.run() to run it
# asyncio.run creates an event loop and closes it when complete
result = asyncio.run(sleeper())
print(result)


async def fetch(client, label, seconds):
    await client.get(f"https://httpbin.org/delay/{seconds}")
    print(f"{label} done")


# fetcher sequential
async def fetcher_sequential():
    async with httpx.AsyncClient() as client:
        await fetch(client, "A", 3)
        await fetch(client, "B", 1)
        await fetch(client, "C", 2)


# fetcher concurrent
async def fetcher_concurrent():
    async with httpx.AsyncClient() as client:
        await asyncio.gather(
            fetch(client, "A", 3),
            fetch(client, "B", 1),
            fetch(client, "C", 2),
        )

print('waiting on fetcher ...')
# program will wait for result here
asyncio.run(fetcher_concurrent())
print('end ...')


# two event loops running sequentially
# to run concurrently they would need to be put in a single async function

