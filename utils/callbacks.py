from aiogram.filters.callback_data import CallbackData

class LanguageCB(CallbackData, prefix="language"):
    lang: str

class CancellationCB(CallbackData, prefix="rm"):
    action: str
    company_id: int