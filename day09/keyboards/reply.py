from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_main_keyboard() -> ReplyKeyboardMarkup:
    
    card_keyboard = ReplyKeyboardMarkup(
        keyboard = [
            [
                KeyboardButton(text="📦 Catalog"),
                KeyboardButton(text="ℹ️ About us"),
            ],
            [
                KeyboardButton(text="☎️ Contacts")
            ],
        ],
        resize_keyboard=True
    )

    return card_keyboard

