from storage.schema.connection import get_connection

async def set_language(telegram_id, language):
    async with get_connection() as conn:
        await conn.execute(
            """
            UPDATE users
            SET language = ?
            WHERE telegram_id = ?
            """,
            (telegram_id, language),
        )
        await conn.commit()