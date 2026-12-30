from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from utils.callbacks import LanguageCB

language_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="English 🇬🇧", callback_data=LanguageCB(lang="en").pack()),
     InlineKeyboardButton(text="Русский 🇷🇺", callback_data=LanguageCB(lang="ru").pack())]
])