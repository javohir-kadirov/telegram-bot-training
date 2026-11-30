from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_services_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(
        text="🐍 Python Consultation",
        callback_data="service:python",
    )

    builder.button(
        text="🌐 Web Development",
        callback_data="service:web",
    )

    builder.button(
        text="❌ Cancel",
        callback_data="booking:cancel",
    )

    builder.adjust(1)

    menu_keyboard = builder.as_markup()

    return menu_keyboard