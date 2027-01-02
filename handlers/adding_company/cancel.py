from aiogram import Router, types
from utils.callbacks import CancellationCB
from functions.watchdog import stop_timer
from storage.companies.delete import delete_company
from aiogram.fsm.context import FSMContext
from i18n.phrases import get_phrase
from utils.config import logger

router = Router()

@router.callback_query(CancellationCB.filter())
async def cancel_adding_company(callback: types.CallbackQuery, callback_data: CancellationCB, state: FSMContext):
    stop_timer(callback.from_user.id)
    data = await state.get_data()
    lang = data["lang"]
    cancelled = await delete_company(data["user_id"], callback_data.company_id)
    if not cancelled:
        logger.warning("cancel: company %s not found", callback_data.company_id)
    await state.clear()
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.answer(get_phrase(lang, "cancelled"))