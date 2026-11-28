from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

TEST_TOPICS = [
    ("🔤 Alifbo va harakatlar (30 ta baza)", "alpha_test"),
    ("📚 Sarf testi (30 ta baza)", "sarf_test"),
    ("📐 Nahv testi (30 ta baza)", "nahv_test"),
    ("📖 Lug'at testi (40 ta baza)", "vocab_test"),
    ("💬 Kundalik iboralar testi (25 ta baza)", "phrases_test"),
    ("🕌 Qiroat va imlo testi (25 ta baza)", "tajvid_read_test"),
    ("🌟 Umumiy imtihon (180 tadan 15 savol)", "mixed_test"),
]

def test_topics_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for name, tid in TEST_TOPICS:
        builder.button(text=name, callback_data=f"test_start:{tid}")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()

def test_answers_kb(options: list, q_index: int, topic: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for i, option in enumerate(options):
        builder.button(text=option, callback_data=f"answer:{topic}:{q_index}:{i}")
    builder.adjust(1)
    return builder.as_markup()

def test_next_kb(topic: str, q_index: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="Keyingi savol ▶️", callback_data=f"test_next:{topic}:{q_index}")
    return builder.as_markup()

def test_finish_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Yana test ishlash", callback_data="tests_menu")
    builder.button(text="📊 Natijalarimga o'tish", callback_data="go_results")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()
