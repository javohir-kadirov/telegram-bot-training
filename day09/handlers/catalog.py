import logging

from aiogram import Router, F
from aiogram.types import CallbackQuery, Message

from day09.keyboards.reply import get_main_keyboard
from day09.keyboards.callbacks import CatalogCallback

catalog_router = Router()
catalog_logger = logging.getLogger(__name__)


@catalog_router.callback_query(
    CatalogCallback.filter(
        (F.action == "open") & (F.category == "laptops")
    )
)
async def laptops_handler(callback: CallbackQuery) -> None:
    catalog_logger.info("Laptops handler received")
    await callback.answer()
    if isinstance(callback.message, Message):
        await callback.message.answer("You selected Laptops category")


@catalog_router.callback_query(
    CatalogCallback.filter(
        (F.action == "open") & (F.category == "smartphones")
    )
)
async def smartphones_handler(callback: CallbackQuery) -> None:
    catalog_logger.info("Smartphones handler received")
    await callback.answer()
    if isinstance(callback.message, Message):
        await callback.message.answer("You selected Smartphones category")


@catalog_router.callback_query(F.data == "menu:back")
async def back_handler(callback: CallbackQuery) -> None:
    catalog_logger.info("Menu back handler received")
    await callback.answer()
    if isinstance(callback.message, Message):
        await callback.message.edit_text("You are back",)
