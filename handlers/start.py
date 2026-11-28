import html
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards.main_menu import main_menu_kb
from database.db import register_user

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    user = message.from_user
    await register_user(
        telegram_id=user.id,
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username
    )
    safe_name = html.escape(user.first_name or "Do'stim")
    await message.answer(
        f"🕌 Assalomu alaykum, <b>{safe_name}</b>!\n\n"
        f"<b>Arabcha Ustoz</b> botiga xush kelibsiz! 🌟\n\n"
        f"Bu bot orqali siz:\n"
        f"✅ Arab alifbosini o'rganasiz\n"
        f"✅ Grammatika (Sarf va Nahv) darslarini o'qiysiz\n"
        f"✅ Yangi so'zlar yodlaysiz\n"
        f"✅ Testlar orqali bilimingizni sinaysiz\n\n"
        f"📌 Quyidagi menyudan bo'limni tanlang:",
        reply_markup=main_menu_kb()
    )

@router.message(F.text == "🏠 Bosh menyu")
async def go_home(message: Message):
    await message.answer("🏠 Bosh menyu:", reply_markup=main_menu_kb())
