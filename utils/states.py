from aiogram.fsm.state import StatesGroup, State

class CategoryState(StatesGroup):
    awaiting_category = State()