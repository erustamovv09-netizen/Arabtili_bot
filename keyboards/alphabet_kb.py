from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

ARABIC_LETTERS = [
    ("أ", "alef"), ("ب", "ba"), ("ت", "ta"), ("ث", "tha"),
    ("ج", "jeem"), ("ح", "ha"), ("خ", "kha"), ("د", "dal"),
    ("ذ", "dhal"), ("ر", "ra"), ("ز", "zay"), ("س", "seen"),
    ("ش", "sheen"), ("ص", "sad"), ("ض", "dad"), ("ط", "ta2"),
    ("ظ", "dha"), ("ع", "ayn"), ("غ", "ghayn"), ("ف", "fa"),
    ("ق", "qaf"), ("ك", "kaf"), ("ل", "lam"), ("م", "meem"),
    ("ن", "nun"), ("ه", "ha2"), ("و", "waw"), ("ي", "ya"),
]

def alphabet_list_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for letter, code in ARABIC_LETTERS:
        builder.button(text=letter, callback_data=f"letter:{code}")
    builder.adjust(7)
    builder.row(InlineKeyboardButton(text="🎵 Harakatlar va belgilar", callback_data="alphabet_harakat"))
    builder.row(InlineKeyboardButton(text="🏠 Bosh menyu", callback_data="main_menu"))
    return builder.as_markup()

def letter_detail_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="◀️ Orqaga", callback_data="alphabet_back")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(2)
    return builder.as_markup()
