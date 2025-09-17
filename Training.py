import asyncio

async def do_some_processing() -> str:
    # Do some thing
    return "done!"

async def main():
    my_coroutine = do_some_processing()

    my_result = await my_coroutine
    print(my_result)

asyncio.run(main())

results = await asyncio.gather(
    do_some_processing()
)