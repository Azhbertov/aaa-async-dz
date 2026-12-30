async def task_1(i: int, task_list):
    task_list.append('1')
    if i == 0:
        return

    if i > 5:
        await task_2(i // 2, task_list)
    else:
        await task_2(i - 1, task_list)


async def task_2(i: int, task_list):
    task_list.append('2')
    if i == 0:
        return

    if i % 2 == 0:
        await task_1(i // 2, task_list)
    else:
        await task_2(i - 1, task_list)


async def coroutines_execution_order(i: int = 42) -> int:
    task_list = []
    await task_1(i, task_list)
    return int("".join(task_list))
