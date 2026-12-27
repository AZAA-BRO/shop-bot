from storage.schema.connection import get_connection

async def set_language(telegram_id):
    async with get_connection() as conn:
