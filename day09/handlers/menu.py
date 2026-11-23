import logging

from aiogram import F, Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from day09.keyboards.reply import get_main_keyboard
from day09.keyboards.inline import get_catalog_keyboard

menu_logger = logging.getLogger(__name__)

menu_router = Router()


@menu_router.message(CommandStart())
async def start_handler(message: Message) -> None:
    menu_logger.info("Start handler received")
    await message.answer(
        "Choose an option",
        reply_markup=get_main_keyboard()
    )


@menu_router.message(F.text == "📦 Catalog")
async def catalog_handler(message: Message) -> None:
    menu_logger.info("Catalog handler received")
    await message.answer(
        "Choose a category:",
        reply_markup=get_catalog_keyboard(),
    )


@menu_router.message(F.text == "ℹ️ About us")
async def about_handler(message: Message) -> None:
    menu_logger.info("About handler received")
    await message.answer("We are a technology store.")


@menu_router.message(F.text == "☎️ Contacts")
async def contact_handler(message: Message) -> None:
    menu_logger.info("Contact handler received")
    await message.answer("CEO user: @sula_lab \nCEO phone number: +998936462654")