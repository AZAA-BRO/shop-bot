import sqlite3
from storage.schema.connection import get_connection

async def add_company(user_id, company):
    company = company.strip()
    async with get_connection() as conn:
        try:
            cur = await conn.execute(
                """
                INSERT INTO companies(user_id, company, company_norm)
                VALUES(?, ?, ?)
                """,
                (user_id, company, company.casefold()),
            )
            await conn.commit()
        except sqlite3.IntegrityError:
            return None
        return cur.lastrowid
