from aiogram.filters.callback_data import CallbackData

class LanguageCB(CallbackData, prefix="language"):
    lang: str