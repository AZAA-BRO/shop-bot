import asyncio
from aiogram.exceptions import TelegramBadRequest
from utils.config import logger

timers: dict[int, asyncio.Task] = {}

def stop_timer(user_id):
    if task := timers.pop(user_id, None):
        task.cancel()

def start_timer(user_id, state, prompt):
    stop_timer(user_id)
    timers[user_id] = asyncio.create_task(expire(user_id, state, prompt))

async def expire(user_id, state, prompt):
    await asyncio.sleep(60)
    timers.pop(user_id, None)
    await state.clear()
    try:
        await prompt.delete()
    except TelegramBadRequest:
        logger.warning("Message was deleted before")