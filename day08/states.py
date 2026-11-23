from aiogram.fsm.state import State, StatesGroup


class RegistrationForm(StatesGroup):
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_service = State()