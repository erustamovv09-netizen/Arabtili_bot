from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from keyboards.alphabet_kb import alphabet_list_kb, letter_detail_kb, ARABIC_LETTERS

router = Router()

LETTER_DATA = {
    "alef": {
        "arab": "أ / ا",
        "nomi": "Alef",
        "bosh": "أ",
        "orta": "ـا",
        "oxir": "ـا",
        "harakat": "أَ (a), إِ (i), أُ (u), أْ (sukun)",
        "misol": "أَب (ab) — ota"
    },
    "ba": {
        "arab": "ب",
        "nomi": "Ba",
        "bosh": "بـ",
        "orta": "ـبـ",
        "oxir": "ـب",
        "harakat": "بَ (ba), بِ (bi), بُ (bu), بْ (b — sukun)",
        "misol": "بَيْت (bayt) — uy"
    },
    "ta": {
        "arab": "ت",
        "nomi": "Ta",
        "bosh": "تـ",
        "orta": "ـتـ",
        "oxir": "ـت",
        "harakat": "تَ (ta), تِ (ti), تُ (tu), تْ (t — sukun)",
        "misol": "تَمْر (tamr) — xurmo"
    },
    "tha": {
        "arab": "ث",
        "nomi": "Tha",
        "bosh": "ثـ",
        "orta": "ـثـ",
        "oxir": "ـث",
        "harakat": "ثَ (tha), ثِ (thi), ثُ (thu)",
        "misol": "ثَلَاثَة (thalatha) — uch"
    },
    "jeem": {
        "arab": "ج",
        "nomi": "Jeem",
        "bosh": "جـ",
        "orta": "ـجـ",
        "oxir": "ـج",
        "harakat": "جَ (ja), جِ (ji), جُ (ju)",
        "misol": "جَمَل (jamal) — tuya"
    },
    "ha": {
        "arab": "ح",
        "nomi": "Ha (bo'g'izdan)",
        "bosh": "حـ",
        "orta": "ـحـ",
        "oxir": "ـح",
        "harakat": "حَ (ha), حِ (hi), حُ (hu)",
        "misol": "حَلِيب (halib) — sut"
    },
    "kha": {
        "arab": "خ",
        "nomi": "Kha",
        "bosh": "خـ",
        "orta": "ـخـ",
        "oxir": "ـخ",
        "harakat": "خَ (kha), خِ (khi), خُ (khu)",
        "misol": "خُبْز (khubz) — non"
    },
    "dal": {
        "arab": "د",
        "nomi": "Dal",
        "bosh": "د",
        "orta": "ـد",
        "oxir": "ـد",
        "harakat": "دَ (da), دِ (di), دُ (du)",
        "misol": "دَرْس (dars) — dars"
    },
    "dhal": {
        "arab": "ذ",
        "nomi": "Dhal",
        "bosh": "ذ",
        "orta": "ـذ",
        "oxir": "ـذ",
        "harakat": "ذَ (dha), ذِ (dhi), ذُ (dhu)",
        "misol": "ذَهَب (dhahab) — oltin"
    },
    "ra": {
        "arab": "ر",
        "nomi": "Ra",
        "bosh": "ر",
        "orta": "ـر",
        "oxir": "ـر",
        "harakat": "رَ (ra), رِ (ri), رُ (ru)",
        "misol": "رَجُل (rajul) — erkak"
    },
    "zay": {
        "arab": "ز",
        "nomi": "Zay",
        "bosh": "ز",
        "orta": "ـز",
        "oxir": "ـز",
        "harakat": "زَ (za), زِ (zi), زُ (zu)",
        "misol": "زَيْت (zayt) — yog'"
    },
    "seen": {
        "arab": "س",
        "nomi": "Seen",
        "bosh": "سـ",
        "orta": "ـسـ",
        "oxir": "ـس",
        "harakat": "سَ (sa), سِ (si), سُ (su)",
        "misol": "سَمَاء (sama') — osmon"
    },
    "sheen": {
        "arab": "ش",
        "nomi": "Sheen",
        "bosh": "شـ",
        "orta": "ـشـ",
        "oxir": "ـش",
        "harakat": "شَ (sha), شِ (shi), شُ (shu)",
        "misol": "شَمْس (shams) — quyosh"
    },
    "sad": {
        "arab": "ص",
        "nomi": "Sad (og'ir)",
        "bosh": "صـ",
        "orta": "ـصـ",
        "oxir": "ـص",
        "harakat": "صَ (sa), صِ (si), صُ (su)",
        "misol": "صَبْر (sabr) — sabr"
    },
    "dad": {
        "arab": "ض",
        "nomi": "Dad",
        "bosh": "ضـ",
        "orta": "ـضـ",
        "oxir": "ـض",
        "harakat": "ضَ (da), ضِ (di), ضُ (du)",
        "misol": "ضَوْء (daw') — nur"
    },
    "ta2": {
        "arab": "ط",
        "nomi": "Ta (og'ir)",
        "bosh": "طـ",
        "orta": "ـطـ",
        "oxir": "ـط",
        "harakat": "طَ (ta), طِ (ti), طُ (tu)",
        "misol": "طَالِب (talib) — talaba"
    },
    "dha": {
        "arab": "ظ",
        "nomi": "Dha (og'ir)",
        "bosh": "ظـ",
        "orta": "ـظـ",
        "oxir": "ـظ",
        "harakat": "ظَ (dha), ظِ (dhi), ظُ (dhu)",
        "misol": "ظُهْر (zuhr) — peshin"
    },
    "ayn": {
        "arab": "ع",
        "nomi": "'Ayn",
        "bosh": "عـ",
        "orta": "ـعـ",
        "oxir": "ـع",
        "harakat": "عَ ('a), عِ ('i), عُ ('u)",
        "misol": "عِلْم ('ilm) — ilm"
    },
    "ghayn": {
        "arab": "غ",
        "nomi": "Ghayn",
        "bosh": "غـ",
        "orta": "ـغـ",
        "oxir": "ـغ",
        "harakat": "غَ (gha), غِ (ghi), غُ (ghu)",
        "misol": "غُرْفَة (ghurfa) — xona"
    },
    "fa": {
        "arab": "ف",
        "nomi": "Fa",
        "bosh": "فـ",
        "orta": "ـفـ",
        "oxir": "ـف",
        "harakat": "فَ (fa), فِ (fi), فُ (fu)",
        "misol": "فَهْم (fahm) — tushunish"
    },
    "qaf": {
        "arab": "ق",
        "nomi": "Qaf",
        "bosh": "قـ",
        "orta": "ـقـ",
        "oxir": "ـق",
        "harakat": "قَ (qa), قِ (qi), قُ (qu)",
        "misol": "قَمَر (qamar) — oy"
    },
    "kaf": {
        "arab": "ك",
        "nomi": "Kaf",
        "bosh": "كـ",
        "orta": "ـكـ",
        "oxir": "ـك",
        "harakat": "كَ (ka), كِ (ki), كُ (ku)",
        "misol": "كِتَاب (kitab) — kitob"
    },
    "lam": {
        "arab": "ل",
        "nomi": "Lam",
        "bosh": "لـ",
        "orta": "ـلـ",
        "oxir": "ـل",
        "harakat": "لَ (la), لِ (li), لُ (lu)",
        "misol": "لَيْل (layl) — kecha"
    },
    "meem": {
        "arab": "م",
        "nomi": "Meem",
        "bosh": "مـ",
        "orta": "ـمـ",
        "oxir": "ـم",
        "harakat": "مَ (ma), مِ (mi), مُ (mu)",
        "misol": "مَدْرَسَة (madrasa) — maktab"
    },
    "nun": {
        "arab": "ن",
        "nomi": "Nun",
        "bosh": "نـ",
        "orta": "ـنـ",
        "oxir": "ـن",
        "harakat": "نَ (na), نِ (ni), نُ (nu)",
        "misol": "نَهْر (nahr) — daryo"
    },
    "ha2": {
        "arab": "ه",
        "nomi": "Ha",
        "bosh": "هـ",
        "orta": "ـهـ",
        "oxir": "ـه",
        "harakat": "هَ (ha), هِ (hi), هُ (hu)",
        "misol": "هَوَاء (hawa') — havo"
    },
    "waw": {
        "arab": "و",
        "nomi": "Waw",
        "bosh": "و",
        "orta": "ـو",
        "oxir": "ـو",
        "harakat": "وَ (wa), وِ (wi), وُ (wu)",
        "misol": "وَلَد (walad) — bola"
    },
    "ya": {
        "arab": "ي",
        "nomi": "Ya",
        "bosh": "يـ",
        "orta": "ـيـ",
        "oxir": "ـي",
        "harakat": "يَ (ya), يِ (yi), يُ (yu)",
        "misol": "يَوْم (yawm) — kun"
    },
}

