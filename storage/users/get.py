from storage.schema.connection import get_connection

async def get_user():
    async with get_connection() as conn:
        conn.execute()