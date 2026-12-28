from storage.schema.connection import get_connection

async def delete_contract(contract_id, user_id):
    async with get_connection() as conn:
        cursor = await conn.execute(
            """
            DELETE FROM contracts
            WHERE id = ? AND user_id = ?
            """,
            (contract_id, user_id)
        )
        await conn.commit()
        return cursor.rowcount > 0
