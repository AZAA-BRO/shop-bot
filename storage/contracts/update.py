from storage.schema.connection import get_connection

async def update_contract(user_id, new_amount, contract_id):
    if new_amount <= 0:
        raise ValueError("amount has to be positive")
    async with get_connection() as conn:
        cursor = await conn.execute(
            """
            SELECT rate 
            FROM contracts
            WHERE id = ? AND user_id = ?
            """,
            (contract_id, user_id)
        )
        row = await cursor.fetchone()
        if row is None:
            return None
        rate = row[0]
        usd_amount = round(new_amount / rate, 6)
        cursor = await conn.execute(
            """
            UPDATE contracts
            SET amount = ?, usd_amount = ?
            WHERE id = ? AND user_id = ?
            """,
            (new_amount, usd_amount, contract_id, user_id)
        )
        await conn.commit()
        return usd_amount if cursor.rowcount > 0 else None