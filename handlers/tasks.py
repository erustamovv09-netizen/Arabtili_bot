import random
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboards.tasks_kb import (
    tasks_menu_kb,
    task_options_kb,
    task_next_kb,
    task_typing_kb,
    task_finish_kb,
)
from database.db import save_task_result, save_session, load_session, delete_session

router = Router()


class TaskState(StatesGroup):
    typing_answer = State()


MENU_BUTTONS = {
    "🔤 Alifbo va harakatlar",
    "📚 Grammatika (Sarf va Nahv)",
    "📖 Lug'at (So'z yodlash)",
    "💬 Kundalik iboralar",
    "✍️ Topshiriqlar",
    "📝 Testlar",
    "📊 Mening natijalarim",
    "🏆 Reyting",
    "🏠 Bosh menyu",
}

TRANSLATE_TASKS = [
    {"prompt": "بَيْت", "tr": "bayt", "answers": ["uy", "xonadon"], "display": "uy"},
    {"prompt": "كِتَاب", "tr": "kitab", "answers": ["kitob"], "display": "kitob"},
    {"prompt": "مَدْرَسَة", "tr": "madrasa", "answers": ["maktab"], "display": "maktab"},
    {"prompt": "مَاء", "tr": "ma'", "answers": ["suv"], "display": "suv"},
    {"prompt": "قَلَم", "tr": "qalam", "answers": ["qalam", "ruchka"], "display": "qalam"},
    {"prompt": "شَمْس", "tr": "shams", "answers": ["quyosh"], "display": "quyosh"},
    {"prompt": "قَمَر", "tr": "qamar", "answers": ["oy"], "display": "oy"},
    {"prompt": "مَسْجِد", "tr": "masjid", "answers": ["masjid"], "display": "masjid"},
    {"prompt": "طَالِب", "tr": "talib", "answers": ["talaba", "o'quvchi", "oquvchi"], "display": "talaba"},
    {"prompt": "مُعَلِّم", "tr": "mu'allim", "answers": ["o'qituvchi", "oqituvchi", "ustoz", "muallim"], "display": "o'qituvchi"},
    {"prompt": "خُبْز", "tr": "khubz", "answers": ["non"], "display": "non"},
    {"prompt": "جَبَل", "tr": "jabal", "answers": ["tog'", "tog"], "display": "tog'"},
    {"prompt": "بَاب", "tr": "bab", "answers": ["eshik", "darvoza"], "display": "eshik"},
    {"prompt": "نَافِذَة", "tr": "nafiza", "answers": ["deraza", "oyna"], "display": "deraza"},
    {"prompt": "كُرْسِيّ", "tr": "kursiyy", "answers": ["stul", "kursi"], "display": "stul"},
    {"prompt": "طَاوِلَة", "tr": "tawila", "answers": ["stol"], "display": "stol"},
    {"prompt": "غُرْفَة", "tr": "gurfa", "answers": ["xona"], "display": "xona"},
    {"prompt": "مَطْبَخ", "tr": "matbakh", "answers": ["oshxona"], "display": "oshxona"},
    {"prompt": "حَدِيقَة", "tr": "hadiqa", "answers": ["bog'", "bog", "gulzor"], "display": "bog'"},
    {"prompt": "شَجَرَة", "tr": "shajara", "answers": ["daraxt"], "display": "daraxt"},
    {"prompt": "زَهْرَة", "tr": "zahra", "answers": ["gul"], "display": "gul"},
    {"prompt": "بَحْر", "tr": "bahr", "answers": ["dengiz"], "display": "dengiz"},
    {"prompt": "نَهْر", "tr": "nahr", "answers": ["daryo"], "display": "daryo"},
    {"prompt": "سَمَاء", "tr": "sama'", "answers": ["osmon"], "display": "osmon"},
    {"prompt": "أَرْض", "tr": "ard", "answers": ["yer", "zamin"], "display": "yer"},
    {"prompt": "نَجْم", "tr": "najm", "answers": ["yulduz"], "display": "yulduz"},
    {"prompt": "مَطَر", "tr": "matar", "answers": ["yomg'ir", "yomgir"], "display": "yomg'ir"},
    {"prompt": "أَب", "tr": "ab", "answers": ["ota", "dada"], "display": "ota"},
    {"prompt": "أُمّ", "tr": "umm", "answers": ["ona", "oyi"], "display": "ona"},
    {"prompt": "أَخ", "tr": "akh", "answers": ["aka", "uka", "og'a"], "display": "aka / uka"},
    {"prompt": "أُخْت", "tr": "ukht", "answers": ["opa", "singil"], "display": "opa / singil"},
    {"prompt": "جَدّ", "tr": "jadd", "answers": ["bobo", "buva"], "display": "bobo"},
    {"prompt": "صَدِيق", "tr": "sadiq", "answers": ["do'st", "dost", "o'rtoq", "ortoq"], "display": "do'st"},
    {"prompt": "طَبِيب", "tr": "tabib", "answers": ["shifokor", "doktor", "tabib"], "display": "shifokor"},
    {"prompt": "سَيَّارَة", "tr": "sayyara", "answers": ["mashina", "avtomobil"], "display": "mashina"},
    {"prompt": "قِطَار", "tr": "qitar", "answers": ["poyezd"], "display": "poyezd"},
    {"prompt": "طَائِرَة", "tr": "ta'ira", "answers": ["samolyot", "tayyora"], "display": "samolyot"},
    {"prompt": "سَاعَة", "tr": "sa'a", "answers": ["soat"], "display": "soat"},
    {"prompt": "يَوْم", "tr": "yawm", "answers": ["kun"], "display": "kun"},
    {"prompt": "لَيْل", "tr": "layl", "answers": ["tun", "kecha"], "display": "tun"},
    {"prompt": "صَبَاح", "tr": "sabah", "answers": ["tong", "ertalab"], "display": "tong"},
    {"prompt": "مَسَاء", "tr": "masa'", "answers": ["kechqurun", "oqshom"], "display": "kechqurun"},
    {"prompt": "تُفَّاح", "tr": "tuffah", "answers": ["olma"], "display": "olma"},
    {"prompt": "عِنَب", "tr": "'inab", "answers": ["uzum"], "display": "uzum"},
    {"prompt": "تَمْر", "tr": "tamr", "answers": ["xurmo"], "display": "xurmo"},
    {"prompt": "لَبَن", "tr": "laban", "answers": ["sut", "qatiq"], "display": "sut"},
    {"prompt": "شَاي", "tr": "shay", "answers": ["choy"], "display": "choy"},
    {"prompt": "قَهْوَة", "tr": "qahwa", "answers": ["qahva", "kofe"], "display": "qahva"},
    {"prompt": "عَسَل", "tr": "'asal", "answers": ["asal"], "display": "asal"},
    {"prompt": "مِلْح", "tr": "milh", "answers": ["tuz"], "display": "tuz"},
]

