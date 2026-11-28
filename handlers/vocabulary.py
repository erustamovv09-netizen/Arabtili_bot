import random
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from keyboards.vocabulary_kb import vocab_topics_kb, vocab_card_kb

router = Router()

VOCABULARY = {
    "home": [
        {"arab": "بَيْت", "transliter": "bayt", "uzb": "uy"},
        {"arab": "غُرْفَة", "transliter": "ghurfa", "uzb": "xona"},
        {"arab": "مَطْبَخ", "transliter": "matbakh", "uzb": "oshxona"},
        {"arab": "بَاب", "transliter": "bab", "uzb": "eshik"},
        {"arab": "نَافِذَة", "transliter": "nafidha", "uzb": "deraza"},
        {"arab": "كُرْسِيّ", "transliter": "kursiyy", "uzb": "stul"},
        {"arab": "طَاوِلَة", "transliter": "tawila", "uzb": "stol"},
        {"arab": "سَرِير", "transliter": "sarir", "uzb": "karavot"},
        {"arab": "حَمَّام", "transliter": "hammam", "uzb": "hammom / vanna xonasi"},
        {"arab": "مِفْتَاح", "transliter": "miftah", "uzb": "kalit"},
        {"arab": "سَقْف", "transliter": "saqf", "uzb": "shift / tom"},
        {"arab": "جِدَار", "transliter": "jidar", "uzb": "devor"},
        {"arab": "أَرْضِيَّة", "transliter": "ardiyya", "uzb": "pol"},
        {"arab": "دَرَج", "transliter": "daraj", "uzb": "zinapoya"},
        {"arab": "حَدِيقَة", "transliter": "hadiqa", "uzb": "bog'/hovli"},
    ],
    "family": [
        {"arab": "أَب", "transliter": "ab", "uzb": "ota"},
        {"arab": "أُمّ", "transliter": "umm", "uzb": "ona"},
        {"arab": "أَخ", "transliter": "akh", "uzb": "aka / uka"},
        {"arab": "أُخْت", "transliter": "ukht", "uzb": "opa / singil"},
        {"arab": "اِبْن", "transliter": "ibn", "uzb": "o'g'il"},
        {"arab": "بِنْت", "transliter": "bint", "uzb": "qiz"},
        {"arab": "جَدّ", "transliter": "jadd", "uzb": "bobo"},
        {"arab": "جَدَّة", "transliter": "jadda", "uzb": "buvi"},
        {"arab": "زَوْج", "transliter": "zawj", "uzb": "er"},
        {"arab": "زَوْجَة", "transliter": "zawja", "uzb": "xotin"},
        {"arab": "عَمّ", "transliter": "amm", "uzb": "amaki (otaning akasi)"},
        {"arab": "عَمَّة", "transliter": "amma", "uzb": "amma (otaning singlisi)"},
        {"arab": "خَال", "transliter": "khal", "uzb": "tog'a (onaning akasi)"},
        {"arab": "خَالَة", "transliter": "khala", "uzb": "xola (onaning singlisi)"},
        {"arab": "اِبْنُ عَمٍّ", "transliter": "ibn 'amm", "uzb": "amakivachcha"},
        {"arab": "أُسْرَة", "transliter": "usra", "uzb": "oila"},
    ],
    "food": [
        {"arab": "خُبْز", "transliter": "khubz", "uzb": "non"},
        {"arab": "مَاء", "transliter": "ma'", "uzb": "suv"},
        {"arab": "لَحْم", "transliter": "lahm", "uzb": "go'sht"},
        {"arab": "تُفَّاح", "transliter": "tuffah", "uzb": "olma"},
        {"arab": "مَوْز", "transliter": "mawz", "uzb": "banan"},
        {"arab": "أُرُزّ", "transliter": "uruzz", "uzb": "guruch"},
        {"arab": "حَلِيب", "transliter": "halib", "uzb": "sut"},
        {"arab": "بَيْض", "transliter": "bayd", "uzb": "tuxum"},
        {"arab": "شَاي", "transliter": "shay", "uzb": "choy"},
        {"arab": "قَهْوَة", "transliter": "qahwa", "uzb": "qahva / kofe"},
        {"arab": "عَسَل", "transliter": "'asal", "uzb": "asal"},
        {"arab": "مِلْح", "transliter": "milh", "uzb": "tuz"},
        {"arab": "زَيْت", "transliter": "zayt", "uzb": "moy (zaytun yoki o'simlik)"},
        {"arab": "سُكَّر", "transliter": "sukkar", "uzb": "shakar"},
        {"arab": "عِنَب", "transliter": "'inab", "uzb": "uzum"},
        {"arab": "تَمْر", "transliter": "tamr", "uzb": "xurmo (quruq)"},
        {"arab": "بُرْتُقَال", "transliter": "burtuqal", "uzb": "apelsin"},
        {"arab": "طَعَام", "transliter": "ta'am", "uzb": "taom / ovqat"},
    ],
    "religion": [
        {"arab": "اَللّٰه", "transliter": "Allah", "uzb": "Alloh"},
        {"arab": "صَلَاة", "transliter": "salat", "uzb": "namoz"},
        {"arab": "مَسْجِد", "transliter": "masjid", "uzb": "masjid"},
        {"arab": "قُرْآن", "transliter": "Qur'an", "uzb": "Qur'on"},
        {"arab": "إِسْلَام", "transliter": "Islam", "uzb": "islom"},
        {"arab": "إِيمَان", "transliter": "iman", "uzb": "iymon"},
        {"arab": "دُعَاء", "transliter": "du'a'", "uzb": "duo"},
        {"arab": "زَكَاة", "transliter": "zakat", "uzb": "zakot"},
        {"arab": "صَوْم", "transliter": "sawm", "uzb": "ro'za"},
        {"arab": "حَجّ", "transliter": "hajj", "uzb": "haj"},
        {"arab": "نَبِيّ", "transliter": "nabiyy", "uzb": "payg'ambar"},
        {"arab": "مَلَك", "transliter": "malak", "uzb": "farishta"},
        {"arab": "رَسُول", "transliter": "rasul", "uzb": "rasul / elchi"},
        {"arab": "رَمَضَان", "transliter": "Ramadan", "uzb": "Ramazon"},
        {"arab": "عِيد", "transliter": "'id", "uzb": "hayit / bayram"},
        {"arab": "تَوْبَة", "transliter": "tawba", "uzb": "tavba"},
        {"arab": "جَنَّة", "transliter": "janna", "uzb": "jannat"},
        {"arab": "دِين", "transliter": "din", "uzb": "din"},
    ],
    "nature": [
        {"arab": "شَمْس", "transliter": "shams", "uzb": "quyosh"},
        {"arab": "قَمَر", "transliter": "qamar", "uzb": "oy"},
        {"arab": "نَجْم", "transliter": "najm", "uzb": "yulduz"},
        {"arab": "بَحْر", "transliter": "bahr", "uzb": "dengiz"},
        {"arab": "نَهْر", "transliter": "nahr", "uzb": "daryo"},
        {"arab": "جَبَل", "transliter": "jabal", "uzb": "tog'"},
        {"arab": "شَجَرَة", "transliter": "shajara", "uzb": "daraxt"},
        {"arab": "زَهْرَة", "transliter": "zahra", "uzb": "gul"},
        {"arab": "سَمَاء", "transliter": "sama'", "uzb": "osmon"},
        {"arab": "أَرْض", "transliter": "ard", "uzb": "yer / zamin"},
        {"arab": "مَطَر", "transliter": "matar", "uzb": "yomg'ir"},
        {"arab": "رِيح", "transliter": "rih", "uzb": "shamol"},
        {"arab": "ثَلْج", "transliter": "thalj", "uzb": "qor"},
        {"arab": "بَحِيرَة", "transliter": "bahira", "uzb": "ko'l"},
        {"arab": "صَحْرَاء", "transliter": "sahra'", "uzb": "cho'l / sahro"},
        {"arab": "غَابَة", "transliter": "ghaba", "uzb": "o'rmon"},
        {"arab": "نَار", "transliter": "nar", "uzb": "olov"},
        {"arab": "هَوَاء", "transliter": "hawa'", "uzb": "havo"},
    ],
    "profession": [
        {"arab": "مُعَلِّم", "transliter": "mu'allim", "uzb": "o'qituvchi (erkak)"},
        {"arab": "مُعَلِّمَة", "transliter": "mu'allima", "uzb": "o'qituvchi (ayol)"},
        {"arab": "طَبِيب", "transliter": "tabib", "uzb": "shifokor (erkak)"},
        {"arab": "طَبِيبَة", "transliter": "tabiba", "uzb": "shifokor (ayol)"},
        {"arab": "مُهَنْدِس", "transliter": "muhandis", "uzb": "muhandis"},
        {"arab": "تَاجِر", "transliter": "tajir", "uzb": "savdogar"},
        {"arab": "فَلَّاح", "transliter": "fallah", "uzb": "dehqon"},
        {"arab": "كَاتِب", "transliter": "katib", "uzb": "kotib / yozuvchi"},
        {"arab": "طَالِب", "transliter": "talib", "uzb": "talaba (erkak)"},
        {"arab": "طَالِبَة", "transliter": "taliba", "uzb": "talaba (ayol)"},
        {"arab": "إِمَام", "transliter": "imam", "uzb": "imam"},
        {"arab": "مُدِير", "transliter": "mudir", "uzb": "direktor / rahbar"},
        {"arab": "مُحَامٍ", "transliter": "muhamin", "uzb": "advokat"},
        {"arab": "جُنْدِيّ", "transliter": "jundiyy", "uzb": "askar"},
        {"arab": "شُرْطِيّ", "transliter": "shurtiyy", "uzb": "politsiyachi"},
        {"arab": "طَيَّار", "transliter": "tayyar", "uzb": "uchuvchi (pilot)"},
    ],
    "numbers": [
        {"arab": "وَاحِد", "transliter": "wahid", "uzb": "bir (1)"},
        {"arab": "اِثْنَان", "transliter": "ithnan", "uzb": "ikki (2)"},
        {"arab": "ثَلَاثَة", "transliter": "thalatha", "uzb": "uch (3)"},
        {"arab": "أَرْبَعَة", "transliter": "arba'a", "uzb": "to'rt (4)"},
        {"arab": "خَمْسَة", "transliter": "khamsa", "uzb": "besh (5)"},
        {"arab": "سِتَّة", "transliter": "sitta", "uzb": "olti (6)"},
        {"arab": "سَبْعَة", "transliter": "sab'a", "uzb": "yetti (7)"},
        {"arab": "ثَمَانِيَة", "transliter": "thamaniya", "uzb": "sakkiz (8)"},
        {"arab": "تِسْعَة", "transliter": "tis'a", "uzb": "to'qqiz (9)"},
        {"arab": "عَشَرَة", "transliter": "'ashara", "uzb": "o'n (10)"},
        {"arab": "عِشْرُون", "transliter": "'ishrun", "uzb": "yigirma (20)"},
        {"arab": "ثَلَاثُون", "transliter": "thalathun", "uzb": "o'ttiz (30)"},
        {"arab": "أَرْبَعُون", "transliter": "arba'un", "uzb": "qirq (40)"},
        {"arab": "خَمْسُون", "transliter": "khamsun", "uzb": "ellik (50)"},
        {"arab": "مِئَة", "transliter": "mi'a", "uzb": "yuz (100)"},
        {"arab": "أَلْف", "transliter": "alf", "uzb": "ming (1000)"},
    ],
    "colors": [
        {"arab": "أَبْيَض", "transliter": "abyad", "uzb": "oq (erkak)"},
        {"arab": "بَيْضَاء", "transliter": "bayda'", "uzb": "oq (ayol)"},
        {"arab": "أَسْوَد", "transliter": "aswad", "uzb": "qora (erkak)"},
        {"arab": "سَوْدَاء", "transliter": "sawda'", "uzb": "qora (ayol)"},
        {"arab": "أَحْمَر", "transliter": "ahmar", "uzb": "qizil (erkak)"},
        {"arab": "حَمْرَاء", "transliter": "hamra'", "uzb": "qizil (ayol)"},
        {"arab": "أَخْضَر", "transliter": "akhdar", "uzb": "yashil (erkak)"},
        {"arab": "خَضْرَاء", "transliter": "khadra'", "uzb": "yashil (ayol)"},
        {"arab": "أَزْرَق", "transliter": "azraq", "uzb": "ko'k (erkak)"},
        {"arab": "زَرْقَاء", "transliter": "zarqa'", "uzb": "ko'k (ayol)"},
        {"arab": "أَصْفَر", "transliter": "asfar", "uzb": "sariq (erkak)"},
        {"arab": "صَفْرَاء", "transliter": "safra'", "uzb": "sariq (ayol)"},
        {"arab": "بُنِّيّ", "transliter": "bunniyy", "uzb": "jigarrang"},
        {"arab": "رَمَادِيّ", "transliter": "ramadiyy", "uzb": "kulrang"},
        {"arab": "بُرْتُقَالِيّ", "transliter": "burtuqaliyy", "uzb": "to'q sariq (apelsin rang)"},
        {"arab": "بَنَفْسَجِيّ", "transliter": "banafsajiyy", "uzb": "binafsha rang"},
    ],
    "time": [
        {"arab": "يَوْم", "transliter": "yawm", "uzb": "kun"},
        {"arab": "أُسْبُوع", "transliter": "usbu'", "uzb": "hafta"},
        {"arab": "شَهْر", "transliter": "shahr", "uzb": "oy (calendar)"},
        {"arab": "سَنَة", "transliter": "sana", "uzb": "yil"},
        {"arab": "صَبَاح", "transliter": "sabah", "uzb": "tong / ertalab"},
        {"arab": "مَسَاء", "transliter": "masa'", "uzb": "kechqurun"},
        {"arab": "لَيْل", "transliter": "layl", "uzb": "kecha / tun"},
        {"arab": "سَاعَة", "transliter": "sa'a", "uzb": "soat"},
        {"arab": "الْأَحَد", "transliter": "al-ahad", "uzb": "yakshanba"},
        {"arab": "الِاثْنَيْن", "transliter": "al-ithnayn", "uzb": "dushanba"},
        {"arab": "الثُّلَاثَاء", "transliter": "ath-thulatha'", "uzb": "seshanba"},
        {"arab": "الْأَرْبِعَاء", "transliter": "al-arbi'a'", "uzb": "chorshanba"},
        {"arab": "الْخَمِيس", "transliter": "al-khamis", "uzb": "payshanba"},
        {"arab": "الْجُمُعَة", "transliter": "al-jumu'a", "uzb": "juma"},
        {"arab": "السَّبْت", "transliter": "as-sabt", "uzb": "shanba"},
        {"arab": "ظُهْر", "transliter": "zuhr", "uzb": "tush (peshin)"},
        {"arab": "عَصْر", "transliter": "'asr", "uzb": "asr (kechqurun oldi)"},
        {"arab": "الْآن", "transliter": "al-an", "uzb": "hozir"},
    ],
    "school": [
        {"arab": "مَدْرَسَة", "transliter": "madrasa", "uzb": "maktab"},
        {"arab": "كِتَاب", "transliter": "kitab", "uzb": "kitob"},
        {"arab": "قَلَم", "transliter": "qalam", "uzb": "qalam"},
        {"arab": "دَفْتَر", "transliter": "daftar", "uzb": "daftar"},
        {"arab": "فَصْل", "transliter": "fasl", "uzb": "sinf xonasi"},
        {"arab": "سَبُّورَة", "transliter": "sabbura", "uzb": "doska"},
        {"arab": "عِلْم", "transliter": "'ilm", "uzb": "ilm"},
        {"arab": "دَرْس", "transliter": "dars", "uzb": "dars"},
        {"arab": "امْتِحَان", "transliter": "imtihan", "uzb": "imtihon"},
        {"arab": "جَامِعَة", "transliter": "jami'a", "uzb": "universitet"},
        {"arab": "مَكْتَبَة", "transliter": "maktaba", "uzb": "kutubxona"},
        {"arab": "لُغَة", "transliter": "lugha", "uzb": "til (lug'at)"},
        {"arab": "نَتِيجَة", "transliter": "natija", "uzb": "natija"},
        {"arab": "سُؤَال", "transliter": "su'al", "uzb": "savol"},
        {"arab": "جَوَاب", "transliter": "jawab", "uzb": "javob"},
        {"arab": "قِرَاءَة", "transliter": "qira'a", "uzb": "o'qish"},
        {"arab": "كِتَابَة", "transliter": "kitaba", "uzb": "yozish"},
        {"arab": "فَهْم", "transliter": "fahm", "uzb": "tushunish"},
    ],
    "body": [
        {"arab": "رَأْس", "transliter": "ra's", "uzb": "bosh"},
        {"arab": "وَجْه", "transliter": "wajh", "uzb": "yuz"},
        {"arab": "عَيْن", "transliter": "'ayn", "uzb": "ko'z"},
        {"arab": "أُذُن", "transliter": "udhun", "uzb": "quloq"},
        {"arab": "أَنْف", "transliter": "anf", "uzb": "burun"},
        {"arab": "فَم", "transliter": "fam", "uzb": "og'iz"},
        {"arab": "سِنّ", "transliter": "sinn", "uzb": "tish"},
        {"arab": "لِسَان", "transliter": "lisan", "uzb": "til (a'zo)"},
        {"arab": "رَقَبَة", "transliter": "raqaba", "uzb": "bo'yin"},
        {"arab": "كَتِف", "transliter": "katif", "uzb": "yelka"},
        {"arab": "يَد", "transliter": "yad", "uzb": "qo'l"},
        {"arab": "أَصَابِع", "transliter": "asabi'", "uzb": "barmoqlar"},
        {"arab": "قَدَم", "transliter": "qadam", "uzb": "oyoq"},
        {"arab": "قَلْب", "transliter": "qalb", "uzb": "yurak"},
        {"arab": "بَطْن", "transliter": "batn", "uzb": "qorin"},
        {"arab": "ظَهْر", "transliter": "zahr", "uzb": "orqa / bel"},
    ],
    "transport": [
        {"arab": "سَيَّارَة", "transliter": "sayyara", "uzb": "mashina"},
        {"arab": "قِطَار", "transliter": "qitar", "uzb": "poyezd"},
        {"arab": "طَائِرَة", "transliter": "ta'ira", "uzb": "samolyot"},
        {"arab": "سَفِينَة", "transliter": "safina", "uzb": "kema"},
        {"arab": "حَافِلَة", "transliter": "hafila", "uzb": "avtobus"},
        {"arab": "دَرَّاجَة", "transliter": "darraja", "uzb": "velosiped"},
        {"arab": "مَحَطَّة", "transliter": "mahatta", "uzb": "bekat / stansiya"},
        {"arab": "مَطَار", "transliter": "matar", "uzb": "aeroport"},
        {"arab": "طَرِيق", "transliter": "tariq", "uzb": "yo'l"},
        {"arab": "جِسْر", "transliter": "jisr", "uzb": "ko'prik"},
        {"arab": "مَوْقِف", "transliter": "mawqif", "uzb": "to'xtash joyi"},
        {"arab": "سَائِق", "transliter": "sa'iq", "uzb": "haydovchi"},
    ],
    "city": [
        {"arab": "مَدِينَة", "transliter": "madina", "uzb": "shahar"},
        {"arab": "قَرْيَة", "transliter": "qarya", "uzb": "qishloq"},
        {"arab": "شَارِع", "transliter": "shari'", "uzb": "ko'cha"},
        {"arab": "سُوق", "transliter": "suq", "uzb": "bozor"},
        {"arab": "مُسْتَشْفَى", "transliter": "mustashfa", "uzb": "kasalxona"},
        {"arab": "بَنْك", "transliter": "bank", "uzb": "bank"},
        {"arab": "فُنْدُق", "transliter": "funduq", "uzb": "mehmonxona"},
        {"arab": "مَطْعَم", "transliter": "mat'am", "uzb": "restoran / oshxona"},
        {"arab": "دُكَّان", "transliter": "dukkan", "uzb": "do'kon"},
        {"arab": "حَدِيقَةٌ عَامَّةٌ", "transliter": "hadiqa 'amma", "uzb": "xiyobon / park"},
        {"arab": "مَكْتَبُ بَرِيدٍ", "transliter": "maktab barid", "uzb": "pochta"},
        {"arab": "مَرْكَز", "transliter": "markaz", "uzb": "markaz"},
    ],
    "adjectives": [
        {"arab": "كَبِير", "transliter": "kabir", "uzb": "katta"},
        {"arab": "صَغِير", "transliter": "saghir", "uzb": "kichik"},
        {"arab": "جَدِيد", "transliter": "jadid", "uzb": "yangi"},
        {"arab": "قَدِيم", "transliter": "qadim", "uzb": "eski"},
        {"arab": "جَمِيل", "transliter": "jamil", "uzb": "go'zal / chiroyli"},
        {"arab": "قَبِيح", "transliter": "qabih", "uzb": "xunuk"},
        {"arab": "سَهْل", "transliter": "sahl", "uzb": "oson"},
        {"arab": "صَعْب", "transliter": "sa'b", "uzb": "qiyin"},
        {"arab": "سَرِيع", "transliter": "sari'", "uzb": "tez"},
        {"arab": "بَطِيء", "transliter": "bati'", "uzb": "sekin"},
        {"arab": "طَوِيل", "transliter": "tawil", "uzb": "uzun / baland"},
        {"arab": "قَصِير", "transliter": "qasir", "uzb": "qisqa / past"},
        {"arab": "ثَقِيل", "transliter": "thaqil", "uzb": "og'ir"},
        {"arab": "خَفِيف", "transliter": "khafif", "uzb": "yengil"},
        {"arab": "نَظِيف", "transliter": "nazif", "uzb": "toza"},
        {"arab": "وَسِخ", "transliter": "wasikh", "uzb": "kir / iflos"},
        {"arab": "غَالٍ", "transliter": "ghali", "uzb": "qimmat"},
        {"arab": "رَخِيص", "transliter": "rakhis", "uzb": "arzon"},
    ],
    "verbs": [
        {"arab": "ذَهَبَ", "transliter": "dhahaba", "uzb": "bordi / ketdi"},
        {"arab": "جَاءَ", "transliter": "ja'a", "uzb": "keldi"},
        {"arab": "أَكَلَ", "transliter": "akala", "uzb": "yedi"},
        {"arab": "شَرِبَ", "transliter": "shariba", "uzb": "ichdi"},
        {"arab": "كَتَبَ", "transliter": "kataba", "uzb": "yozdi"},
        {"arab": "قَرَأَ", "transliter": "qara'a", "uzb": "o'qidi"},
        {"arab": "نَامَ", "transliter": "nama", "uzb": "uxladi"},
        {"arab": "جَلَسَ", "transliter": "jalasa", "uzb": "o'tirdi"},
        {"arab": "وَقَفَ", "transliter": "waqafa", "uzb": "turdi / to'xtadi"},
        {"arab": "فَتَحَ", "transliter": "fataha", "uzb": "ochdi"},
        {"arab": "أَغْلَقَ", "transliter": "aghlaqa", "uzb": "yopdi"},
        {"arab": "دَخَلَ", "transliter": "dakhala", "uzb": "kirdi"},
        {"arab": "خَرَجَ", "transliter": "kharaja", "uzb": "chiqdi"},
        {"arab": "سَمِعَ", "transliter": "sami'a", "uzb": "eshitdi"},
        {"arab": "رَأَى", "transliter": "ra'a", "uzb": "ko'rdi"},
        {"arab": "عَرَفَ", "transliter": "'arafa", "uzb": "bildi / tanidi"},
        {"arab": "أَحَبَّ", "transliter": "ahabba", "uzb": "sevdi / yaxshi ko'rdi"},
        {"arab": "سَاعَدَ", "transliter": "sa'ada", "uzb": "yordam berdi"},
    ],
    "health": [
        {"arab": "صِحَّة", "transliter": "sihha", "uzb": "sog'liq"},
        {"arab": "مَرَض", "transliter": "marad", "uzb": "kasallik"},
        {"arab": "أَلَم", "transliter": "alam", "uzb": "og'riq"},
        {"arab": "دَوَاء", "transliter": "dawa'", "uzb": "dori"},
        {"arab": "عَمَلِيَّة", "transliter": "'amaliyya", "uzb": "operatsiya"},
        {"arab": "حُمَّى", "transliter": "humma", "uzb": "isitma"},
        {"arab": "سُعَال", "transliter": "su'al", "uzb": "yo'tal"},
        {"arab": "صُدَاع", "transliter": "suda'", "uzb": "bosh og'rig'i"},
        {"arab": "طَبِيبُ أَسْنَانٍ", "transliter": "tabib asnan", "uzb": "tish shifokori"},
        {"arab": "مُمَرِّضَة", "transliter": "mumarrida", "uzb": "hamshira"},
        {"arab": "عِيَادَة", "transliter": "'iyada", "uzb": "klinika / qabulxona"},
        {"arab": "وَصْفَة", "transliter": "wasfa", "uzb": "retsept"},
    ],
}

