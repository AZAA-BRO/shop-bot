from storage.schema.connection import get_connection

async def list_contracts(user_id, start, end):
    query = """
    SELECT 
        con.id AS con_id,
        con.amount AS con_amount,
        con.usd_amount AS con_usd,
        con.contract AS con_name,
        con.created_at AS con_created_at,
        com.company AS com_company
    FROM contracts AS con
    LEFT JOIN companies AS com
        ON con.company_id = com.id
    WHERE con.user_id = ?
        AND con.created_at >= ?
        AND con.created_at < ?
    ORDER BY con.created_at
    """
    async with get_connection() as conn:
        cursor = await conn.execute(query, (user_id, start, end))
        return await cursor.fetchall()