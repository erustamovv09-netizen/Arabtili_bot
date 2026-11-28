import asyncio
import logging
from typing import Any, Awaitable, Callable, Dict
from aiogram import BaseMiddleware, Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import TelegramObject
from config import BOT_TOKEN
from database.db import init_db, register_user
from handlers import start, alphabet, grammar, vocabulary, phrases, tasks, tests, results, admin

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class UserRegisterMiddleware(BaseMiddleware):
    """Har bir kiruvchi xabar/callback egasini bazada ro'yxatdan o'tkazib boradi."""

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        user = data.get("event_from_user")
        if user and not user.is_bot:
            await register_user(
                telegram_id=user.id,
                first_name=user.first_name or "Foydalanuvchi",
                last_name=user.last_name,
                username=user.username,
            )
        return await handler(event, data)


async def main():
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    dp.update.outer_middleware(UserRegisterMiddleware())

    # Handlerlarni ro'yxatdan o'tkazish
    dp.include_router(admin.router)
    dp.include_router(start.router)
    dp.include_router(alphabet.router)
    dp.include_router(grammar.router)
    dp.include_router(vocabulary.router)
    dp.include_router(phrases.router)
    dp.include_router(tasks.router)
    dp.include_router(tests.router)
    dp.include_router(results.router)

    # Ma'lumotlar bazasini ishga tushirish
    logger.info("Ma'lumotlar bazasi ishga tushirilmoqda...")
    await init_db()
    logger.info("Bot ishga tushirilmoqda...")

    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
