from storage.schema.connection import get_connection

async def delete_company(user_id, company_id):
    async with get_connection() as conn:
        cur = await conn.execute(
            """
            DELETE FROM companies
            WHERE id = ? AND user_id = ?
            """,
            (company_id, user_id),
        )
        await conn.commit()
        return cur.rowcount > 0