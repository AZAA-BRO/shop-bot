from storage.schema.connection import get_connection

async def totals_by_period(user_id, start, end):
    async with get_connection() as conn:
        cur = await conn.execute(
            """
            SELECT 
                COUNT(*) AS total_contracts,
                COALESCE(SUM(amount), 0) AS total_amount,
                COALESCE(ROUND(SUM(usd_amount), 2), 0) AS total_usd
            FROM contracts
            WHERE user_id = ? AND created_at >= ? AND created_at < ?
            """,
            (user_id, start, end)
        )
        row = await cur.fetchone()
        return row