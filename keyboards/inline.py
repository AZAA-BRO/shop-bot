from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from i18n.phrases import get_phrase
from utils.callbacks import LanguageCB, CancellationCB

language_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="English 🇬🇧", callback_data=LanguageCB(lang="en").pack()),
     InlineKeyboardButton(text="Русский 🇷🇺", callback_data=LanguageCB(lang="ru").pack())]
])

def cancel(lang, company_id):
    cancel_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=get_phrase(lang, "cancel"), callback_data=CancellationCB(action="back", company_id=company_id).pack())]
    ])
    return cancel_kb