@router.message(F.text == "🔤 Alifbo va harakatlar")
async def show_alphabet(message: Message):
    await message.answer(
        "🔤 <b>Arab alifbosi — 28 harf</b>\n\n"
        "Harf tanlang va uning to'liq ma'lumotini ko'ring:",
        reply_markup=alphabet_list_kb()
    )

@router.callback_query(F.data.startswith("letter:"))
async def show_letter(call: CallbackQuery):
    code = call.data.split(":")[1]
    data = LETTER_DATA.get(code)
    if not data:
        await call.answer("Harf topilmadi!", show_alert=True)
        return
    text = (
        f"<b>🔤 Harf: {data['arab']} — {data['nomi']}</b>\n\n"
        f"📌 <b>Shakllari:</b>\n"
        f"  🔹 Bosh (mustaqil): {data['bosh']}\n"
        f"  🔹 O'rta: {data['orta']}\n"
        f"  🔹 Oxir: {data['oxir']}\n\n"
        f"🎵 <b>Harakatlar bilan o'qilishi:</b>\n{data['harakat']}\n\n"
        f"💡 <b>Misol so'z:</b> {data['misol']}"
    )
    await call.message.edit_text(text, reply_markup=letter_detail_kb())
    await call.answer()

@router.callback_query(F.data == "alphabet_harakat")
async def show_harakat_guide(call: CallbackQuery):
    text = (
        "🎵 <b>Arab tili harakatlari va belgilari</b>\n\n"
        "<b>1️⃣ Asosiy qisqa unlilar (Harakatlar):</b>\n"
        "• <b>Fatha ( ـَ )</b> — harf ustiga qo‘yiladi, <b>«a»</b> tovushini beradi: بَ (ba)\n"
        "• <b>Kasra ( ـِ )</b> — harf ostiga qo‘yiladi, <b>«i»</b> tovushini beradi: بِ (bi)\n"
        "• <b>Damma ( ـُ )</b> — harf ustiga qo‘yiladi, <b>«u»</b> tovushini beradi: بُ (bu)\n\n"
        "<b>2️⃣ Sukun ( ـْ ):</b>\n"
        "• Harfning unlisiz (yopiq) o‘qilishini bildiradi: بْ (b), مَنْ (man)\n\n"
        "<b>3️⃣ Tanvin (qo‘sh harakatlar):</b>\n"
        "• <b>Tanvin fatha ( ـً )</b> — «an»: كِتَابًا (kitaban)\n"
        "• <b>Tanvin kasra ( ـٍ )</b> — «in»: كِتَابٍ (kitabin)\n"
        "• <b>Tanvin damma ( ـٌ )</b> — «un»: كِتَابٌ (kitabun)\n\n"
        "<b>4️⃣ Tashdid / Shadda ( ـّ ):</b>\n"
        "• Harfni ikkilantirib (cho‘zib) o‘qish belgisi: مُعَلِّم (mu'allim)"
    )
    await call.message.edit_text(text, reply_markup=letter_detail_kb())
    await call.answer()

@router.callback_query(F.data == "alphabet_back")
async def alphabet_back(call: CallbackQuery):
    await call.message.edit_text(
        "🔤 <b>Arab alifbosi — 28 harf</b>\n\nHarf tanlang:",
        reply_markup=alphabet_list_kb()
    )
    await call.answer()
