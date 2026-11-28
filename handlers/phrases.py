from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from keyboards.phrases_kb import phrases_topics_kb, phrase_detail_kb

router = Router()

PHRASES = {
    "greeting": {
        "title": "👋 Salomlashish va tanishuv",
        "items": [
            ("السَّلَامُ عَلَيْكُمْ", "Assalamu alaykum", "Sizga tinchlik bo'lsin"),
            ("وَعَلَيْكُمُ السَّلَامُ", "Wa alaykumus-salam", "Sizga ham tinchlik bo'lsin"),
            ("صَبَاحُ الْخَيْرِ", "Sabahul-khayr", "Xayrli tong!"),
            ("مَسَاءُ الْخَيْرِ", "Masa'ul-khayr", "Xayrli kech!"),
            ("كَيْفَ حَالُكَ؟", "Kayfa haluka?", "Ahvolingiz qanday?"),
            ("بِخَيْرٍ، الْحَمْدُ لِلَّهِ", "Bikhayrin, alhamdulillah", "Yaxshi, Allohga shukr"),
            ("مَا اسْمُكَ؟", "Masmuka?", "Ismingiz nima?"),
            ("اِسْمِي إِيلْشُود", "Ismi Elshod", "Ismim Elshod"),
            ("تَشَرَّفْنَا", "Tasharrafna", "Tanishganimdan xursandman"),
            ("مَعَ السَّلَامَةِ", "Ma'as-salama", "Xayr, omon bo'ling"),
        ],
    },
    "dua": {
        "title": "🕌 Duolar va odob iboralari",
        "items": [
            ("بِسْمِ اللَّهِ", "Bismillah", "Allohning nomi bilan"),
            ("الْحَمْدُ لِلَّهِ", "Alhamdulillah", "Allohga hamd bo'lsin"),
            ("إِنْ شَاءَ اللَّهُ", "In sha'a Allah", "Alloh xohlasa"),
            ("مَا شَاءَ اللَّهُ", "Ma sha'a Allah", "Allohning xohishi bilan (tahsin)"),
            ("جَزَاكَ اللَّهُ خَيْرًا", "Jazakallahu khayran", "Alloh sizni yaxshilik bilan mukofotlasin"),
            ("بَارَكَ اللَّهُ فِيكَ", "Barakallahu fik", "Alloh sizga baraka bersin"),
            ("عَفْوًا", "'Afwan", "Arzimaydi / Kechirasiz"),
            ("شُكْرًا جَزِيلًا", "Shukran jazilan", "Katta rahmat"),
            ("مِنْ فَضْلِكَ", "Min fadlik", "Iltimos / Marhamat qilib"),
        ],
    },
    "daily": {
        "title": "🛒 Kundalik hayot",
        "items": [
            ("أَيْنَ ...؟", "Ayna ...?", "... qayerda?"),
            ("بِكَمْ هَذَا؟", "Bikam hadha?", "Bu qancha turadi?"),
            ("أُرِيدُ مَاءً", "Uridu ma'an", "Suv xohlayman"),
            ("هَذَا جَمِيلٌ جِدًّا", "Hadha jamilun jiddan", "Bu juda chiroyli"),
            ("لَا بَأْسَ", "La ba'sa", "Zarari yo'q / Hammasi joyida"),
            ("أَنَا مُتْعَبٌ", "Ana mut'abun", "Men charchadim"),
            ("اِنْتَظِرْ قَلِيلًا", "Intazir qalilan", "Biroz kuting"),
            ("تَفَضَّلْ", "Tafaddal", "Marhamat (kiravering / oling)"),
        ],
    },
    "study": {
        "title": "🏫 Dars va o'qishda",
        "items": [
            ("فَهِمْتُ", "Fahimtu", "Tushundim"),
            ("لَمْ أَفْهَمْ", "Lam afham", "Tushunmadim"),
            ("أَعِدْ مِنْ فَضْلِكَ", "A'id min fadlik", "Iltimos, qaytaring"),
            ("مَا مَعْنَى هَذَا؟", "Ma ma'na hadha?", "Buning ma'nosi nima?"),
            ("اِفْتَحِ الْكِتَابَ", "Iftahil-kitab", "Kitobni oching"),
            ("اُكْتُبْ فِي الدَّفْتَرِ", "Uktub fid-daftar", "Daftarga yozing"),
            ("أَنَا أَتَعَلَّمُ الْعَرَبِيَّةَ", "Ana ata'allamul-'arabiyya", "Men arab tilini o'rganyapman"),
        ],
    },
}

@router.message(F.text == "💬 Kundalik iboralar")
async def show_phrases_menu(message: Message):
    await message.answer(
        "💬 <b>Kundalik iboralar (Muhovara)</b>\n\n"
        "Mavzuni tanlang va tayyor arabcha iboralarni o'rganing:",
        reply_markup=phrases_topics_kb()
    )

@router.callback_query(F.data.startswith("phrase:"))
async def show_phrase_topic(call: CallbackQuery):
    topic = call.data.split(":")[1]
    data = PHRASES.get(topic)
    if not data:
        await call.answer("Bo'lim topilmadi!", show_alert=True)
        return
    lines = [f"💬 <b>{data['title']}</b>\n"]
    for i, (arab, tr, uzb) in enumerate(data["items"], 1):
        lines.append(f"{i}. <b>{arab}</b>\n   🔊 [{tr}] — {uzb}")
    await call.message.edit_text("\n\n".join(lines), reply_markup=phrase_detail_kb())
    await call.answer()

@router.callback_query(F.data == "phrase_back")
async def phrase_back(call: CallbackQuery):
    await call.message.edit_text(
        "💬 <b>Kundalik iboralar (Muhovara)</b>\n\nMavzuni tanlang:",
        reply_markup=phrases_topics_kb()
    )
    await call.answer()
