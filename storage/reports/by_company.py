from storage.schema.connection import get_connection

async def totals_by_company(user_id, start, end):
    async with get_connection() as conn:
        cur = await conn.execute(
            """
            SELECT 
                companies.company AS company,
                SUM(contracts.amount) AS total,
                ROUND(SUM(contracts.usd_amount), 2) AS usd_total
            FROM contracts
            JOIN companies
                ON contracts.company_id = companies.id
            WHERE contracts.user_id = ?
                AND contracts.created_at >= ? AND contracts.created_at < ?
            GROUP BY companies.id, companies.company
            ORDER BY total DESC
            """,
            (user_id, start, end)
        )
        rows = await cur.fetchall()
        return rows