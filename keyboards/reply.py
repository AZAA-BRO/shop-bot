from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from i18n.phrases import get_phrase

def build_menu(lang):
    menu_kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=get_phrase(lang, "companies")),
             KeyboardButton(text=get_phrase(lang, "contracts"))],
            [KeyboardButton(text=get_phrase(lang,"add_company")),
             KeyboardButton(text=get_phrase(lang, "add_contract"))],
            [KeyboardButton(text=get_phrase(lang,"reports")),
             KeyboardButton(text=get_phrase(lang, "charts"))],
            [KeyboardButton(text=get_phrase(lang, "language"))]
        ],
        resize_keyboard=True
    )
    return menu_kb