CHOICE_TASKS = {
    "fill_nahv": {
        "title": "🧩 Gapni to'ldirish (Nahv)",
        "items": [
            {"q": "الْبَيْتُ ____ (Uy katta)", "options": ["كَبِيرٌ", "كَبِيرَةٌ", "كَبِيرٍ", "كَبِيرًا"], "answer": 0, "explain": "الْبَيْتُ muzakkar mubtado bo'lgani uchun xabar ham muzakkar rafe' (كَبِيرٌ) bo'ladi."},
            {"q": "الْغُرْفَةُ ____ (Xona chiroyli)", "options": ["جَمِيلٌ", "جَمِيلَةٌ", "جَمِيلَةٍ", "جَمِيلًا"], "answer": 1, "explain": "الْغُرْفَةُ muannas bo'lgani uchun xabar ham muannas (جَمِيلَةٌ) bo'ladi."},
            {"q": "الطَّالِبُ فِي ____ (Talaba maktabda)", "options": ["الْمَدْرَسَةُ", "الْمَدْرَسَةَ", "الْمَدْرَسَةِ", "مَدْرَسَةٌ"], "answer": 2, "explain": "فِي jarr harfidan keyin kelgan ot kasra (الْمَدْرَسَةِ) oladi."},
            {"q": "ذَهَبَ ____ إِلَى الْمَسْجِدِ (Erkak masjidga bordi)", "options": ["الرَّجُلُ", "الرَّجُلَ", "الرَّجُلِ", "رَجُلٍ"], "answer": 0, "explain": "Fe'lli gapda bajaruvchi (fa'il) rafe' (damma — الرَّجُلُ) holatida bo'ladi."},
            {"q": "قَرَأَ الْوَلَدُ ____ (Bola kitobni o'qidi)", "options": ["الْكِتَابُ", "الْكِتَابَ", "الْكِتَابِ", "كِتَابٌ"], "answer": 1, "explain": "To'ldiruvchi (maf'ulun bih) nasb (fatha — الْكِتَابَ) holatida keladi."},
            {"q": "بَابُ ____ (Maktabning eshigi — Izofa)", "options": ["الْمَدْرَسَةُ", "الْمَدْرَسَةَ", "الْمَدْرَسَةِ", "مَدْرَسَةٌ"], "answer": 2, "explain": "Izofada ikkinchi ot (muzof ilayhi) doim jarr (kasra — الْمَدْرَسَةِ) bo'ladi."},
            {"q": "____ طَالِبٌ؟ (Siz talabamisiz?)", "options": ["أَيْنَ", "هَلْ أَنْتَ", "مَتَى", "كَمْ"], "answer": 1, "explain": "«...mi?» so'roq gapi uchun هَلْ ishlatiladi: هَلْ أَنْتَ طَالِبٌ؟"},
            {"q": "____ الْمَسْجِدُ؟ (Masjid qayerda?)", "options": ["مَنْ", "مَا", "أَيْنَ", "كَيْفَ"], "answer": 2, "explain": "أَيْنَ (ayna) — «qayerda?» degan ma'noni bildiradi."},
            {"q": "كِتَابٌ ____ (Yangi kitob — Sifat birikmasi)", "options": ["جَدِيدٌ", "الْجَدِيدُ", "جَدِيدَةٌ", "جَدِيدٍ"], "answer": 0, "explain": "كِتَابٌ nakira va muzakkar bo'lgani uchun sifat ham nakira va muzakkar (جَدِيدٌ) bo'ladi."},
            {"q": "يَا ____! (Ey Muhammad! — Nido)", "options": ["مُحَمَّدٌ", "مُحَمَّدُ", "مُحَمَّدٍ", "مُحَمَّدًا"], "answer": 1, "explain": "يَا dan keyin yakka ot tanvinsiz bitta damma bilan keladi: يَا مُحَمَّدُ!"},
            {"q": "____ كِتَابٌ مُفِيدٌ (Bu foydali kitob)", "options": ["هٰذِهِ", "هٰذَا", "تِلْكَ", "هٰؤُلَاءِ"], "answer": 1, "explain": "كِتَابٌ muzakkar birlik bo'lgani uchun ko'rsatish olmoshi هٰذَا ishlatiladi."},
            {"q": "____ سَيَّارَةٌ جَدِيدَةٌ (Bu yangi mashina)", "options": ["هٰذَا", "ذٰلِكَ", "هٰذِهِ", "هُمْ"], "answer": 2, "explain": "سَيَّارَةٌ muannas birlik (ة bilan tugagan), shuning uchun هٰذِهِ ishlatiladi."},
            {"q": "الْقَلَمُ ____ الطَّاوِلَةِ (Qalam stolning ustida)", "options": ["عَلَى", "مِنْ", "إِلَى", "عَنْ"], "answer": 0, "explain": "عَلَى — «ustida» ma'nosini beruvchi jarr harfidir."},
            {"q": "خَرَجَ الطَّالِبُ ____ الْفَصْلِ (Talaba sinfdan chiqdi)", "options": ["إِلَى", "فِي", "مِنَ", "عَلَى"], "answer": 2, "explain": "مِنْ (ال oldida مِنَ) — «...dan» ma'nosini bildiradi."},
            {"q": "شَرِبْتُ ____ بَارِدًا (Sovuq suv ichdim)", "options": ["مَاءٌ", "مَاءً", "مَاءٍ", "الْمَاءُ"], "answer": 1, "explain": "Maf'ulun bih (to'ldiruvchi) nasb holatida keladi: مَاءً."},
            {"q": "كَتَبَ الْمُعَلِّمُ بِـ____ (O'qituvchi qalam bilan yozdi)", "options": ["الْقَلَمُ", "الْقَلَمَ", "الْقَلَمِ", "قَلَمٌ"], "answer": 2, "explain": "بِ jarr harfidan keyin ot kasra oladi: بِالْقَلَمِ."},
            {"q": "الْمَدْرَسَةُ ____ الْبَيْتِ (Maktab uyning oldida)", "options": ["أَمَامَ", "فِي", "مِنْ", "عَلَى"], "answer": 0, "explain": "أَمَامَ — «oldida» degan makon zarfidir."},
            {"q": "الْقِطُّ ____ الْكُرْسِيِّ (Mushuk stulning ostida)", "options": ["فَوْقَ", "تَحْتَ", "بَيْنَ", "عِنْدَ"], "answer": 1, "explain": "تَحْتَ — «ostida» ma'nosini bildiradi."},
            {"q": "إِنَّ ____ غَفُورٌ رَحِيمٌ (Albatta Alloh mag'firatli va rahmlidir)", "options": ["اللّٰهُ", "اللّٰهَ", "اللّٰهِ", "اللّٰهْ"], "answer": 1, "explain": "إِنَّ o'z ismini nasb (fatha) qiladi: إِنَّ اللّٰهَ."},
            {"q": "كَانَ ____ مَفْتُوحًا (Eshik ochiq edi)", "options": ["الْبَابَ", "الْبَابِ", "الْبَابُ", "بَابٍ"], "answer": 2, "explain": "كَانَ o'z ismini rafe' (damma) holatida qoldiradi: كَانَ الْبَابُ."},
            {"q": "الْمَسْجِدُ الْكَبِيرُ ____ (Katta masjid chiroyli)", "options": ["جَمِيلٌ", "جَمِيلَةٌ", "جَمِيلًا", "جَمِيلٍ"], "answer": 0, "explain": "الْمَسْجِدُ muzakkar mubtado, الْكَبِيرُ uning sifati, جَمِيلٌ esa xabari."},
            {"q": "____ حَالُكَ؟ (Ahvolingiz qanday?)", "options": ["مَتَى", "أَيْنَ", "كَيْفَ", "مَاذَا"], "answer": 2, "explain": "كَيْفَ — «qanday?» degan so'roq so'zidir."},
            {"q": "هٰؤُلَاءِ ____ مُجْتَهِدُونَ (Bular tirishqoq talabalardir)", "options": ["طَالِبٌ", "طَالِبَانِ", "طُلَّابٌ", "طَالِبَةٌ"], "answer": 2, "explain": "هٰؤُلَاءِ ko'plik uchun ishlatiladi, shuning uchun xabar ham ko'plik (طُلَّابٌ) bo'ladi."},
            {"q": "الْبِنْتُ تَقْرَأُ ____ (Qiz kitobni o'qiyapti)", "options": ["الْكِتَابُ", "الْكِتَابَ", "الْكِتَابِ", "كِتَابٌ"], "answer": 1, "explain": "تَقْرَأُ fe'lining to'ldiruvchisi nasb (fatha) oladi: الْكِتَابَ."},
            {"q": "صَدِيقُ ____ ذَكِيٌّ (Akamning do'sti aqlli — Izofa)", "options": ["أَخِي", "أَخُو", "أَخَا", "أَخٌ"], "answer": 0, "explain": "Izofada muzof ilayhi jarr bo'ladi, ـِي qo'shilganda أَخِي ko'rinishida keladi."},
        ],
    },
    "conjugate": {
        "title": "🔄 Fe'l tuslash (Sarf)",
        "items": [
            {"q": "أَنَا ____ (Men yozdim — Moziy, كَتَبَ)", "options": ["كَتَبْتُ", "كَتَبْتَ", "كَتَبَ", "كَتَبْنَا"], "answer": 0, "explain": "Men (أَنَا) uchun moziy fe'l oxiriga تُ qo'shiladi: كَتَبْتُ."},
            {"q": "نَحْنُ ____ (Biz yozdik — Moziy, كَتَبَ)", "options": ["كَتَبُوا", "كَتَبْنَا", "كَتَبْتُمْ", "كَتَبْتُ"], "answer": 1, "explain": "Biz (نَحْنُ) uchun moziy fe'l oxiriga نَا qo'shiladi: كَتَبْنَا."},
            {"q": "هِيَ ____ (U [ayol] yozdi — Moziy, كَتَبَ)", "options": ["كَتَبَ", "كَتَبَتْ", "كَتَبْتِ", "كَتَبْنَ"], "answer": 1, "explain": "U (ayol, birlik) uchun moziyda oxiriga تْ qo'shiladi: كَتَبَتْ."},
            {"q": "أَنَا ____ (Men yozaman — Muzori', يَكْتُبُ)", "options": ["نَكْتُبُ", "تَكْتُبُ", "أَكْتُبُ", "يَكْتُبُ"], "answer": 2, "explain": "Muzori'da «men» uchun fe'l boshiga أ qo'shiladi: أَكْتُبُ."},
            {"q": "نَحْنُ ____ (Biz yozamiz — Muzori', يَكْتُبُ)", "options": ["أَكْتُبُ", "نَكْتُبُ", "يَكْتُبُونَ", "تَكْتُبُ"], "answer": 1, "explain": "Muzori'da «biz» uchun fe'l boshiga ن qo'shiladi: نَكْتُبُ."},
            {"q": "هُمْ ____ (Ular [erkaklar] yozadilar — Muzori')", "options": ["يَكْتُبُ", "يَكْتُبَانِ", "يَكْتُبُونَ", "تَكْتُبُونَ"], "answer": 2, "explain": "III shaxs ko'plik muzakkar: يَكْتُبُونَ."},
            {"q": "أَنْتِ ____ (Sen [ayol] yozasan — Muzori')", "options": ["تَكْتُبُ", "تَكْتُبِينَ", "أَكْتُبُ", "تَكْتُبْنَ"], "answer": 1, "explain": "II shaxs birlik muannas muzori'da ـِينَ qo'shiladi: تَكْتُبِينَ."},
            {"q": "«O'qi!» (erkakka — Amr fe'li, قَرَأَ)", "options": ["اِقْرَأْ", "اُكْتُبْ", "يَقْرَأُ", "قَرَأَ"], "answer": 0, "explain": "قَرَأَ fe'lining amr (buyruq) shakli: اِقْرَأْ."},
            {"q": "«Yozinglar!» (erkaklarga — Amr fe'li, كَتَبَ)", "options": ["اُكْتُبْ", "اُكْتُبِي", "اُكْتُبُوا", "اُكْتُبَا"], "answer": 2, "explain": "Amr ko'plik muzakkar shakli: اُكْتُبُوا."},
            {"q": "«Mening kitobim» — Muttasil olmosh bilan:", "options": ["الْكِتَابِي", "كِتَابِي", "كِتَابُكَ", "كِتَابُنَا"], "answer": 1, "explain": "ـِي («mening») qo'shilganda ال tushib qoladi: كِتَابِي."},
            {"q": "أَنْتَ ____ (Sen [erkak] bording — Moziy, ذَهَبَ)", "options": ["ذَهَبْتُ", "ذَهَبْتَ", "ذَهَبْتِ", "ذَهَبَ"], "answer": 1, "explain": "أَنْتَ uchun moziy fe'l oxiriga تَ qo'shiladi: ذَهَبْتَ."},
            {"q": "أَنْتِ ____ (Sen [ayol] bording — Moziy, ذَهَبَ)", "options": ["ذَهَبْتَ", "ذَهَبَتْ", "ذَهَبْتِ", "ذَهَبْتُ"], "answer": 2, "explain": "أَنْتِ uchun moziy fe'l oxiriga تِ qo'shiladi: ذَهَبْتِ."},
            {"q": "هُمْ ____ (Ular [erkaklar] bordilar — Moziy, ذَهَبَ)", "options": ["ذَهَبَا", "ذَهَبْنَ", "ذَهَبُوا", "ذَهَبْتُمْ"], "answer": 2, "explain": "III shaxs ko'plik muzakkar moziyda وَا (alif fariqa bilan) qo'shiladi: ذَهَبُوا."},
            {"q": "أَنْتُمْ ____ (Sizlar o'tirdingiz — Moziy, جَلَسَ)", "options": ["جَلَسْتُمْ", "جَلَسْنَا", "جَلَسُوا", "جَلَسْتُنَّ"], "answer": 0, "explain": "أَنْتُمْ uchun moziy fe'l oxiriga تُمْ qo'shiladi: جَلَسْتُمْ."},
            {"q": "هُوَ ____ (U ichadi — Muzori', شَرِبَ)", "options": ["أَشْرَبُ", "تَشْرَبُ", "يَشْرَبُ", "نَشْرَبُ"], "answer": 2, "explain": "Muzori'da «u» (erkak) uchun boshiga يَ qo'shiladi: يَشْرَبُ."},
            {"q": "هِيَ ____ (U [ayol] o'qiydi — Muzori', قَرَأَ)", "options": ["يَقْرَأُ", "تَقْرَأُ", "أَقْرَأُ", "نَقْرَأُ"], "answer": 1, "explain": "Muzori'da «u» (ayol) uchun boshiga تَ qo'shiladi: تَقْرَأُ."},
            {"q": "«O'tir!» (ayolga — Amr fe'li, جَلَسَ)", "options": ["اِجْلِسْ", "اِجْلِسِي", "اِجْلِسُوا", "يَجْلِسُ"], "answer": 1, "explain": "Ayol kishiga buyruqda oxiriga ي qo'shiladi: اِجْلِسِي."},
            {"q": "«Och!» (erkakka — Amr fe'li, فَتَحَ)", "options": ["اِفْتَحْ", "اِفْتَحِي", "فَتَحَ", "يَفْتَحُ"], "answer": 0, "explain": "فَتَحَ fe'lining amr shakli: اِفْتَحْ."},
            {"q": "«Sening uying» (erkakka) — Muttasil olmosh:", "options": ["بَيْتِي", "بَيْتُكَ", "بَيْتُكِ", "بَيْتُهُ"], "answer": 1, "explain": "Erkakka «sening» uchun ـكَ qo'shiladi: بَيْتُكَ."},
            {"q": "«Ularning maktabi» (erkaklar):", "options": ["مَدْرَسَتُنَا", "مَدْرَسَتُكُمْ", "مَدْرَسَتُهُمْ", "مَدْرَسَتُهَا"], "answer": 2, "explain": "«Ularning» (muzakkar ko'plik) uchun ـهُمْ qo'shiladi: مَدْرَسَتُهُمْ."},
            {"q": "أَنَا ____ الطَّعَامَ (Men ovqat yedim — Moziy, أَكَلَ)", "options": ["أَكَلْتُ", "أَكَلْتَ", "آكُلُ", "أَكَلَ"], "answer": 0, "explain": "أَكَلَ fe'li أَنَا bilan moziyda أَكَلْتُ bo'ladi."},
            {"q": "نَحْنُ ____ إِلَى الْمَسْجِدِ (Biz masjidga boramiz — Muzori')", "options": ["أَذْهَبُ", "تَذْهَبُ", "نَذْهَبُ", "يَذْهَبُ"], "answer": 2, "explain": "نَحْنُ uchun muzori' boshiga نَ qo'shiladi: نَذْهَبُ."},
            {"q": "«Eshit!» (erkakka — Amr fe'li, سَمِعَ)", "options": ["اِسْمَعْ", "اُسْمُعْ", "يَسْمَعُ", "سَمِعَ"], "answer": 0, "explain": "سَمِعَ — يَسْمَعُ (o'rta harf fatha) fe'lidan amr: اِسْمَعْ."},
            {"q": "هُمَا ____ (U ikkisi bordi — Moziy, ذَهَبَ)", "options": ["ذَهَبُوا", "ذَهَبَا", "ذَهَبَ", "ذَهَبْتُمَا"], "answer": 1, "explain": "III shaxs ikkilik muzakkar moziyda oxiriga ا qo'shiladi: ذَهَبَا."},
            {"q": "«Bizning sinfimiz» — Muttasil olmosh bilan:", "options": ["فَصْلِي", "فَصْلُهُ", "فَصْلُنَا", "فَصْلُكُمْ"], "answer": 2, "explain": "«Bizning» uchun ـنَا qo'shiladi: فَصْلُنَا."},
        ],
    },
    "reading": {
        "title": "🔤 Harakat va o'qish mashqi",
        "items": [
            {"q": "مَدْرَسَةٌ so'zi qanday o'qiladi?", "options": ["madrasatin", "madrasatun", "madrasatan", "madrisatun"], "answer": 1, "explain": "Oxiridagi ٌ — tanvin damma (-un): madrasatun."},
            {"q": "كِتَابًا so'zining oxiri qanday o'qiladi?", "options": ["-an", "-in", "-un", "-a"], "answer": 0, "explain": "Tanvin fatha ( ً ) «-an» deb o'qiladi: kitaban."},
            {"q": "مُعَلِّمٌ so'zida qaysi harf tashdid (ikkilangan)?", "options": ["م", "ع", "ل", "ي"], "answer": 2, "explain": "مُعَلِّمٌ so'zida ل harfi ustida shadda ( ـّ ) bor: mu'allimun."},
            {"q": "بَيْتٌ so'zidagi ي harfida nima belgisi bor?", "options": ["Fatha", "Kasra", "Damma", "Sukun"], "answer": 3, "explain": "بَيْتٌ — يْ ustida sukun ( ـْ ) bor, shuning uchun «baytun» o'qiladi."},
            {"q": "أُخْتٌ so'zi qanday boshlanadi?", "options": ["a (fatha)", "i (kasra)", "u (damma)", "sukun"], "answer": 2, "explain": "أُ ustida damma ( ـُ ) bor: ukhtun (opa/singil)."},
            {"q": "إِسْلَامٌ so'zi qaysi harakat bilan boshlanadi?", "options": ["Fatha (a)", "Kasra (i)", "Damma (u)", "Shadda"], "answer": 1, "explain": "إِ ostida kasra ( ـِ ) bor: Islamun."},
            {"q": "تُفَّاحٌ (olma) so'zida qaysi harf ikkilangan?", "options": ["ت", "ف", "ح", "ا"], "answer": 1, "explain": "فّ ustida shadda bor: tuffahun."},
            {"q": "عِلْمٌ so'zining birinchi harfi qanday o'qiladi?", "options": ["'a", "'i", "'u", "'"], "answer": 1, "explain": "عِ ostida kasra bor: 'ilmun (ilm)."},
            {"q": "جَمَلٌ so'zidagi harakatlar ketma-ketligi:", "options": ["fatha-fatha-tanvin damma", "kasra-fatha-damma", "damma-sukun-fatha", "fatha-sukun-damma"], "answer": 0, "explain": "جَ (fatha), مَ (fatha), لٌ (tanvin damma): jamalun."},
            {"q": "سَمَاءٌ so'zidagi ا harfi qanday vazifa bajaradi?", "options": ["Qisqa unli", "Cho'ziq «a» (mad)", "Sukun", "Shadda"], "answer": 1, "explain": "Fathadan keyin kelgan alif (مَا) tovushni cho'zadi: sama'un."},
            {"q": "الشَّمْسُ so'zida ال qanday o'qiladi?", "options": ["Al-shamsu", "Ash-shamsu", "Il-shamsu", "Shamsu"], "answer": 1, "explain": "ش shamsiy harf bo'lgani uchun ل o'qilmaydi va ش ikkilanadi: ash-shamsu."},
            {"q": "الْقَمَرُ so'zida ال qanday o'qiladi?", "options": ["Aq-qamaru", "Al-qamaru", "Il-qamaru", "Qamaru"], "answer": 1, "explain": "ق qamariy harf bo'lgani uchun ل aniq o'qiladi: al-qamaru."},
            {"q": "مُوسَى so'zining oxiridagi ى harfi nima deb ataladi?", "options": ["Ta marbuta", "Alif maqsura", "Hamza", "Sukun"], "answer": 1, "explain": "ى (nuqtasiz yo) — alif maqsura bo'lib, cho'ziq «a» tovushini beradi: Musa."},
            {"q": "نُورٌ so'zida qaysi cho'ziq unli (mad) bor?", "options": ["Alif mad (ā)", "Vov mad (ū)", "Yo mad (ī)", "Mad yo'q"], "answer": 1, "explain": "Dammandan keyin sukunli و kelgan (نُو) — cho'ziq «ū»: nurun."},
            {"q": "كَبِيرٌ so'zida qaysi cho'ziq unli (mad) bor?", "options": ["Alif mad (ā)", "Vov mad (ū)", "Yo mad (ī)", "Mad yo'q"], "answer": 2, "explain": "Kasradan keyin kelgan ي (بِي) cho'ziq «ī» tovushini beradi: kabirun."},
            {"q": "بَيْتٍ so'zining oxiri qanday o'qiladi?", "options": ["-an", "-in", "-un", "-i"], "answer": 1, "explain": "Tanvin kasra ( ٍ ) «-in» deb o'qiladi: baytin."},
            {"q": "مَكْتَبَةٌ so'zining oxiridagi ة harfi to'xtalganda (vaqfda) qanday o'qiladi?", "options": ["t", "h", "a", "s"], "answer": 1, "explain": "Ta marbuta (ة) ustida to'xtalganda «h» (maktabah) deb talaffuz qilinadi."},
            {"q": "سَيَّارَةٌ so'zidagi ي harfida qanday belgi bor?", "options": ["Sukun", "Fatha bilan shadda", "Kasra", "Tanvin"], "answer": 1, "explain": "سَيَّارَةٌ so'zida ي ustida shadda va fatha bor: sayyaratun."},
            {"q": "قُرْآنٌ so'zidagi آ belgisi nimani bildiradi?", "options": ["Qisqa «a»", "Hamza + cho'ziq «ā»", "Sukun", "Tanvin"], "answer": 1, "explain": "آ (alif madda) — hamza va cho'ziq «ā» birikmasi: Qur'anun."},
            {"q": "الرَّحْمٰنُ so'zida ر harfi qanday turga kiradi?", "options": ["Qamariy harf", "Shamsiy harf", "Mad harfi", "Hamza"], "answer": 1, "explain": "ر shamsiy harf, shuning uchun ال dagi ل o'qilmaydi: ar-Rahmanu."},
            {"q": "مُحَمَّدٌ so'zida nechta bo'g'in/tashdidli harf bor?", "options": ["Tashdid yo'q", "1 ta (مّ)", "2 ta", "3 ta"], "answer": 1, "explain": "مُحَمَّدٌ so'zida o'rtadagi م harfida tashdid (مّ) bor: Muhammadun."},
            {"q": "لُغَةٌ so'zining birinchi harfi qanday o'qiladi?", "options": ["la", "li", "lu", "l"], "answer": 2, "explain": "لُ ustida damma bor: lug'atun (til)."},
            {"q": "صَبَاحٌ so'zi qanday o'qiladi?", "options": ["sibahun", "subahun", "sabahun", "sabahin"], "answer": 2, "explain": "صَ (fatha), بَا (cho'ziq a), حٌ (tanvin damma): sabahun."},
            {"q": "ذَهَبَ so'zining barcha harakatlari qanday?", "options": ["Fatha-fatha-fatha", "Kasra-fatha-fatha", "Damma-fatha-fatha", "Fatha-sukun-fatha"], "answer": 0, "explain": "ذَ هَ بَ — uchala harfda ham fatha: zahaba."},
            {"q": "الْجَنَّةُ so'zida ال dan keyingi ج qanday harf?", "options": ["Shamsiy", "Qamariy", "Mad", "Illat"], "answer": 1, "explain": "ج qamariy harf bo'lgani uchun ل o'qiladi: al-jannatu."},
        ],
    },
    "sentence_build": {
        "title": "🧱 Gap tuzish va iboralar",
        "items": [
            {"q": "«Bu — yangi maktab» gapining to'g'ri arabchasi:", "options": ["هٰذَا مَدْرَسَةٌ جَدِيدَةٌ", "هٰذِهِ مَدْرَسَةٌ جَدِيدَةٌ", "هٰذِهِ جَدِيدَةٌ مَدْرَسَةٌ", "هٰذَا جَدِيدٌ مَدْرَسَةٌ"], "answer": 1, "explain": "مَدْرَسَةٌ muannas, shuning uchun هٰذِهِ va sifat مَدْرَسَةٌ dan keyin جَدِيدَةٌ keladi."},
            {"q": "«Men o'zbekistonlik talabaman» — to'g'ri tarjima:", "options": ["أَنَا طَالِبٌ مِنْ أُوزْبَكِسْتَانَ", "أَنْتَ طَالِبٌ مِنْ أُوزْبَكِسْتَانَ", "أَنَا مُعَلِّمٌ فِي أُوزْبَكِسْتَانَ", "نَحْنُ طَالِبٌ مِنْ أُوزْبَكِسْتَانَ"], "answer": 0, "explain": "أَنَا (men) + طَالِبٌ (talaba) + مِنْ أُوزْبَكِسْتَانَ (O'zbekistondan)."},
            {"q": "«Ustozning kitobi» (Izofa birikmasi):", "options": ["الْكِتَابُ الْأُسْتَاذِ", "كِتَابُ الْأُسْتَاذِ", "كِتَابٌ أُسْتَاذٌ", "الْأُسْتَاذُ كِتَابٌ"], "answer": 1, "explain": "Izofada birinchi so'z (muzof) ال va tanvinsiz bo'ladi: كِتَابُ الْأُسْتَاذِ."},
            {"q": "«Katta uy» (Sifat birikmasi):", "options": ["كَبِيرٌ بَيْتٌ", "بَيْتٌ كَبِيرٌ", "بَيْتُ كَبِيرٍ", "الْبَيْتُ كَبِيرٌ"], "answer": 1, "explain": "Arab tilida sifat otdan keyin keladi va ikkalasi ham bir xil (nakira) bo'ladi: بَيْتٌ كَبِيرٌ."},
            {"q": "«Kitob stol ustida» — to'g'ri gap:", "options": ["الْكِتَابُ عَلَى الطَّاوِلَةِ", "كِتَابٌ فِي الطَّاوِلَةُ", "الطَّاوِلَةُ عَلَى الْكِتَابِ", "الْكِتَابُ تَحْتَ الطَّاوِلَةِ"], "answer": 0, "explain": "الْكِتَابُ (kitob) + عَلَى (ustida) + الطَّاوِلَةِ (stolning)."},
            {"q": "«Xayrli tong!» — arabcha salomlashish:", "options": ["مَسَاءُ الْخَيْرِ", "صَبَاحُ الْخَيْرِ", "تُصْبِحُ عَلَى خَيْرٍ", "مَعَ السَّلَامَةِ"], "answer": 1, "explain": "صَبَاحُ الْخَيْرِ — «Xayrli tong!», javobi esa صَبَاحُ النُّورِ."},
            {"q": "«Allohga shukur, yaxshiman» — arabchasi:", "options": ["الْحَمْدُ لِلّٰهِ، أَنَا بِخَيْرٍ", "شُكْرًا، أَنَا طَالِبٌ", "عَفْوًا، مَا اسْمُكَ", "مِنْ فَضْلِكَ، بِخَيْرٍ"], "answer": 0, "explain": "الْحَمْدُ لِلّٰهِ، أَنَا بِخَيْرٍ — «Allohga shukur, yaxshiman»."},
            {"q": "«Sening isming nima?» (erkakka):", "options": ["مَا اسْمُكِ؟", "مَا اسْمُكَ؟", "مَا اسْمِي؟", "أَيْنَ اسْمُكَ؟"], "answer": 1, "explain": "Erkak kishiga «sening isming» — اسْمُكَ deyiladi."},
            {"q": "«Talaba sinfga kirdi» — to'g'ri fe'lli gap:", "options": ["دَخَلَ الطَّالِبُ الْفَصْلَ", "الْفَصْلُ دَخَلَ الطَّالِبَ", "دَخَلَتْ الطَّالِبُ الْفَصْلَ", "يَدْخُلُ الطَّالِبُ أَمْسِ"], "answer": 0, "explain": "دَخَلَ (kirdi) + الطَّالِبُ (fa'il, rafe') + الْفَصْلَ (maf'ul, nasb)."},
            {"q": "«Kechirasiz / Marhamat qilib» (iltimos):", "options": ["مَعَ السَّلَامَةِ", "مِنْ فَضْلِكَ", "إِلَى اللِّقَاءِ", "جَزَاكَ اللّٰهُ خَيْرًا"], "answer": 1, "explain": "مِنْ فَضْلِكَ — «iltimos / marhamat qilib»."},
            {"q": "«Men arab tilini o'rganyapman»:", "options": ["أَتَعَلَّمُ اللُّغَةَ الْعَرَبِيَّةَ", "تَتَعَلَّمُ اللُّغَةَ الْعَرَبِيَّةَ", "أَكْتُبُ اللُّغَةَ الْعَرَبِيَّةَ", "نَتَعَلَّمُ اللُّغَةُ الْعَرَبِيَّةُ"], "answer": 0, "explain": "أَتَعَلَّمُ (o'rganyapman) + اللُّغَةَ الْعَرَبِيَّةَ (arab tilini, nasb holatda)."},
            {"q": "«Masjid uydan uzoq»:", "options": ["الْمَسْجِدُ بَعِيدٌ عَنِ الْبَيْتِ", "الْمَسْجِدُ قَرِيبٌ مِنَ الْبَيْتِ", "الْبَيْتُ بَعِيدَةٌ عَنِ الْمَسْجِدِ", "الْمَسْجِدُ فِي الْبَيْتِ"], "answer": 0, "explain": "بَعِيدٌ عَنْ — «...dan uzoq» birikmasi bilan ishlatiladi."},
            {"q": "«Biz maktabga bordik»:", "options": ["ذَهَبْتُ إِلَى الْمَدْرَسَةِ", "ذَهَبْنَا إِلَى الْمَدْرَسَةِ", "ذَهَبُوا إِلَى الْمَدْرَسَةِ", "نَذْهَبُ إِلَى الْمَدْرَسَةِ"], "answer": 1, "explain": "ذَهَبْنَا — «biz bordik» (moziy)."},
            {"q": "«Ko'rishguncha!»:", "options": ["أَهْلًا وَسَهْلًا", "إِلَى اللِّقَاءِ", "صَبَاحُ الْخَيْرِ", "كَيْفَ حَالُكَ"], "answer": 1, "explain": "إِلَى اللِّقَاءِ — «Ko'rishguncha!»."},
            {"q": "«Bu yerda suv bormi?»:", "options": ["هَلْ يُوجَدُ مَاءٌ هُنَا؟", "أَيْنَ الْمَاءُ هُنَاكَ؟", "مَا هٰذَا الْمَاءُ؟", "كَمْ مَاءً هُنَا؟"], "answer": 0, "explain": "هَلْ يُوجَدُ ... هُنَا؟ — «Bu yerda ... bormi?»."},
            {"q": "«U [ayol] shifokordir»:", "options": ["هُوَ طَبِيبٌ", "هِيَ طَبِيبَةٌ", "هِيَ طَبِيبٌ", "أَنْتِ طَبِيبَةٌ"], "answer": 1, "explain": "هِيَ (u ayol) uchun muannas xabar طَبِيبَةٌ keladi."},
            {"q": "«Sovuq choy ichmoqchiman»:", "options": ["أُرِيدُ أَنْ أَشْرَبَ شَايًا بَارِدًا", "أُرِيدُ أَنْ آكُلَ شَايًا حَارًّا", "شَرِبْتُ شَايًا بَارِدًا", "أَشْرَبُ مَاءً بَارِدًا"], "answer": 0, "explain": "أُرِيدُ أَنْ أَشْرَبَ — «ichmoqchiman», شَايًا بَارِدًا — «sovuq choy»."},
            {"q": "«Rahmat!» — arabcha minnatdorchilik:", "options": ["عَفْوًا", "شُكْرًا جَزِيلًا", "آسِفٌ", "نَعَمْ"], "answer": 1, "explain": "شُكْرًا جَزِيلًا — «Katta rahmat!»."},
            {"q": "«Men tushunmadim»:", "options": ["فَهِمْتُ", "لَمْ أَفْهَمْ", "لَا أَعْرِفُ", "أَفْهَمُ جَيِّدًا"], "answer": 1, "explain": "لَمْ أَفْهَمْ — «tushunmadim» (لَمْ muzori'ni o'tgan zamon inkoriga aylantiradi)."},
            {"q": "«Yangi soat qimmat»:", "options": ["السَّاعَةُ الْجَدِيدَةُ غَالِيَةٌ", "السَّاعَةُ الْجَدِيدُ غَالٍ", "سَاعَةٌ جَدِيدَةٌ رَخِيصَةٌ", "الْجَدِيدَةُ السَّاعَةُ غَالِيَةٌ"], "answer": 0, "explain": "السَّاعَةُ muannas, shuning uchun sifati (الْجَدِيدَةُ) va xabari (غَالِيَةٌ) ham muannas bo'ladi."},
        ],
    },
    "antonyms": {
        "title": "⚖️ Ziddiyatli so'zlar (Antonimlar)",
        "items": [
            {"q": "كَبِيرٌ (katta) so'zining ziddi (antonimi) nima?", "options": ["طَوِيلٌ", "صَغِيرٌ", "جَدِيدٌ", "قَرِيبٌ"], "answer": 1, "explain": "كَبِيرٌ (katta) ↔ صَغِيرٌ (kichik)."},
            {"q": "جَدِيدٌ (yangi) so'zining ziddi nima?", "options": ["قَدِيمٌ", "جَمِيلٌ", "كَبِيرٌ", "سَرِيعٌ"], "answer": 0, "explain": "جَدِيدٌ (yangi) ↔ قَدِيمٌ (eski)."},
            {"q": "طَوِيلٌ (uzun) so'zining ziddi nima?", "options": ["ثَقِيلٌ", "قَصِيرٌ", "ضَيِّقٌ", "بَعِيدٌ"], "answer": 1, "explain": "طَوِيلٌ (uzun) ↔ قَصِيرٌ (qisqa)."},
            {"q": "قَرِيبٌ (yaqin) so'zining ziddi nima?", "options": ["بَعِيدٌ", "صَعْبٌ", "قَلِيلٌ", "بَطِيءٌ"], "answer": 0, "explain": "قَرِيبٌ (yaqin) ↔ بَعِيدٌ (uzoq)."},
            {"q": "سَهْلٌ (oson) so'zining ziddi nima?", "options": ["خَفِيفٌ", "صَعْبٌ", "نَظِيفٌ", "فَقِيرٌ"], "answer": 1, "explain": "سَهْلٌ (oson) ↔ صَعْبٌ (qiyin)."},
            {"q": "حَارٌّ (issiq) so'zining ziddi nima?", "options": ["بَارِدٌ", "رَخِيصٌ", "مَفْتُوحٌ", "صَادِقٌ"], "answer": 0, "explain": "حَارٌّ (issiq) ↔ بَارِدٌ (sovuq)."},
            {"q": "مَفْتُوحٌ (ochiq) so'zining ziddi nima?", "options": ["مَكْسُورٌ", "مُغْلَقٌ", "مَمْلُوءٌ", "مَوْجُودٌ"], "answer": 1, "explain": "مَفْتُوحٌ (ochiq) ↔ مُغْلَقٌ (yopiq)."},
            {"q": "كَثِيرٌ (ko'p) so'zining ziddi nima?", "options": ["قَلِيلٌ", "صَغِيرٌ", "قَصِيرٌ", "ضَعِيفٌ"], "answer": 0, "explain": "كَثِيرٌ (ko'p) ↔ قَلِيلٌ (oz/kam)."},
            {"q": "غَنِيٌّ (boy) so'zining ziddi nima?", "options": ["قَوِيٌّ", "فَقِيرٌ", "كَرِيمٌ", "ذَكِيٌّ"], "answer": 1, "explain": "غَنِيٌّ (boy) ↔ فَقِيرٌ (kambag'al)."},
            {"q": "قَوِيٌّ (kuchli) so'zining ziddi nima?", "options": ["ضَعِيفٌ", "شُجَاعٌ", "سَمِينٌ", "غَلِيظٌ"], "answer": 0, "explain": "قَوِيٌّ (kuchli) ↔ ضَعِيفٌ (kuchsiz/zaif)."},
            {"q": "سَرِيعٌ (tez) so'zining ziddi nima?", "options": ["بَطِيءٌ", "وَسِيعٌ", "نَشِيطٌ", "خَفِيفٌ"], "answer": 0, "explain": "سَرِيعٌ (tez) ↔ بَطِيءٌ (sekin)."},
            {"q": "نَظِيفٌ (toza) so'zining ziddi nima?", "options": ["جَمِيلٌ", "وَسِخٌ", "حَسَنٌ", "رَطْبٌ"], "answer": 1, "explain": "نَظِيفٌ (toza) ↔ وَسِخٌ (kir/iflos)."},
            {"q": "ثَقِيلٌ (og'ir) so'zining ziddi nima?", "options": ["خَفِيفٌ", "غَالٍ", "طَوِيلٌ", "ضَيِّقٌ"], "answer": 0, "explain": "ثَقِيلٌ (og'ir) ↔ خَفِيفٌ (yengil)."},
            {"q": "غَالٍ (qimmat) so'zining ziddi nima?", "options": ["رَخِيصٌ", "مُفِيدٌ", "كَثِيرٌ", "جَيِّدٌ"], "answer": 0, "explain": "غَالٍ (qimmat) ↔ رَخِيصٌ (arzon)."},
            {"q": "صَبَاحٌ (tong) so'zining ziddi nima?", "options": ["ظُهْرٌ", "مَسَاءٌ", "يَوْمٌ", "شَهْرٌ"], "answer": 1, "explain": "صَبَاحٌ (tong) ↔ مَسَاءٌ (kechqurun)."},
            {"q": "دَخَلَ (kirdi) fe'lining ziddi nima?", "options": ["جَلَسَ", "خَرَجَ", "ذَهَبَ", "رَجَعَ"], "answer": 1, "explain": "دَخَلَ (kirdi) ↔ خَرَجَ (chiqdi)."},
            {"q": "صَادِقٌ (rostgo'y) so'zining ziddi nima?", "options": ["كَاذِبٌ", "أَمِينٌ", "عَالِمٌ", "صَالِحٌ"], "answer": 0, "explain": "صَادِقٌ (rostgo'y) ↔ كَاذِبٌ (yolg'onchi)."},
            {"q": "نُورٌ (nur/yorug'lik) so'zining ziddi nima?", "options": ["شَمْسٌ", "ظَلَامٌ", "نَارٌ", "ضَوْءٌ"], "answer": 1, "explain": "نُورٌ (yorug'lik) ↔ ظَلَامٌ (qorong'ulik)."},
            {"q": "وَاسِعٌ (keng) so'zining ziddi nima?", "options": ["ضَيِّقٌ", "كَبِيرٌ", "طَوِيلٌ", "عَمِيقٌ"], "answer": 0, "explain": "وَاسِعٌ (keng) ↔ ضَيِّقٌ (tor)."},
            {"q": "فَوْقَ (ustida/yuqorida) so'zining ziddi nima?", "options": ["أَمَامَ", "خَلْفَ", "تَحْتَ", "بَيْنَ"], "answer": 2, "explain": "فَوْقَ (ustida) ↔ تَحْتَ (ostida)."},
        ],
    },
}

