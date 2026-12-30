import asyncio
from dataclasses import dataclass
from typing import Awaitable


@dataclass
class Ticket:
    number: int
    key: str


async def coroutines_execution_order(coros: list[Awaitable[Ticket]]) -> str:
    result = await asyncio.gather(*coros)
    result.sort(key=lambda item: item.number)
    return "".join([item.key for item in result])
