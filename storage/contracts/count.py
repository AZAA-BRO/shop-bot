from storage.schema.connection import get_connection

async def count_contracts(company_id, user_id):
    async with get_connection() as conn:
        cursor = await conn.execute(
            """
            SELECT COUNT(*) 
            FROM contracts
            WHERE company_id = ? AND user_id = ?
            """,
            (company_id, user_id)
        )
        return (await cursor.fetchone())[0]
