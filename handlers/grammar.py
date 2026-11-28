import json
import os
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from keyboards.grammar_kb import grammar_sections_kb, sarf_lessons_kb, nahv_lessons_kb, lesson_nav_kb
from keyboards.main_menu import main_menu_kb
from database.db import mark_lesson_done, get_completed_lessons

router = Router()

LESSONS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "lessons")

def load_lesson(lesson_id: str) -> dict:
    parts = lesson_id.split("_")
    section = parts[0]
    path = os.path.join(LESSONS_DIR, section, f"{lesson_id}.json")
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"title": "Dars topilmadi", "content": "Bu dars hali tayyorlanmagan."}

@router.message(F.text == "📚 Grammatika (Sarf va Nahv)")
async def show_grammar(message: Message):
    await message.answer(
        "📚 <b>Grammatika bo'limi</b>\n\n"
        "Arab grammatikasi ikki qismdan iborat:\n"
        "🔤 <b>Sarf</b> — so'z yasalishi va o'zgarishi (12 dars)\n"
        "📐 <b>Nahv</b> — gap qurilishi va i'rob (12 dars)\n\n"
        "Bo'limni tanlang:",
        reply_markup=grammar_sections_kb()
    )

@router.callback_query(F.data == "grammar:sarf")
async def show_sarf(call: CallbackQuery):
    completed = await get_completed_lessons(call.from_user.id)
    await call.message.edit_text(
        "🔤 <b>Sarf — So'z yasalishi</b>\n\n"
        "Darsni tanlang (✅ — tugatilgan):",
        reply_markup=sarf_lessons_kb(completed)
    )
    await call.answer()

@router.callback_query(F.data == "grammar:nahv")
async def show_nahv(call: CallbackQuery):
    completed = await get_completed_lessons(call.from_user.id)
    await call.message.edit_text(
        "📐 <b>Nahv — Gap qurilishi</b>\n\n"
        "Darsni tanlang (✅ — tugatilgan):",
        reply_markup=nahv_lessons_kb(completed)
    )
    await call.answer()

@router.callback_query(F.data.startswith("lesson:"))
async def show_lesson(call: CallbackQuery):
    lesson_id = call.data.split(":")[1]
    lesson = load_lesson(lesson_id)
    completed = await get_completed_lessons(call.from_user.id)
    text = f"📖 <b>{lesson['title']}</b>\n\n{lesson['content']}"
    await call.message.edit_text(text, reply_markup=lesson_nav_kb(lesson_id, is_done=lesson_id in completed))
    await call.answer()

@router.callback_query(F.data.startswith("done:"))
async def lesson_done(call: CallbackQuery):
    lesson_id = call.data.split(":")[1]
    await mark_lesson_done(call.from_user.id, lesson_id)
    await call.message.edit_reply_markup(reply_markup=lesson_nav_kb(lesson_id, is_done=True))
    await call.answer("✅ Dars tugatildi! Barakalla!", show_alert=True)

@router.callback_query(F.data == "grammar_back")
async def grammar_back(call: CallbackQuery):
    await call.message.edit_text(
        "📚 <b>Grammatika bo'limi</b>\n\nBo'limni tanlang:",
        reply_markup=grammar_sections_kb()
    )
    await call.answer()

@router.callback_query(F.data == "main_menu")
async def cb_main_menu(call: CallbackQuery):
    await call.message.answer("🏠 Bosh menyu:", reply_markup=main_menu_kb())
    await call.answer()
