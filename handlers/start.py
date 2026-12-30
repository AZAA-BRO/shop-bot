from aiogram import Router, types
from html import escape
from aiogram.filters import CommandStart
from storage.users.get_or_create import get_or_create_user
from i18n.phrases import get_phrase
from keyboards.reply import build_menu

router = Router()
@router.message(CommandStart())
async def handle_start(message: types.Message):
    user = await get_or_create_user(message.from_user.id, message.from_user.username)
    lang = user["language"]
    name = escape(message.from_user.first_name)
    text = get_phrase(lang, "greeting").format(name=name)
    await message.answer(text, reply_markup=build_menu(lang))
    await message.delete()
