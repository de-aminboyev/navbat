from aiogram.fsm.state import StatesGroup, State

class BookingState(StatesGroup):
    service = State()
    time = State()

class AdminState(StatesGroup):
    add_time = State()
    delete_time = State()
    change_address = State()