TOPIC_NAMES = {
    "home": "🏠 Uy-ro'zg'or",
    "family": "👨‍👩‍👧 Oila",
    "food": "🍎 Ovqat va meva",
    "religion": "🕌 Din atamalari",
    "nature": "🌍 Tabiat",
    "profession": "💼 Kasb-kor",
    "numbers": "🔢 Raqamlar",
    "colors": "🎨 Ranglar",
    "time": "🕐 Vaqt va kunlar",
    "school": "🏫 Maktab va ilm",
    "body": "🫀 Inson tanasi",
    "transport": "🚗 Transport",
    "city": "🏙️ Shahar",
    "adjectives": "✨ Sifatlar",
    "verbs": "⚡ Fe'llar",
    "health": "💊 Sog'liq va tibbiyot",
}

@router.message(F.text == "📖 Lug'at (So'z yodlash)")
async def show_vocab_menu(message: Message):
    total_words = sum(len(w) for w in VOCABULARY.values())
    await message.answer(
        f"📖 <b>Lug'at bo'limi</b> ({len(VOCABULARY)} ta mavzu, {total_words} ta so'z)\n\n"
        "Mavzuni tanlang va so'z kartochkalarini ko'ring:",
        reply_markup=vocab_topics_kb()
    )

@router.callback_query(F.data.startswith("vocab:"))
async def show_vocab_topic(call: CallbackQuery):
    topic = call.data.split(":")[1]
    words = VOCABULARY.get(topic, [])
    if not words:
        await call.answer("So'zlar topilmadi!", show_alert=True)
        return
    word = words[0]
    text = _format_word_card(TOPIC_NAMES.get(topic, topic), word, 1, len(words))
    await call.message.edit_text(text, reply_markup=vocab_card_kb(topic, 0, len(words)))
    await call.answer()

