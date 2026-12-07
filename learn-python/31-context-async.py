import asyncio


async def main():
    async with asyncio.Lock():
        print("Lock acquired")


asyncio.run(main())