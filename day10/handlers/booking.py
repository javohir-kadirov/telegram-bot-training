from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext


from day10.keyboards.inline import get_services_keyboard
from day10.states import BookingStates


booking_router = Router()


@booking_router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        "Hello! Choose an option",
        reply_markup=get_services_keyboard(),
    )


@booking_router.message(Command("cancel"))
async def cancel_handler(
    message: Message,
    state: FSMContext,
) -> None:

    current_state = await state.get_state()

    if current_state is None:
        await message.answer("Nothing to cancel.")
        return
    await state.clear()
    await message.answer("Booking canceled.")


@booking_router.callback_query(F.data == "service:python")
async def python_handler(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    await state.update_data(service="python")
    await state.set_state(BookingStates.waiting_for_name)
    
    if isinstance(callback.message, Message):
        await callback.message.answer("Please enter your name:")


@booking_router.callback_query(F.data == "service:web")
async def web_handler(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    await state.update_data(service="web")
    await state.set_state(BookingStates.waiting_for_name)

    if isinstance(callback.message, Message):
        await callback.message.answer("Please enter your name:")

@booking_router.callback_query(F.data == "booking:cancel")
async def cancel_keyboard_handler(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await callback.answer()

    current_state = await state.get_state()

    if isinstance(callback.message, Message):    
        if current_state is None:
            await callback.message.answer("Nothing to cancel.")
            return
    
    if isinstance(callback.message, Message): 
        await state.clear()
        await callback.message.edit_text("Booking canceled.")


@booking_router.message(BookingStates.waiting_for_name)
async def process_name(
    message: Message,
    state: FSMContext
) -> None:
    if message.text is None:
        await message.answer("Please enter your name as text.")
        return
    
    name = message.text.strip()

    if not name:
        await message.answer("Name cannot be empty.")
        return
    elif not name.isalpha():
        await message.answer("Name must contain only letters.")
        return
    elif len(name) < 2:
        await message.answer("Name cannot be less than 2 letters.")
        return
    
    await state.update_data(name=name)
    await state.set_state(BookingStates.waiting_for_phone)
    await message.answer("Please enter your phone number:")


@booking_router.message(BookingStates.waiting_for_phone)
async def process_number(
    message: Message,
    state: FSMContext,
) -> None:
    if message.text is None:
        await message.answer("Please enter your phone number as text.")
        return

    phone = message.text.strip()

    if (
        len(phone) != 13
        or not phone[1:].isdigit()
        or not phone.startswith("+998")
    ):
        await message.answer("Invalid phone number. Use +998XXXXXXXXX.")
        return
    
    await state.update_data(phone=phone)
    await state.set_state(BookingStates.waiting_for_confirmation)
    await message.answer("Enter \"confirm\" to confirm your booking.")


@booking_router.message(BookingStates.waiting_for_confirmation)
async def process_confirm(
    message: Message,
    state: FSMContext,
) -> None:
    if message.text is None:
        await message.answer("Please enter \"confirm\" as text.")
        return
    
    booking_confirm = message.text.strip().lower()

    if booking_confirm != "confirm":
        await message.answer("Make sure you typed \"confirm\".")
        return
    data = await state.get_data()
    await message.answer(f"✅ Booking confirmed!\n🛠️ Service: {data["service"]} \n👤 Name: {data["name"]} \n📞 Phone number: {data["phone"]}")
    await state.clear()


