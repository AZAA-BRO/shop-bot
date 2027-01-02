from dotenv import load_dotenv
load_dotenv()
from utils.config import bot, dp
from utils.logging_config import setup_logger
import asyncio
from storage.schema.database import init_db
import handlers.start as start
import handlers.language.entry as entry
import handlers.language.finish as finish
import handlers.adding_company.adding as adding
import handlers.adding_company.save_or_cancel as soc
import handlers.adding_company.cancel as cancel
setup_logger()
dp.include_routers(start.router, entry.router, finish.router, adding.router, soc.router, cancel.router)

async def main():
    await init_db()
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())