import asyncio

timers: dict[int, asyncio.Task] = {}

def stop_timer(user_id):
    if task := timers.pop(user_id, None):
        task.cancel()
