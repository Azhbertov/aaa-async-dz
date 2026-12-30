import asyncio
from typing import Coroutine


async def limit_execution_time(coro: Coroutine, max_execution_time: float) -> None:
    try:
        await asyncio.wait_for(coro, max_execution_time)
    except TimeoutError:
        print('Не успела')

async def limit_execution_time_many(*coros: Coroutine, max_execution_time: float) -> None:
    try:
        async with asyncio.timeout(max_execution_time):
            await asyncio.gather(*coros)
    except TimeoutError:
        print('Не успела')
