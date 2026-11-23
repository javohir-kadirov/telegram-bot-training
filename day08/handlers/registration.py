import logging

from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from day08.states import RegistrationForm


registration_router = Router()


@registration_router.message(Command("register"))
async def start_registration(
    message: Message,
    state: FSMContext,
) -> None:
    logging.info("Registration started")
    await state.set_state(RegistrationForm.waiting_for_name)
    await message.answer("What is your name?")


@registration_router.message(Command("cancel"))
async def cancel_registration(
    message: Message,
    state: FSMContext,
) -> None:
    logging.info("Registration canceled")
    await state.clear()
    await message.answer("Registration canceled")


@registration_router.message(RegistrationForm.waiting_for_name)
async def process_name(
    message: Message,
    state: FSMContext,
) -> None:
    if message.text is None:
        await message.answer("Please enter your name as text")
        return
        
    name = message.text.strip()

    if not name:
        await message.answer("Name cannot be empty")
        return

    logging.info("Registration: name received, waiting for phone")
    await state.update_data(name=name)
    await state.set_state(RegistrationForm.waiting_for_phone)
    await message.answer("What is your phone number?")


@registration_router.message(RegistrationForm.waiting_for_phone)
async def process_phone(
    message: Message,
    state: FSMContext,
) -> None:

    if message.text is None:
        await message.answer("Please enter your phone number as text")
        return

    phone = message.text.strip()

    if (
        len(phone) != 13
        or not phone[1:].isdigit()
        or not phone.startswith("+998")
    ):
        await message.answer("Invalid phone number. Use +998XXXXXXXXX")
        return
    
    logging.info("Registration: phone received, waiting for service")
    await state.update_data(phone=phone)
    await state.set_state(RegistrationForm.waiting_for_service)
    await message.answer("What service do you need?")


@registration_router.message(RegistrationForm.waiting_for_service)
async def process_service(
    message: Message,
    state: FSMContext,
) -> None:
    logging.info("Registration finished")
    await state.update_data(service=message.text)
    data = await state.get_data()
    await message.answer(f"👤 Name: {data['name']} \n📞 Phone: {data['phone']} \n🛠 Service: {data['service']}")
    await state.clear()

