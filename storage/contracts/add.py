from storage.schema.connection import get_connection

async def add_contract(user_id, company_id, amount, rate, contract):
    if rate > 0:
        usd = amount / rate
        usd_amount = round(usd, 2)
    else:
        raise ValueError("amount has to be positive")
    async with get_connection() as conn:
        cursor = await conn.execute(
            """
            INSERT INTO contracts(user_id, company_id, amount, usd_amount, rate, contract)
            SELECT user_id, id, ?, ?, ?, ?
            FROM companies
            WHERE id = ? AND user_id = ?
            """,
            (amount, usd_amount, rate, contract, company_id, user_id),
        )
        await conn.commit()
        return cursor.lastrowid if cursor.rowcount > 0 else None
