from storage.schema.connection import get_connection

async def get_company(user_id, contract_id):
    async with get_connection() as conn:
        cursor = await conn.execute(
            """
            SELECT * 
            FROM contracts
            WHERE id = ? AND user_id = ?
            """,
            (contract_id, user_id)
        )
        return await cursor.fetchone()