import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def managed_step():
    # runs before entering the `async with` block
    await asyncio.sleep(0.1)
    print("enter")
    # `yield` hands "value" to the `as val` target and pauses here
    yield "i could be a file object"
    # teardown resumes here after the `async with` block finishes
    print("exit")


async def main():
    # enters the async context manager and binds the yielded value to `val`
    async with managed_step() as val:
        print("Inside:", val)


# starts the asyncio event loop and runs `main()`
asyncio.run(main())