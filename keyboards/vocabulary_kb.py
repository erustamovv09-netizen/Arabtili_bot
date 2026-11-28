from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

VOCAB_TOPICS = [
    ("🏠 Uy-ro'zg'or", "home"),
    ("👨‍👩‍👧 Oila", "family"),
    ("🍎 Ovqat va meva", "food"),
    ("🕌 Din atamalari", "religion"),
    ("🌍 Tabiat", "nature"),
    ("💼 Kasb-kor", "profession"),
    ("🔢 Raqamlar", "numbers"),
    ("🎨 Ranglar", "colors"),
    ("🕐 Vaqt va kunlar", "time"),
    ("🏫 Maktab va ilm", "school"),
    ("🫀 Inson tanasi", "body"),
    ("🚗 Transport", "transport"),
    ("🏙️ Shahar", "city"),
    ("✨ Sifatlar", "adjectives"),
    ("⚡ Fe'llar", "verbs"),
    ("💊 Sog'liq va tibbiyot", "health"),
]

def vocab_topics_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for name, tid in VOCAB_TOPICS:
        builder.button(text=name, callback_data=f"vocab:{tid}")
    builder.adjust(2)
    builder.row(InlineKeyboardButton(text="🔀 Tasodifiy so'z", callback_data="vocab_random"))
    builder.row(InlineKeyboardButton(text="🏠 Bosh menyu", callback_data="main_menu"))
    return builder.as_markup()

def vocab_card_kb(topic: str, word_index: int, total: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    if word_index > 0:
        builder.button(text="◀️ Oldingi", callback_data=f"vcard:{topic}:{word_index - 1}")
    if word_index < total - 1:
        builder.button(text="Keyingi ▶️", callback_data=f"vcard:{topic}:{word_index + 1}")
    builder.button(text="🔀 Tasodifiy", callback_data="vocab_random")
    builder.button(text="◀️ Mavzular", callback_data="vocab_back")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(2)
    return builder.as_markup()
