import asyncio
import html
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config import ADMIN_ID
from database.db import get_admin_stats, get_all_user_ids, get_all_users_count, get_users_page

router = Router()

USERS_PER_PAGE = 10

def is_admin(user_id: int) -> bool:
    return user_id == ADMIN_ID

def _admin_menu_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="👥 Foydalanuvchilar ro'yxati", callback_data="admin:users:0")
    builder.button(text="🔄 Yangilash", callback_data="admin:refresh")
    builder.adjust(1)
    return builder.as_markup()

def _users_page_kb(offset: int, total: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    if offset > 0:
        builder.button(text="◀️ Oldingi", callback_data=f"admin:users:{max(0, offset - USERS_PER_PAGE)}")
    if offset + USERS_PER_PAGE < total:
        builder.button(text="Keyingi ▶️", callback_data=f"admin:users:{offset + USERS_PER_PAGE}")
    builder.button(text="◀️ Admin panel", callback_data="admin:refresh")
    builder.adjust(2)
    return builder.as_markup()

async def _format_admin_panel() -> str:
    stats = await get_admin_stats()
    return (
        f"🛠 <b>Admin panel</b>\n\n"
        f"👥 Jami foydalanuvchilar: <b>{stats['users']}</b> ta\n"
        f"📚 Tugatilgan darslar: <b>{stats['lessons']}</b> ta\n"
        f"📝 Topshirilgan testlar: <b>{stats['tests']}</b> ta\n\n"
        f"📋 Foydalanuvchilar ro'yxati: /users\n"
        f"📢 Barchaga xabar yuborish:\n"
        f"<code>/broadcast Xabar matni</code>"
    )

async def _format_users_page(offset: int) -> tuple[str, int]:
    total = await get_all_users_count()
    rows = await get_users_page(limit=USERS_PER_PAGE, offset=offset)
    if not rows:
        return "👥 Hali birorta ham foydalanuvchi yo'q.", 0

    page_num = offset // USERS_PER_PAGE + 1
    total_pages = (total + USERS_PER_PAGE - 1) // USERS_PER_PAGE
    lines = [f"👥 <b>Foydalanuvchilar ({total} ta) — {page_num}/{total_pages}-sahifa</b>\n"]
    for idx, (tg_id, first_name, last_name, username, active_at, lessons_cnt, tests_cnt) in enumerate(rows, start=offset + 1):
        full_name = f"{first_name or ''} {last_name or ''}".strip() or "Noma'lum"
        safe_name = html.escape(full_name)
        uname = f"@{html.escape(username)}" if username else "username yo'q"
        active_str = str(active_at)[:16] if active_at else "—"
        lines.append(
            f"{idx}. <a href=\"tg://user?id={tg_id}\"><b>{safe_name}</b></a> ({uname})\n"
            f"   🆔 <code>{tg_id}</code> | 📚 {lessons_cnt} dars | 📝 {tests_cnt} test\n"
            f"   🕒 Oxirgi faollik: {active_str}"
        )
    return "\n\n".join(lines), total

@router.message(Command("admin"))
async def cmd_admin(message: Message):
    if not message.from_user or not is_admin(message.from_user.id):
        await message.answer("⛔ Sizda admin huquqi yo'q!")
        return
    await message.answer(await _format_admin_panel(), reply_markup=_admin_menu_kb())

@router.message(Command("users"))
async def cmd_users(message: Message):
    if not message.from_user or not is_admin(message.from_user.id):
        await message.answer("⛔ Sizda admin huquqi yo'q!")
        return
    text, total = await _format_users_page(0)
    await message.answer(text, reply_markup=_users_page_kb(0, total))

@router.callback_query(F.data == "admin:refresh")
async def cb_admin_refresh(call: CallbackQuery):
    if not is_admin(call.from_user.id):
        await call.answer("⛔ Sizda admin huquqi yo'q!", show_alert=True)
        return
    await call.message.edit_text(await _format_admin_panel(), reply_markup=_admin_menu_kb())
    await call.answer()

@router.callback_query(F.data.startswith("admin:users:"))
async def cb_admin_users(call: CallbackQuery):
    if not is_admin(call.from_user.id):
        await call.answer("⛔ Sizda admin huquqi yo'q!", show_alert=True)
        return
    offset = int(call.data.split(":")[2])
    text, total = await _format_users_page(offset)
    await call.message.edit_text(text, reply_markup=_users_page_kb(offset, total))
    await call.answer()

@router.message(Command("broadcast"))
async def cmd_broadcast(message: Message):
    if not message.from_user or not is_admin(message.from_user.id):
        await message.answer("⛔ Sizda admin huquqi yo'q!")
        return
    args = (message.text or "").split(maxsplit=1)
    if len(args) < 2:
        await message.answer("❌ Xabar matni kiritilmadi!\nMisol: /broadcast Salom barchaga!")
        return
    text = html.escape(args[1])
    user_ids = await get_all_user_ids()
    sent = 0
    failed = 0
    for uid in user_ids:
        try:
            await message.bot.send_message(uid, f"📢 <b>E'lon:</b>\n\n{text}")
            sent += 1
            await asyncio.sleep(0.05)
        except Exception:
            failed += 1
    await message.answer(
        f"✅ Yuborildi: {sent} ta\n"
        f"❌ Yuborilmadi: {failed} ta"
    )
