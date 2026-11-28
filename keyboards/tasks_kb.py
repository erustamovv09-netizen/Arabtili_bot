from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

TASK_CATEGORIES = [
    ("✍️ Yozma tarjima mashqi (50 ta baza)", "translate"),
    ("🧩 Gapni to'ldirish — Nahv (25 ta baza)", "fill_nahv"),
    ("🔄 Fe'l tuslash — Sarf (25 ta baza)", "conjugate"),
    ("🔤 Harakat va o'qish mashqi (25 ta baza)", "reading"),
    ("🧱 Gap tuzish va iboralar (20 ta baza)", "sentence_build"),
    ("⚖️ Antonimlar — Ziddiyatli so'zlar (20 ta baza)", "antonyms"),
]

def tasks_menu_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for name, tid in TASK_CATEGORIES:
        builder.button(text=name, callback_data=f"task_start:{tid}")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()

def task_options_kb(options: list[str], task_type: str, idx: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for i, opt in enumerate(options):
        builder.button(text=opt, callback_data=f"tans:{task_type}:{idx}:{i}")
    builder.adjust(1)
    return builder.as_markup()

def task_next_kb(task_type: str, next_idx: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="Keyingi topshiriq ▶️", callback_data=f"tnext:{task_type}:{next_idx}")
    return builder.as_markup()

def task_typing_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="💡 Yordam (1-harf)", callback_data="task_hint")
    builder.button(text="⏭ O'tkazib yuborish", callback_data="task_skip")
    builder.button(text="🛑 Topshiriqni yakunlash", callback_data="task_cancel")
    builder.adjust(2, 1)
    return builder.as_markup()

def task_finish_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Yana topshiriq bajarish", callback_data="tasks_menu")
    builder.button(text="📊 Natijalarimga o'tish", callback_data="go_results")
    builder.button(text="🏠 Bosh menyu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()
