import sqlite3
from storage.schema.connection import get_connection

async def rename_company(company, id, user_id):
    company = company.strip()
    async with get_connection() as conn:
        try:
            cursor = await conn.execute(
                """
                UPDATE companies
                SET company = ?, company_norm = ?
                WHERE id = ? AND user_id = ?
                """,
                (company, company.casefold(), id, user_id)
            )
            await conn.commit()
        except sqlite3.IntegrityError:
            return None
        return cursor.rowcount