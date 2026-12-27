from storage.schema.connection import get_connection

async def get_companies(user_id):
    async with get_connection() as conn:
        cursor = await conn.execute(
            """
            SELECT * 
            FROM companies 
            WHERE user_id = ?
            ORDER BY company_norm
            """,
            (user_id,),
        )
        return await cursor.fetchall()

