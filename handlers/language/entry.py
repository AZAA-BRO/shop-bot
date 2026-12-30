from aiogram import Router, types, F
from i18n.phrases import phrases, get_phrase
from keyboards.inline import language_kb
from storage.users.get_or_create import get_or_create_user

router = Router()

@router.message(F.text.in_({phrases["ru"]["language"], phrases["en"]["language"]}))
async def ask_language(message: types.Message):
    user = await get_or_create_user(message.from_user.id, message.from_user.username)
    lang = user["language"]
    await message.answer(get_phrase(lang, "choice"), reply_markup=language_kb)
    await message.delete()
