import logging
import asyncio

from aiogram import Bot, Dispatcher

from day05.config import get_bot_token
from day10.handlers.booking import booking_router


dp = Dispatcher()


async def main() -> None:
    token = get_bot_token()
    bot = Bot(token=token)
    dp.include_router(booking_router)

    logging.info("Bot is starting")
    await dp.start_polling(bot)
    logging.info("Bot stopped")


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )
    asyncio.run(main())