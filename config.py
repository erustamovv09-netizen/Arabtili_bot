import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "").strip()
ADMIN_ID: int = int(os.getenv("ADMIN_ID") or "8273165378")

if not BOT_TOKEN or BOT_TOKEN == "your_bot_token_here":
    raise ValueError("BOT_TOKEN .env faylida ko'rsatilmagan!")
