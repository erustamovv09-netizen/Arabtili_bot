from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

SARF_LESSONS = [
    ("1. So'z turkumlari", "sarf_1"),
    ("2. Muzakkar va Muannas", "sarf_2"),
    ("3. Birlik, Ikkilik, Ko'plik", "sarf_3"),
    ("4. Moziy fe'li", "sarf_4"),
    ("5. Muzori' fe'li", "sarf_5"),
    ("6. Amr fe'li (Buyruq)", "sarf_6"),
    ("7. Olmoshlar (Zamirlar)", "sarf_7"),
    ("8. Inkor fe'llari (Lam va La)", "sarf_8"),
    ("9. So'z o'zaklari va vaznlar", "sarf_9"),
    ("10. Sifat va Ism faol/maf'ul", "sarf_10"),
    ("11. Masdar (harakat nomi)", "sarf_11"),
    ("12. Sonlar va sana", "sarf_12"),
]

NAHV_LESSONS = [
    ("1. Izofa birikmasi", "nahv_1"),
    ("2. Mubtado va Xabar", "nahv_2"),
    ("3. Fe'lli gap", "nahv_3"),
    ("4. Sifat birikmasi", "nahv_4"),
    ("5. Ko'chirma gap", "nahv_5"),
    ("6. Jarr harflari (Predlog)", "nahv_6"),
    ("7. So'roq gaplar", "nahv_7"),
    ("8. İnna va opa-singillari", "nahv_8"),
    ("9. Kana va opa-singillari", "nahv_9"),
    ("10. Hol (Holat ravishi)", "nahv_10"),
    ("11. Shart gaplari", "nahv_11"),
    ("12. I'rob — So'z holatlari", "nahv_12"),
]

def grammar_sections_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🔤 Sarf (So'z yasalishi — 12 dars)", callback_data="grammar:sarf")
    builder.button(text="📐 Nahv (Gap qurilishi — 12 dars)", callback_data="grammar:nahv")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()

def _lessons_kb(lessons: list[tuple[str, str]], completed: set[str]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for name, lid in lessons:
        prefix = "✅ " if lid in completed else ""
        builder.button(text=f"{prefix}{name}", callback_data=f"lesson:{lid}")
    builder.button(text="◀️ Orqaga", callback_data="grammar_back")
    builder.adjust(1)
    return builder.as_markup()

def sarf_lessons_kb(completed: set[str] | None = None) -> InlineKeyboardMarkup:
    return _lessons_kb(SARF_LESSONS, completed or set())

def nahv_lessons_kb(completed: set[str] | None = None) -> InlineKeyboardMarkup:
    return _lessons_kb(NAHV_LESSONS, completed or set())

def lesson_nav_kb(lesson_id: str, is_done: bool = False) -> InlineKeyboardMarkup:
    section = lesson_id.split("_")[0]
    builder = InlineKeyboardBuilder()
    done_text = "✅ Tugatilgan" if is_done else "✅ Darsni tugatdim"
    builder.button(text=done_text, callback_data=f"done:{lesson_id}")
    builder.button(text="◀️ Darslar ro'yxati", callback_data=f"grammar:{section}")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()
