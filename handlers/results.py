import html
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from database.db import get_user_stats, get_leaderboard

router = Router()

TOTAL_LESSONS = 24

def _results_kb():
    builder = InlineKeyboardBuilder()
    builder.button(text="🏆 Top 10 reyting", callback_data="go_leaderboard")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()

def _format_results_text(name: str, stats: dict) -> str:
    lessons = stats["lessons_completed"]
    score = stats["total_score"]
    total_q = stats["total_questions"]
    tests_count = stats["tests_count"]
    tasks_count = stats.get("tasks_count", 0)
    tasks_score = stats.get("tasks_score", 0)
    tasks_total = stats.get("tasks_total", 0)
    percent = round((score / total_q * 100), 1) if total_q > 0 else 0
    safe_name = html.escape(name or "Foydalanuvchi")

    text = (
        f"📊 <b>Sizning natijalaringiz</b>\n\n"
        f"👤 <b>Ism:</b> {safe_name}\n"
        f"📚 <b>Tugatilgan darslar:</b> {lessons}/{TOTAL_LESSONS} ta\n"
        f"✍️ <b>Bajarilgan topshiriqlar:</b> {tasks_count} ta ({tasks_score}/{tasks_total})\n"
        f"📝 <b>Topshirilgan testlar:</b> {tests_count} ta\n"
        f"🎯 <b>Test natijasi:</b> {score}/{total_q} ({percent}%)\n\n"
    )

    if percent >= 90:
        text += "🌟 <b>Ajoyib! Siz juda zo'rsiz!</b>"
    elif percent >= 70:
        text += "👍 <b>Yaxshi natija! Davom eting!</b>"
    elif percent >= 50:
        text += "💪 <b>O'rtacha. Ko'proq mashq qiling!</b>"
    elif tests_count == 0:
        text += "📌 <b>Hali test topshirilmagan. Sinab ko'ring!</b>"
    else:
        text += "📖 <b>Ko'proq o'qing va mashq qiling!</b>"
    return text

def _format_leaderboard_text(rows: list[tuple]) -> str:
    if not rows:
        return "🏆 <b>Top 10 o'quvchilar</b>\n\nHali natijalar yo'q. Birinchi bo'ling!"
    medals = ["🥇", "🥈", "🥉"]
    lines = ["🏆 <b>Top 10 o'quvchilar reytingi</b>\n"]
    for idx, (name, total_score, lessons_cnt) in enumerate(rows):
        prefix = medals[idx] if idx < 3 else f"{idx + 1}."
        safe_name = html.escape(name or "Foydalanuvchi")
        lines.append(f"{prefix} <b>{safe_name}</b> — {total_score} ball | {lessons_cnt} dars")
    return "\n".join(lines)

@router.message(F.text == "📊 Mening natijalarim")
async def show_results(message: Message):
    stats = await get_user_stats(message.from_user.id)
    await message.answer(
        _format_results_text(message.from_user.first_name, stats),
        reply_markup=_results_kb()
    )

@router.message(F.text == "🏆 Reyting")
async def show_leaderboard(message: Message):
    rows = await get_leaderboard(10)
    await message.answer(_format_leaderboard_text(rows))

@router.callback_query(F.data == "go_results")
async def cb_results(call: CallbackQuery):
    stats = await get_user_stats(call.from_user.id)
    await call.message.edit_text(
        _format_results_text(call.from_user.first_name, stats),
        reply_markup=_results_kb()
    )
    await call.answer()

@router.callback_query(F.data == "go_leaderboard")
async def cb_leaderboard(call: CallbackQuery):
    rows = await get_leaderboard(10)
    builder = InlineKeyboardBuilder()
    builder.button(text="◀️ Natijalarim", callback_data="go_results")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    await call.message.edit_text(_format_leaderboard_text(rows), reply_markup=builder.as_markup())
    await call.answer()
