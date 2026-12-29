from dotenv import load_dotenv
load_dotenv()
from utils.config import bot, dp
from utils.logging_config import setup_logger
import asyncio
from storage.schema.database import init_db
setup_logger()
dp.include_routers()

async def main():
    await init_db()
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())