@router.callback_query(F.data.startswith("vcard:"))
async def show_vocab_card(call: CallbackQuery):
    _, topic, idx_str = call.data.split(":")
    idx = int(idx_str)
    words = VOCABULARY.get(topic, [])
    if idx < 0 or idx >= len(words):
        await call.answer()
        return
    word = words[idx]
    text = _format_word_card(TOPIC_NAMES.get(topic, topic), word, idx + 1, len(words))
    await call.message.edit_text(text, reply_markup=vocab_card_kb(topic, idx, len(words)))
    await call.answer()

@router.callback_query(F.data == "vocab_random")
async def show_vocab_random(call: CallbackQuery):
    topic = random.choice(list(VOCABULARY.keys()))
    words = VOCABULARY[topic]
    idx = random.randrange(len(words))
    word = words[idx]
    text = _format_word_card(TOPIC_NAMES.get(topic, topic), word, idx + 1, len(words))
    await call.message.edit_text(text, reply_markup=vocab_card_kb(topic, idx, len(words)))
    await call.answer()

@router.callback_query(F.data == "vocab_back")
async def vocab_back(call: CallbackQuery):
    await call.message.edit_text(
        "📖 <b>Lug'at bo'limi</b>\n\nMavzuni tanlang:",
        reply_markup=vocab_topics_kb()
    )
    await call.answer()

def _format_word_card(topic_name: str, word: dict, num: int, total: int) -> str:
    return (
        f"📖 <b>{topic_name}</b> — So'z {num}/{total}\n\n"
        f"🔤 <b>Arabcha:</b>  {word['arab']}\n"
        f"🔊 <b>Talaffuz:</b> [{word['transliter']}]\n"
        f"🇺🇿 <b>O'zbekcha:</b> {word['uzb']}\n\n"
        f"💡 <i>So'zni yod oling, keyin keyingisiga o'ting!</i>"
    )
