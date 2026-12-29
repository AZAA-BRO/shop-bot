from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
load_dotenv()
import os
import logging
from zoneinfo import ZoneInfo

bot_token = os.getenv("BOT_TOKEN")
bot = Bot(token=bot_token)
dp = Dispatcher()
logger = logging.getLogger(__name__)
DB_PATH = "shop.db"
CBU_URL = "https://cbu.uz/en/arkhiv-kursov-valyut/json/{currency}/{date}/"
SAMARKAND = ZoneInfo("Asia/Tashkent")
