from aiogram import types, Router, F
from utils.states import CompanyState
from aiogram.fsm.context import FSMContext
from storage.companies.add import add_company
from i18n.phrases import get_phrase
from functions.watchdog import stop_timer
from html import escape
from keyboards.inline import cancel
from aiogram.exceptions import TelegramBadRequest

router = Router()

@router.message(CompanyState.awaiting_company, F.text, ~F.text.startswith("/"))
async def process_company(message: types.Message, state: FSMContext):
    data = await state.get_data()
    lang = data["lang"]
    prompt = message.text.strip()
    chat_id, msg_id = message.chat.id, data["prompt_id"]
    try:
        await message.delete()
    except TelegramBadRequest:
        pass

    if not prompt or len(prompt) > 64:
        await message.bot.edit_message_text(get_phrase(lang, "company_invalid"), chat_id=chat_id, message_id=msg_id)
        return

    company_id = await add_company(data["user_id"], prompt)
    if company_id is None:
        await message.bot.edit_message_text(get_phrase(lang, "company_exists"), chat_id=chat_id, message_id=msg_id)
        return

    stop_timer(message.from_user.id)
    await message.bot.edit_message_text(
        get_phrase(lang, "company_added").format(name=escape(prompt)),
        chat_id=chat_id, message_id=msg_id,
        reply_markup=cancel(lang, company_id))
    await state.clear()
