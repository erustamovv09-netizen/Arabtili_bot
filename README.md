# 🕌 Arabcha Ustoz Bot

Arab tilini o'rgatuvchi Telegram bot — @arabtili_ustoz_bot

## 📋 Talablar
- Python 3.11+
- pip

## 🚀 O'rnatish va ishga tushirish

### 1. Repozitoriyni klonlash
```bash
git clone https://github.com/username/arabcha-ustoz-bot.git
cd arabcha-ustoz-bot
```

### 2. Virtual muhit yaratish
```bash
python3 -m venv venv
source venv/bin/activate       # Linux/macOS
venv\Scripts\activate          # Windows
```

### 3. Kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```

### 4. .env faylini sozlash
```bash
cp .env.example .env
```
`.env` faylini oching va `BOT_TOKEN` ni o'z tokeningiz bilan almashtiring:
```
BOT_TOKEN=1234567890:ABCDEFxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
ADMIN_ID=8273165378
```

### 5. Botni ishga tushirish
```bash
python bot.py
```

## 🗂 Loyiha tuzilmasi
```
Arab tili.bot/
├── bot.py              # Asosiy fayl
├── config.py           # Konfiguratsiya
├── requirements.txt    # Bog'liqliklar
├── .env.example        # Namuna .env
├── .gitignore
├── README.md
├── handlers/           # Xabar ishlovchilari
├── keyboards/          # Tugmalar
├── database/           # SQLite bazasi
└── data/lessons/       # Dars mazmuni (JSON)
```

## 👤 Admin buyruqlari
- `/admin` — Statistika ko'rish
- `/broadcast <matn>` — Barchaga xabar yuborish

## 📌 Funksiyalar
- 🔤 Arab alifbosi — 28 ta harf, shakllari va misollari
- 📚 Grammatika — Sarf va Nahv bo'limlari
- 📖 Lug'at — Mavzulashtirilgan so'z kartochialar
- 📝 Testlar — Interaktiv bilim tekshiruvi
- 📊 Natijalar — Shaxsiy progress
