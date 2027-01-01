from aiogram.fsm.context import FSMContext
from aiogram import types, Router, F
from i18n.phrases import phrases, get_phrase
from utils.states import CategoryState
from storage.users.get_or_create import get_or_create_user
from functions.watchdog import start_timer

router = Router()

@router.message(F.text.in_({phrases["ru"]["add_company"], phrases["en"]["add_company"]}))
async def ask_company(message: types.Message, state: FSMContext):
    user = await get_or_create_user(message.from_user.id, message.from_user.username)
    lang = user["language"]
    await state.set_state(CategoryState.awaiting_category)
    prompt = await message.answer(get_phrase(lang, "ask_company"))
    start_timer(message.from_user.id, state, prompt)
    await message.delete()

