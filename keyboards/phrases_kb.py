from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

PHRASE_TOPICS = [
    ("👋 Salomlashish va tanishuv", "greeting"),
    ("🕌 Duolar va odob iboralari", "dua"),
    ("🛒 Kundalik hayot", "daily"),
    ("🏫 Dars va o'qishda", "study"),
]

def phrases_topics_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for name, tid in PHRASE_TOPICS:
        builder.button(text=name, callback_data=f"phrase:{tid}")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()

def phrase_detail_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="◀️ Bo'limlar", callback_data="phrase_back")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(2)
    return builder.as_markup()
