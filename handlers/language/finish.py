from aiogram import types, Router
from utils.callbacks import LanguageCB
from storage.language.set import set_language
from i18n.phrases import get_phrase
from keyboards.reply import build_menu

router = Router()

@router.callback_query(LanguageCB.filter())
async def handle_choice(callback: types.CallbackQuery, callback_data: LanguageCB):
    await set_language(callback.from_user.id, callback_data.lang)
    await callback.answer(get_phrase(callback_data.lang, "confirmation"))
    await callback.message.answer(get_phrase(callback_data.lang, "menu_updated"), reply_markup=build_menu(callback_data.lang))
    await callback.message.delete()