CHOICE_TASK_SESSION_KIND = "choice_task"


@router.message(F.text == "✍️ Topshiriqlar")
async def show_tasks_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "✍️ <b>Amaliy topshiriqlar bo'limi</b>\n\n"
        "Bilimingizni amalda mustahkamlang (165 ta topshiriq bazasi, har safar 10 ta tasodifiy savol):\n"
        "• ✍️ Yozma tarjima mashqi (50 ta)\n"
        "• 🧩 Gapni to'ldirish — Nahv (25 ta)\n"
        "• 🔄 Fe'l tuslash — Sarf (25 ta)\n"
        "• 🔤 Harakat va o'qish mashqi (25 ta)\n"
        "• 🧱 Gap tuzish va iboralar (20 ta)\n"
        "• ⚖️ Ziddiyatli so'zlar — Antonimlar (20 ta)\n\n"
        "Yo'nalishni tanlang:",
        reply_markup=tasks_menu_kb(),
    )


@router.callback_query(F.data == "tasks_menu")
async def cb_tasks_menu(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await call.message.edit_text(
        "✍️ <b>Amaliy topshiriqlar bo'limi</b>\n\nYo'nalishni tanlang:",
        reply_markup=tasks_menu_kb(),
    )
    await call.answer()


@router.callback_query(F.data.startswith("task_start:"))
async def start_task(call: CallbackQuery, state: FSMContext):
    task_type = call.data.split(":")[1]
    if task_type == "translate":
        items = TRANSLATE_TASKS.copy()
        random.shuffle(items)
        items = items[:10]
        await state.set_state(TaskState.typing_answer)
        await state.update_data(items=items, idx=0, score=0)
        item = items[0]
        await call.message.edit_text(
            f"✍️ <b>Yozma tarjima mashqi (1/{len(items)})</b>\n\n"
            f"Quyidagi arabcha so'zning o'zbekcha tarjimasini yozib yuboring:\n\n"
            f"🔤 <b>{item['prompt']}</b>  <i>[{item['tr']}]</i>",
            reply_markup=task_typing_kb(),
        )
        await call.answer()
        return

    group = CHOICE_TASKS.get(task_type)
    if not group:
        await call.answer("Topshiriq topilmadi!", show_alert=True)
        return
    await state.clear()
    items = group["items"].copy()
    random.shuffle(items)
    items = items[:10]
    st = {
        "type": task_type,
        "title": group["title"],
        "items": items,
        "current": 0,
        "score": 0,
        "answered": False,
    }
    await save_session(call.from_user.id, CHOICE_TASK_SESSION_KIND, st)
    await _send_choice_task(call.message, call.from_user.id, st=st)
    await call.answer()


async def _send_choice_task(message, user_id: int, st: dict | None = None):
    if st is None:
        st = await load_session(user_id, CHOICE_TASK_SESSION_KIND)
    if not st:
        return
    idx = st["current"]
    items = st["items"]
    if idx >= len(items):
        return
    item = items[idx]
    text = (
        f"<b>{st['title']}</b>\n\n"
        f"📌 <b>Topshiriq {idx + 1}/{len(items)}:</b>\n"
        f"{item['q']}"
    )
    await message.edit_text(text, reply_markup=task_options_kb(item["options"], st["type"], idx))


@router.callback_query(F.data.startswith("tans:"))
async def process_choice_task(call: CallbackQuery):
    _, task_type, idx_str, chosen_str = call.data.split(":")
    idx = int(idx_str)
    chosen = int(chosen_str)
    st = await load_session(call.from_user.id, CHOICE_TASK_SESSION_KIND)
    if not st:
        await call.answer("Topshiriq sessiyasi tugagan. Yangidan boshlang!", show_alert=True)
        return
    if st["type"] != task_type or st["current"] != idx or st.get("answered"):
        await call.answer("Bu topshiriqqa allaqachon javob berilgan!", show_alert=True)
        return

    st["answered"] = True
    item = st["items"][idx]
    correct = item["answer"]
    is_ok = chosen == correct
    if is_ok:
        st["score"] += 1

    res = "✅ Barakalla, to'g'ri!" if is_ok else f"❌ Noto'g'ri! To'g'ri javob: <b>{item['options'][correct]}</b>"
    explain = f"\n\n💡 <i>{item['explain']}</i>"
    total = len(st["items"])

    if idx + 1 >= total:
        score = st["score"]
        await save_task_result(call.from_user.id, task_type, score, total)
        await delete_session(call.from_user.id, CHOICE_TASK_SESSION_KIND)
        percent = round(score / total * 100)
        grade = "🌟 A'lo!" if percent >= 90 else "👍 Yaxshi!" if percent >= 70 else "💪 Mashqni davom ettiring!"
        await call.message.edit_text(
            f"{res}{explain}\n\n"
            f"━━━━━━━━━━━━━━\n"
            f"🏁 <b>Topshiriqlar yakunlandi!</b>\n\n"
            f"📊 Natija: <b>{score}/{total}</b> ({percent}%)\n"
            f"{grade}",
            reply_markup=task_finish_kb(),
        )
    else:
        await save_session(call.from_user.id, CHOICE_TASK_SESSION_KIND, st)
        await call.message.edit_text(
            f"📌 Topshiriq {idx + 1}/{total}:\n{item['q']}\n\n{res}{explain}",
            reply_markup=task_next_kb(task_type, idx + 1),
        )
    await call.answer()


@router.callback_query(F.data.startswith("tnext:"))
async def next_choice_task(call: CallbackQuery):
    _, task_type, next_str = call.data.split(":")
    next_idx = int(next_str)
    st = await load_session(call.from_user.id, CHOICE_TASK_SESSION_KIND)
    if not st or st["type"] != task_type:
        await call.answer("Topshiriq holati topilmadi. Yangidan boshlang!", show_alert=True)
        return
    st["current"] = next_idx
    st["answered"] = False
    await save_session(call.from_user.id, CHOICE_TASK_SESSION_KIND, st)
    await _send_choice_task(call.message, call.from_user.id, st=st)
    await call.answer()


@router.callback_query(F.data == "task_hint")
async def cb_task_hint(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    items = data.get("items")
    idx = data.get("idx", 0)
    if not items or idx >= len(items):
        await call.answer("Faol topshiriq yo'q!", show_alert=True)
        return
    ans = items[idx]["display"]
    await call.answer(f"💡 Yordam: «{ans[0]}...» ({len(ans)} harf)", show_alert=True)


@router.callback_query(F.data == "task_skip")
async def cb_task_skip(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    items = data.get("items")
    idx = data.get("idx", 0)
    score = data.get("score", 0)
    if not items or idx >= len(items):
        await call.answer("Faol topshiriq yo'q!", show_alert=True)
        return
    skipped = items[idx]
    next_idx = idx + 1
    if next_idx >= len(items):
        await save_task_result(call.from_user.id, "translate", score, len(items))
        await state.clear()
        percent = round(score / len(items) * 100)
        await call.message.edit_text(
            f"⏭ O'tkazib yuborildi. To'g'ri javob: <b>{skipped['display']}</b>\n\n"
            f"━━━━━━━━━━━━━━\n"
            f"🏁 <b>Yozma tarjima mashqi yakunlandi!</b>\n"
            f"📊 Natija: <b>{score}/{len(items)}</b> ({percent}%)",
            reply_markup=task_finish_kb(),
        )
    else:
        await state.update_data(idx=next_idx)
        nxt = items[next_idx]
        await call.message.edit_text(
            f"⏭ O'tkazib yuborildi. To'g'ri javob: <b>{skipped['display']}</b>\n\n"
            f"✍️ <b>Yozma tarjima mashqi ({next_idx + 1}/{len(items)})</b>\n\n"
            f"🔤 <b>{nxt['prompt']}</b>  <i>[{nxt['tr']}]</i>",
            reply_markup=task_typing_kb(),
        )
    await call.answer()


@router.callback_query(F.data == "task_cancel")
async def cb_task_cancel(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await call.message.edit_text(
        "🛑 Topshiriq to'xtatildi.\n\nYana mashq qilish uchun bo'limni tanlang:",
        reply_markup=tasks_menu_kb(),
    )
    await call.answer()


@router.message(TaskState.typing_answer, F.text, ~F.text.startswith("/"), ~F.text.in_(MENU_BUTTONS))
async def check_typed_translation(message: Message, state: FSMContext):
    data = await state.get_data()
    items = data.get("items", [])
    idx = data.get("idx", 0)
    score = data.get("score", 0)
    if not items or idx >= len(items):
        await state.clear()
        return

    user_ans = message.text.strip().lower().replace("‘", "'").replace("’", "'").replace("`", "'")
    item = items[idx]
    valid = [a.lower() for a in item["answers"]]
    is_ok = user_ans in valid
    if is_ok:
        score += 1
        feedback = f"✅ To'g'ri! (<b>{item['prompt']}</b> = {item['display']})"
    else:
        feedback = f"❌ Noto'g'ri! To'g'ri tarjima: <b>{item['display']}</b>"

    next_idx = idx + 1
    if next_idx >= len(items):
        await save_task_result(message.from_user.id, "translate", score, len(items))
        await state.clear()
        percent = round(score / len(items) * 100)
        grade = "🌟 A'lo!" if percent >= 90 else "👍 Yaxshi!" if percent >= 70 else "💪 Mashqni davom ettiring!"
        await message.answer(
            f"{feedback}\n\n"
            f"━━━━━━━━━━━━━━\n"
            f"🏁 <b>Yozma tarjima mashqi yakunlandi!</b>\n\n"
            f"📊 Natija: <b>{score}/{len(items)}</b> ({percent}%)\n"
            f"{grade}",
            reply_markup=task_finish_kb(),
        )
    else:
        await state.update_data(idx=next_idx, score=score)
        nxt = items[next_idx]
        await message.answer(
            f"{feedback}\n\n"
            f"✍️ <b>Yozma tarjima mashqi ({next_idx + 1}/{len(items)})</b>\n\n"
            f"🔤 <b>{nxt['prompt']}</b>  <i>[{nxt['tr']}]</i>",
            reply_markup=task_typing_kb(),
        )
