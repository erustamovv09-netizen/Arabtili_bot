from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu_kb() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton(text="🔤 Alifbo va harakatlar"), KeyboardButton(text="📚 Grammatika (Sarf va Nahv)")],
        [KeyboardButton(text="📖 Lug'at (So'z yodlash)"), KeyboardButton(text="💬 Kundalik iboralar")],
        [KeyboardButton(text="✍️ Topshiriqlar"), KeyboardButton(text="📝 Testlar")],
        [KeyboardButton(text="📊 Mening natijalarim"), KeyboardButton(text="🏆 Reyting")],
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)
