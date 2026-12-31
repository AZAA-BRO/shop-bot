from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from i18n.phrases import get_phrase
from utils.callbacks import LanguageCB, CancellationCB

language_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="English 🇬🇧", callback_data=LanguageCB(lang="en").pack()),
     InlineKeyboardButton(text="Русский 🇷🇺", callback_data=LanguageCB(lang="ru").pack())]
])

def cancel(lang):
    cancel_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=get_phrase(lang, "cancel"), callback_data=CancellationCB(cancel="back").pack())]
    ])
    return cancel_kb