from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from day09.keyboards.callbacks import CatalogCallback


def get_catalog_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(
        text="💻 Laptops",
        callback_data=CatalogCallback(action="open", category="laptops"),
    )

    builder.button(
        text="📱 Smartphones",
        callback_data=CatalogCallback(action="open", category="smartphones"),
    )

    builder.button(
        text="⬅️ Back",
        callback_data="menu:back",
    )

    builder.adjust(1)

    catalog_keyboard = builder.as_markup()

    return catalog_keyboard