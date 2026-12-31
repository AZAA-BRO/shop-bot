import asyncio

timers: dict[int, asyncio.Task] = {}

def stop_timer(user_id):
    if task := timers.pop(user_id, None):
        task.cancel()

def start_timer(user_id, state, prompt):
    stop_timer(user_id)
    timers[user_id] = asyncio.create_task(expire(user_id, state, prompt))