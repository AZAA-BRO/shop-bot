from storage.schema.connection import get_connection

async def get_or_create_user(telegram_id, username):
    async with get_connection() as conn:
        await conn.execute(
            """
            INSERT OR IGNORE INTO users(telegram_id, username)
            VALUES (?, ?)
            """,
            (telegram_id, username),
        )
        await conn.commit()
        async with conn.execute(
            """
            SELECT id, language 
            FROM users
            WHERE telegram_id = ?
            """,
            (telegram_id,),
        ) as cur:
            row = await cur.fetchone()
        if row is None:
            raise RuntimeError(f"User with telegram_id={telegram_id} was not created")
        return {
            "id": row["id"],
            "language": row["language"],
            }