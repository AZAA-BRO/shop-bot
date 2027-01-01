from aiogram.fsm.state import StatesGroup, State

class CompanyState(StatesGroup):
    awaiting_company = State()