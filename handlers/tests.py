import random
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from keyboards.test_kb import test_topics_kb, test_answers_kb, test_next_kb, test_finish_kb
from database.db import save_test_result, save_session, load_session, delete_session

router = Router()

TESTS = {
    "alpha_test": {
        "name": "Alifbo va harakatlar testi",
        "questions": [
            {"q": "بَيْت so'zi qanday o'qiladi?", "options": ["bayt", "biyt", "buyt", "baat"], "answer": 0, "explain": "بَيْت = bayt (uy)"},
            {"q": "كِتَاب so'zi nimani anglatadi?", "options": ["stol", "kitob", "kalit", "kamon"], "answer": 1, "explain": "كِتَاب = kitab (kitob)"},
            {"q": "شَمْس qaysi ma'noni anglatadi?", "options": ["oy", "yulduz", "quyosh", "bulut"], "answer": 2, "explain": "شَمْس = shams (quyosh)"},
            {"q": "ب harfi nechta nuqtaga ega?", "options": ["1", "2", "3", "0"], "answer": 0, "explain": "ب (ba) harfining tagida 1 ta nuqta bor"},
            {"q": "ي harfi nechta nuqtaga ega?", "options": ["1", "3", "0", "2"], "answer": 3, "explain": "ي (ya) harfining tagida 2 ta nuqta bor"},
            {"q": "Arab alifbosida nechta harf bor?", "options": ["26", "28", "29", "32"], "answer": 1, "explain": "Arab alifbosi 28 ta harfdan iborat"},
            {"q": "Fatha ( ـَ ) harakati qanday tovush beradi?", "options": ["i", "u", "a", "sukun"], "answer": 2, "explain": "Fatha harf ustiga qo'yiladi va «a» tovushini beradi"},
            {"q": "Tashdid / Shadda ( ـّ ) nima vazifani bajaradi?", "options": ["Harfni qisqartiradi", "Harfni ikkilantiradi", "Unlini o'chiradi", "So'z oxirini bildiradi"], "answer": 1, "explain": "Shadda ( ـّ ) harfni ikkilantirib o'qish belgisidir"},
            {"q": "Kasra ( ـِ ) harakati qanday tovush beradi?", "options": ["a", "u", "i", "sukun"], "answer": 2, "explain": "Kasra harf tagiga qo'yiladi va «i» tovushini beradi"},
            {"q": "Damma ( ـُ ) harakati qanday tovush beradi?", "options": ["a", "u", "i", "o"], "answer": 1, "explain": "Damma harf ustiga qo'yiladi va «u» tovushini beradi"},
            {"q": "Sukun ( ـْ ) nima vazifani bajaradi?", "options": ["Unlini uzaytiradi", "Harfda unli yo'qligini bildiradi", "Harfni ikkilantiradi", "So'z boshida keladi"], "answer": 1, "explain": "Sukun ( ـْ ) harfda unli tovush yo'qligini bildiradi"},
            {"q": "ث harfi nechta nuqtaga ega?", "options": ["1", "2", "3", "0"], "answer": 2, "explain": "ث (sa) harfining ustida 3 ta nuqta bor"},
            {"q": "ج harfi nechta nuqtaga ega?", "options": ["0", "1", "2", "3"], "answer": 1, "explain": "ج (jim) harfining ichida 1 ta nuqta bor"},
            {"q": "خ va ح harflarining farqi nima?", "options": ["Shakli boshqacha", "خ da nuqta bor, ح da yo'q", "ح da nuqta bor, خ da yo'q", "Ikkalasida nuqta bor"], "answer": 1, "explain": "خ (kho) ustida 1 ta nuqta bor, ح (ha) da esa nuqta yo'q"},
            {"q": "ذ va د harflarining farqi nima?", "options": ["ذ da nuqta bor, د da yo'q", "د da nuqta bor, ذ da yo'q", "Shakli boshqacha", "Ikkalasi bir xil"], "answer": 0, "explain": "ذ (zal) ustida 1 ta nuqta bor, د (dal) da yo'q"},
            {"q": "Mad (cho'ziq unli) qanday hosil bo'ladi?", "options": ["Shadda bilan", "Sukun bilan", "Fathadan keyin alif, dammadan keyin vov, kasradan keyin yo", "Ikki sukun bilan"], "answer": 2, "explain": "Cho'ziq unli: fatha+ا (ā), damma+و (ū), kasra+ي (ī) orqali hosil bo'ladi"},
            {"q": "الشَّمْسُ so'zida ال qanday o'qiladi?", "options": ["al-shams", "ash-shams", "il-shams", "ush-shams"], "answer": 1, "explain": "ش shamsiy harf, ل o'qilmaydi, ش ikkilanadi: ash-shams"},
            {"q": "الْقَمَرُ so'zida ال qanday o'qiladi?", "options": ["aq-qamar", "il-qamar", "al-qamar", "ul-qamar"], "answer": 2, "explain": "ق qamariy harf, ل aniq o'qiladi: al-qamar"},
            {"q": "Tanvin damma ( ـٌ ) qanday o'qiladi?", "options": ["-an", "-in", "-un", "-a"], "answer": 2, "explain": "Tanvin damma ( ٌ ) so'z oxirida «-un» deb o'qiladi: كِتَابٌ = kitabun"},
            {"q": "Tanvin fatha ( ـً ) qanday o'qiladi?", "options": ["-an", "-in", "-un", "-a"], "answer": 0, "explain": "Tanvin fatha ( ً ) so'z oxirida «-an» deb o'qiladi: كِتَابًا = kitaban"},
            {"q": "Tanvin kasra ( ـٍ ) qanday o'qiladi?", "options": ["-an", "-in", "-un", "-i"], "answer": 1, "explain": "Tanvin kasra ( ٍ ) so'z oxirida «-in» deb o'qiladi: كِتَابٍ = kitabin"},
            {"q": "ع va غ harflarining farqi nima?", "options": ["غ da nuqta bor, ع da yo'q", "ع da nuqta bor, غ da yo'q", "Shakli boshqacha", "Ikkalasida nuqta yo'q"], "answer": 0, "explain": "غ (g'ayn) ustida 1 ta nuqta bor, ع (ayn) da esa nuqta yo'q"},
            {"q": "ز va ر harflarining farqi nima?", "options": ["ر da nuqta bor, ز da yo'q", "ز da nuqta bor, ر da yo'q", "Shakli boshqacha", "Ikkalasida nuqta yo'q"], "answer": 1, "explain": "ز (zayn) ustida 1 ta nuqta bor, ر (ra) da yo'q"},
            {"q": "Ta marbuta (ة) so'z oxirida to'xtalganda (vaqfda) qanday o'qiladi?", "options": ["t", "h", "a", "n"], "answer": 1, "explain": "ة (ta marbuta) so'z oxirida to'xtalganda «h» tovushini beradi: مَدْرَسَة = madrasa(h)"},
            {"q": "Alif maqsura (ى) qanday tovush beradi?", "options": ["Qisqa «a»", "Cho'ziq «ā»", "«i» tovushi", "O'qilmaydi"], "answer": 1, "explain": "ى (alif maqsura) — nuqtasiz yo bo'lib, cho'ziq «ā» tovushini beradi: مُوسَى = Musa"},
            {"q": "Hamza (ء) nima?", "options": ["Unli harakat", "Bo'g'iz to'xtami (tovush boshi belgisi)", "Cho'ziq unli", "Ikkilanish belgisi"], "answer": 1, "explain": "Hamza (ء) — bo'g'iz to'xtami tovushini bildiruvchi harf"},
            {"q": "ق harfi nechta nuqtaga ega?", "options": ["0", "1", "2", "3"], "answer": 2, "explain": "ق (qof) harfining ustida 2 ta nuqta bor"},
            {"q": "ف harfi nechta nuqtaga ega?", "options": ["0", "1", "2", "3"], "answer": 1, "explain": "ف (fa) harfining ustida 1 ta nuqta bor"},
            {"q": "ن harfi nechta nuqtaga ega?", "options": ["0", "1", "2", "3"], "answer": 1, "explain": "ن (nun) harfining ustida 1 ta nuqta bor"},
            {"q": "Arab yozuvi qaysi tomonga yoziladi?", "options": ["Chapdan o'ngga", "O'ngdan chapga", "Yuqoridan pastga", "Pastdan yuqoriga"], "answer": 1, "explain": "Arab yozuvi o'ngdan chapga yo'nalishida yoziladi"},
        ]
    },
    "sarf_test": {
        "name": "Sarf testi",
        "questions": [
            {"q": "Arabchada 'ism' deb nimaga aytiladi?", "options": ["Fe'l", "Ot", "Harf", "Sifat"], "answer": 1, "explain": "اِسْم (ism) — arab grammatikasida ot turkumini bildiradi"},
            {"q": "Muzakkar nimani anglatadi?", "options": ["Ko'plik", "Erkak jins", "Ayol jins", "Ikkilik"], "answer": 1, "explain": "مُذَكَّر (muzakkar) — erkak jins"},
            {"q": "مُؤَنَّث nima?", "options": ["Erkak jins", "Ko'plik shakl", "Ayol jins", "Birlik"], "answer": 2, "explain": "مُؤَنَّث (mu'annas) — ayol jins"},
            {"q": "كَتَبَ fe'li qaysi zamonga oid?", "options": ["Hozirgi", "Kelasi", "O'tgan (Moziy)", "Buyruq"], "answer": 2, "explain": "كَتَبَ (kataba) — o'tgan zamon (moziy), ma'nosi: yozdi"},
            {"q": "يَكْتُبُ fe'li qaysi zamonga oid?", "options": ["O'tgan (Moziy)", "Hozirgi/kelasi (Muzori')", "Buyruq", "Shart"], "answer": 1, "explain": "يَكْتُبُ (yaktubu) — hozirgi/kelasi zamon (muzori'), ma'nosi: yozadi/yozmoqda"},
            {"q": "اُكْتُبْ fe'li qaysi maylga kiradi?", "options": ["Moziy", "Muzori'", "Amr (Buyruq)", "Ism"], "answer": 2, "explain": "اُكْتُبْ (uktub) — amr fe'li, ma'nosi: yoz!"},
            {"q": "كِتَابَانِ so'zi qaysi son shaklida?", "options": ["Birlik (Mufrod)", "Ikkilik (Musanna)", "Ko'plik (Jam')", "Jins"], "answer": 1, "explain": "Oxiridagi ـَانِ qo'shimchasi ikkilik (ikki kitob) ni bildiradi"},
            {"q": "كِتَابِي birikmasidagi ـِي nimani bildiradi?", "options": ["Sening", "Uning", "Mening", "Bizning"], "answer": 2, "explain": "ـِي muttasil olmoshi «mening» (mening kitobim) ma'nosini beradi"},
            {"q": "كَتَبَ fe'lida «أَنَا» (men) uchun moziy shakli qanday?", "options": ["كَتَبَ", "كَتَبْتَ", "كَتَبْتُ", "كَتَبْنَا"], "answer": 2, "explain": "أَنَا (men) uchun moziy: كَتَبْتُ (oxiriga تُ qo'shiladi)"},
            {"q": "كَتَبَ fe'lida «نَحْنُ» (biz) uchun moziy shakli qanday?", "options": ["كَتَبُوا", "كَتَبْنَا", "كَتَبْتُمْ", "كَتَبَتْ"], "answer": 1, "explain": "نَحْنُ (biz) uchun moziy: كَتَبْنَا (oxiriga نَا qo'shiladi)"},
            {"q": "يَكْتُبُ fe'lida «أَنَا» (men) uchun muzori' shakli qanday?", "options": ["نَكْتُبُ", "تَكْتُبُ", "أَكْتُبُ", "يَكْتُبُ"], "answer": 2, "explain": "أَنَا uchun muzori': أَكْتُبُ (boshiga أَ qo'shiladi)"},
            {"q": "يَكْتُبُ fe'lida «هُمْ» (ular-erkak) uchun muzori' shakli?", "options": ["يَكْتُبُ", "يَكْتُبَانِ", "يَكْتُبُونَ", "تَكْتُبُونَ"], "answer": 2, "explain": "هُمْ (ular-erkak) uchun muzori': يَكْتُبُونَ"},
            {"q": "كَتَبَ fe'lida «هِيَ» (u-ayol) uchun moziy shakli?", "options": ["كَتَبَ", "كَتَبَتْ", "كَتَبْتِ", "كَتَبْنَ"], "answer": 1, "explain": "هِيَ (u-ayol) uchun moziy: كَتَبَتْ (oxiriga تْ qo'shiladi)"},
            {"q": "«Sen [ayol] yozasan» — muzori' shakli?", "options": ["تَكْتُبُ", "تَكْتُبِينَ", "يَكْتُبُ", "أَكْتُبُ"], "answer": 1, "explain": "أَنْتِ (sen-ayol) uchun muzori': تَكْتُبِينَ"},
            {"q": "«Yoz!» amr fe'li (erkakka, كَتَبَ):", "options": ["اُكْتُبُوا", "اُكْتُبِي", "اُكْتُبْ", "كَتَبَ"], "answer": 2, "explain": "Erkakka birlikda amr: اُكْتُبْ"},
            {"q": "«Yozinglar!» amr fe'li (erkaklarga ko'plikda, كَتَبَ):", "options": ["اُكْتُبْ", "اُكْتُبِي", "اُكْتُبُوا", "اُكْتُبَا"], "answer": 2, "explain": "Ko'plik erkaklarga amr: اُكْتُبُوا"},
            {"q": "Arab tilida fe'lning uch asosiy bo'limi (aqsom) qaysilar?", "options": ["Moziy, Muzori', Amr", "Ism, Fe'l, Harf", "Mufrod, Musanna, Jam'", "Muzakkar, Mu'annas, Mufrod"], "answer": 0, "explain": "Fe'lning uch asosiy bo'limi: Moziy (o'tgan), Muzori' (hozirgi/kelasi), Amr (buyruq)"},
            {"q": "كُتُب so'zi نimani anglatadi?", "options": ["Bitta kitob", "Ikkita kitob", "Ko'p kitoblar", "Katta kitob"], "answer": 2, "explain": "كُتُب — كِتَاب so'zining ko'pligi: kitoblar"},
            {"q": "مُدَرِّس so'zi nimani anglatadi?", "options": ["Talaba", "O'qituvchi", "Maktab", "Dars"], "answer": 1, "explain": "مُدَرِّس (mudarris) — o'qituvchi/dars beruvchi"},
            {"q": "«Sening uying» (erkakka) — muttasil olmosh bilan:", "options": ["بَيْتِي", "بَيْتُكَ", "بَيْتُكِ", "بَيْتُهُ"], "answer": 1, "explain": "Erkakka «sening» uchun ـكَ qo'shiladi: بَيْتُكَ"},
            {"q": "«Ularning maktabi» (erkaklar):", "options": ["مَدْرَسَتُنَا", "مَدْرَسَتُكُمْ", "مَدْرَسَتُهُمْ", "مَدْرَسَتُهَا"], "answer": 2, "explain": "«Ularning» (erkaklar-ko'plik) uchun ـهُمْ: مَدْرَسَتُهُمْ"},
            {"q": "مَكْتَبَة so'zi nimani anglatadi?", "options": ["Maktab", "Kutubxona", "Qalam", "Kitob"], "answer": 1, "explain": "مَكْتَبَة (maktaba) — kutubxona"},
            {"q": "طَالِبَة va طَالِب farqi nima?", "options": ["طَالِبَة o'qituvchi", "طَالِبَة talaba-qiz, طَالِب talaba-o'g'il", "طَالِب talaba-qiz", "Farqi yo'q"], "answer": 1, "explain": "طَالِب — erkak talaba, طَالِبَة — ayol talaba (ة muannas qo'shimchasi)"},
            {"q": "«Ikki talaba» (muzakkar ikkilik) arabchada:", "options": ["طَالِبُونَ", "طُلَّابٌ", "طَالِبَانِ", "طَالِبَيْنِ"], "answer": 2, "explain": "Rafe' holatda muzakkar ikkilik: طَالِبَانِ (rafe'); jarr/nasb: طَالِبَيْنِ"},
            {"q": "كَانَ fe'li nima vazifani bajaradi?", "options": ["Fe'l mavjudligini bildiradi", "O'tgan zamonda mubtadoga xabar qo'shib kesim yasaydi", "So'roq bildiradi", "Inkor bildiradi"], "answer": 1, "explain": "كَانَ — «edi» ma'nosini beradi va o'z ismini rafe', xabarini nasb qiladi"},
            {"q": "لَمْ يَكْتُبْ gapida لَمْ nima vazifani bajaradi?", "options": ["Buyruq bildiradi", "Hozirgi zamonni o'tganga aylantirib inkor qiladi", "Shart bildiradi", "So'roq bildiradi"], "answer": 1, "explain": "لَمْ + muzori' sukun bilan — o'tgan zamonning inkori: yozmadi"},
            {"q": "Arab tilida so'z negizi (asl) odatda necha harfdan iborat?", "options": ["2", "3", "4", "5"], "answer": 1, "explain": "Arab tilida aksariyat so'z negizlari 3 ta harfdan iborat (trilateral root)"},
            {"q": "مَفْعُول so'zi grammatikada nimani bildiradi?", "options": ["Bajaruvchi (Fa'il)", "Ish ob'ekti (To'ldiruvchi)", "Ega", "Sifat"], "answer": 1, "explain": "مَفْعُول (maf'ul) — ish-harakatning ob'ekti, to'ldiruvchi"},
            {"q": "فَاعِل so'zi grammatikada nimani bildiradi?", "options": ["To'ldiruvchi", "Fe'l bajaruvchisi", "Kesim", "Sifat"], "answer": 1, "explain": "فَاعِل (fa'il) — fe'lni bajaruvchi, ega"},
            {"q": "كَتَبَ fe'lida «أَنْتَ» (sen-erkak) uchun moziy shakli?", "options": ["كَتَبْتُ", "كَتَبْتَ", "كَتَبَ", "كَتَبْتِ"], "answer": 1, "explain": "أَنْتَ uchun moziy: كَتَبْتَ (oxiriga تَ qo'shiladi)"},
        ]
    },
    "nahv_test": {
        "name": "Nahv testi",
        "questions": [
            {"q": "Izofa birikmasi nima?", "options": ["Ikki fe'l birikishi", "Ot bilan sifat birikishi", "Ot bilan otning bog'lanishi (egalik)", "Ikki sifat birikishi"], "answer": 2, "explain": "إِضَافَة (izafa) — ot+ot birikmasi bo'lib, egalik munosabatini bildiradi"},
            {"q": "كِتَابُ الطَّالِبِ — bu qanday birikma?", "options": ["Sifat birikmasi", "Izofa birikmasi", "Fe'lli gap", "Mubtado-xabar"], "answer": 1, "explain": "كِتَابُ الطَّالِبِ — 'talabaning kitobi' — izofa birikmasi"},
            {"q": "Mubtado nima?", "options": ["Kesim", "To'ldiruvchi", "Ega", "Hol"], "answer": 2, "explain": "مُبْتَدَأ (mubtada') — gapning egasi"},
            {"q": "Xabar nima?", "options": ["Ega", "Kesim/xabar qism", "Aniqlovchi", "Ravish"], "answer": 1, "explain": "خَبَر (khabar) — mubtado haqida ma'lumot beruvchi qism"},
            {"q": "الْبَيْتُ كَبِيرٌ — bu gapdagi الْبَيْتُ nima?", "options": ["Xabar", "Mubtado", "Fe'l", "Hol"], "answer": 1, "explain": "الْبَيْتُ (al-baytu) — uy, bu gapda mubtado (ega) hisoblanadi"},
            {"q": "Jarr harfidan keyingi ot qaysi harakatni oladi?", "options": ["Fatha", "Damma", "Kasra", "Sukun"], "answer": 2, "explain": "فِي, مِنْ, عَلَى kabi jarr harflaridan keyingi ot kasra (jarr) oladi"},
            {"q": "أَيْنَ so'roq so'zi nimani anglatadi?", "options": ["Qachon?", "Kim?", "Qayerda?", "Qanday?"], "answer": 2, "explain": "أَيْنَ (ayna) — qayerda?"},
            {"q": "Arabchada sifat (na't) otdan qayerda keladi?", "options": ["Otdan oldin", "Otdan keyin", "Gap oxirida", "Gap boshida"], "answer": 1, "explain": "Arab tilida sifat har doim aniqlanayotgan otdan KEYIN keladi"},
            {"q": "Maf'ulun bih (to'ldiruvchi) qaysi harakatni oladi?", "options": ["Damma (rafe')", "Kasra (jarr)", "Fatha (nasb)", "Sukun"], "answer": 2, "explain": "To'ldiruvchi (maf'ulun bih) nasb holatida, ya'ni fatha bilan keladi"},
            {"q": "Fa'il (bajaruvchi) qaysi harakatni oladi?", "options": ["Fatha (nasb)", "Kasra (jarr)", "Damma (rafe')", "Sukun"], "answer": 2, "explain": "Fa'il (bajaruvchi) rafe' holatida, ya'ni damma bilan keladi"},
            {"q": "هَلْ so'roq yuklamasi nima vazifani bajaradi?", "options": ["Ha/Yo'q so'rog'ini bildiradi", "Narsa-buyum so'rog'ini bildiradi", "Shaxs so'rog'ini bildiradi", "Vaqt so'rog'ini bildiradi"], "answer": 0, "explain": "هَلْ — ha/yo'q javobini kutadigan so'roq yuklamasi"},
            {"q": "مَنْ so'roq so'zi nimani anglatadi?", "options": ["Nima?", "Qanday?", "Kim?", "Necha?"], "answer": 2, "explain": "مَنْ (man) — «kim?» degan shaxs so'rog'i"},
            {"q": "مَا so'roq so'zi nimani anglatadi?", "options": ["Kim?", "Nima?", "Qachon?", "Qanday?"], "answer": 1, "explain": "مَا (ma) — «nima?» degan narsa so'rog'i"},
            {"q": "كَيْفَ so'roq so'zi nimani anglatadi?", "options": ["Qancha?", "Qachon?", "Qanday?", "Qayerda?"], "answer": 2, "explain": "كَيْفَ (kayfa) — «qanday?» degan holat so'rog'i"},
            {"q": "مَتَى so'roq so'zi nimani anglatadi?", "options": ["Qanday?", "Qachon?", "Qayerda?", "Kim?"], "answer": 1, "explain": "مَتَى (mata) — «qachon?» degan vaqt so'rog'i"},
            {"q": "Izofada birinchi ot (muzof) qanday bo'ladi?", "options": ["ال bilan, tanvinli", "ال siz va tanvinsiz", "Tanvinli, ال siz", "ال bilan, tanvinsiz"], "answer": 1, "explain": "Muzof: ال siz VA tanvinsiz bo'ladi: كِتَابُ (كِتَابٌ emas)"},
            {"q": "Izofada ikkinchi ot (muzof ilayhi) qaysi holatda keladi?", "options": ["Rafe' (damma)", "Nasb (fatha)", "Jarr (kasra)", "Sukun"], "answer": 2, "explain": "Muzof ilayhi doim jarr (kasra) holatida keladi: كِتَابُ الطَّالِبِ"},
            {"q": "إِنَّ o'z ismiga qanday ta'sir qiladi?", "options": ["Rafe' qiladi", "Nasb qiladi", "Jarr qiladi", "Ta'sir qilmaydi"], "answer": 1, "explain": "إِنَّ o'z ismini nasb (fatha) qiladi: إِنَّ اللّٰهَ..."},
            {"q": "يَا nido yuklamasidan keyin yakka ot qanday keladi?", "options": ["Tanvinli damma (ـٌ)", "Tanvinsiz bitta damma (ـُ)", "Fatha (ـَ)", "Kasra (ـِ)"], "answer": 1, "explain": "يَا dan keyin yakka ot tanvinsiz bitta damma bilan keladi: يَا مُحَمَّدُ"},
            {"q": "كَانَ o'z ismiga qanday ta'sir qiladi?", "options": ["Nasb qiladi", "Rafe' qiladi", "Jarr qiladi", "Sukun qo'yadi"], "answer": 1, "explain": "كَانَ o'z ismini rafe' (damma) qolpturadi: كَانَ الطَّالِبُ..."},
            {"q": "كَانَ o'z xabariga qanday ta'sir qiladi?", "options": ["Rafe' qiladi", "Jarr qiladi", "Nasb qiladi", "Sukun qo'yadi"], "answer": 2, "explain": "كَانَ o'z xabarini nasb (fatha) qiladi: كَانَ الطَّالِبُ مُجْتَهِدًا"},
            {"q": "الْكِتَابُ الْجَدِيدُ — sifat birikmasi to'g'rimi?", "options": ["Ha, to'g'ri", "Yo'q, izofa", "Yo'q, fe'lli gap", "Yo'q, so'roq gapi"], "answer": 0, "explain": "Ikkalasi ham ma'rifa (ال bilan) va bir xil kelishikda — to'g'ri sifat birikmasi"},
            {"q": "عَلَى jarr harfi nimani bildiradi?", "options": ["...dan", "...ga", "...ustida", "...bilan"], "answer": 2, "explain": "عَلَى — «ustida/ustiga» ma'nosini beradigan jarr harfi"},
            {"q": "مِنْ jarr harfi nimani bildiradi?", "options": ["...ga", "...dan", "...bilan", "...uchun"], "answer": 1, "explain": "مِنْ — «...dan» ma'nosini beradigan jarr harfi"},
            {"q": "بَيْنَ zarfi nimani bildiradi?", "options": ["Oldida", "Ortida", "Orasida", "Ustida"], "answer": 2, "explain": "بَيْنَ — «orasida» degan makon zarfi"},
            {"q": "Arab tilida oddiy gap (jumlai ismiya) tartibı qanday?", "options": ["Kesim — Ega", "Ega (Mubtado) — Kesim (Xabar)", "Fe'l — Ega — To'ldiruvchi", "To'ldiruvchi — Fe'l — Ega"], "answer": 1, "explain": "Jumlai ismiya (otli gap): Mubtado (ega) + Xabar (kesim)"},
            {"q": "Arab tilida fe'lli gap (jumlai fe'liya) tartibı qanday?", "options": ["Ega — Fe'l — To'ldiruvchi", "Fe'l — Ega (Fa'il) — To'ldiruvchi", "To'ldiruvchi — Fe'l — Ega", "Kesim — Ega"], "answer": 1, "explain": "Jumlai fe'liya: Fe'l + Fa'il (ega) + Maf'ul (to'ldiruvchi)"},
            {"q": "لَيْسَ fe'li nima ma'noni bildiradi?", "options": ["Bor", "Yo'q edi / ... emas edi", "Boriladi", "Borish kerak"], "answer": 1, "explain": "لَيْسَ — «...emas» inkor fe'li, كَانَ ning inkori"},
            {"q": "هٰذَا va هٰذِهِ farqi nima?", "options": ["هٰذَا ko'plik, هٰذِهِ birlik", "هٰذَا muzakkar, هٰذِهِ mu'annas", "هٰذَا uzoq, هٰذِهِ yaqin", "Farqi yo'q"], "answer": 1, "explain": "هٰذَا — muzakkar (erkak) uchun, هٰذِهِ — mu'annas (ayol) uchun ko'rsatish olmoshi"},
            {"q": "ذٰلِكَ va تِلْكَ farqi nima?", "options": ["ذٰلِكَ yaqin, تِلْكَ uzoq", "ذٰلِكَ muzakkar-uzoq, تِلْكَ mu'annas-uzoq", "ذٰلِكَ mu'annas, تِلْكَ muzakkar", "Farqi yo'q"], "answer": 1, "explain": "ذٰلِكَ — uzoq muzakkar uchun, تِلْكَ — uzoq mu'annas uchun ko'rsatish olmoshi"},
        ]
    },
    "vocab_test": {
        "name": "Lug'at testi",
        "questions": [
            {"q": "أَب so'zi nimani anglatadi?", "options": ["ona", "ota", "aka", "o'g'il"], "answer": 1, "explain": "أَب (ab) — ota"},
            {"q": "مَاء so'zi nimani anglatadi?", "options": ["non", "go'sht", "suv", "sut"], "answer": 2, "explain": "مَاء (ma') — suv"},
            {"q": "مَدْرَسَة so'zi nimani anglatadi?", "options": ["masjid", "bozor", "maktab", "uy"], "answer": 2, "explain": "مَدْرَسَة (madrasa) — maktab"},
            {"q": "طَبِيب kimni anglatadi?", "options": ["o'qituvchi", "shifokor", "dehqon", "talaba"], "answer": 1, "explain": "طَبِيب (tabib) — shifokor"},
            {"q": "قَمَر nimani anglatadi?", "options": ["quyosh", "yulduz", "oy", "bulut"], "answer": 2, "explain": "قَمَر (qamar) — oy"},
            {"q": "خَمْسَة qaysi son?", "options": ["uch", "to'rt", "besh", "olti"], "answer": 2, "explain": "خَمْسَة (khamsa) — besh (5)"},
            {"q": "أَبْيَض qaysi rang?", "options": ["qora", "oq", "qizil", "yashil"], "answer": 1, "explain": "أَبْيَض (abyad) — oq rang"},
            {"q": "صَبَاح nimani anglatadi?", "options": ["kecha", "tong / ertalab", "hafta", "yil"], "answer": 1, "explain": "صَبَاح (sabah) — tong / ertalab"},
            {"q": "أُمّ so'zi nimani anglatadi?", "options": ["Opa", "Xola", "Ona", "Buvisi"], "answer": 2, "explain": "أُمّ (umm) — ona"},
            {"q": "أَخ so'zi kimni bildiradi?", "options": ["Do'st", "Aka yoki uka", "Amaki", "Qo'shni"], "answer": 1, "explain": "أَخ (akh) — aka yoki uka (erkak uka/aka)"},
            {"q": "أُخْت so'zi kimni bildiradi?", "options": ["Ona", "Xola", "Opa yoki singil", "Buvisi"], "answer": 2, "explain": "أُخْت (ukht) — opa yoki singil (ayol)"},
            {"q": "بَيْت so'zi nimani anglatadi?", "options": ["Ofis", "Maktab", "Uy", "Do'kon"], "answer": 2, "explain": "بَيْت (bayt) — uy"},
            {"q": "نَهْر so'zi nimani anglatadi?", "options": ["Dengiz", "Ko'l", "Daryo", "Kanal"], "answer": 2, "explain": "نَهْر (nahr) — daryo"},
            {"q": "بَحْر so'zi nimani anglatadi?", "options": ["Daryo", "Ko'l", "Dengiz", "Buloq"], "answer": 2, "explain": "بَحْر (bahr) — dengiz"},
            {"q": "جَبَل so'zi nimani anglatadi?", "options": ["Tepalik", "Tog'", "Cho'l", "O'rmon"], "answer": 1, "explain": "جَبَل (jabal) — tog'"},
            {"q": "وَاحِد qaysi son?", "options": ["ikki", "bir", "uch", "o'n"], "answer": 1, "explain": "وَاحِد (wahid) — bir (1)"},
            {"q": "عَشَرَة qaysi son?", "options": ["besh", "yetti", "o'n", "yigirma"], "answer": 2, "explain": "عَشَرَة ('ashara) — o'n (10)"},
            {"q": "أَسْوَد qaysi rang?", "options": ["oq", "qizil", "yashil", "qora"], "answer": 3, "explain": "أَسْوَد (aswad) — qora rang"},
            {"q": "أَحْمَر qaysi rang?", "options": ["ko'k", "qizil", "sariq", "yashil"], "answer": 1, "explain": "أَحْمَر (ahmar) — qizil rang"},
            {"q": "أَصْفَر qaysi rang?", "options": ["sariq", "ko'k", "qora", "yashil"], "answer": 0, "explain": "أَصْفَر (asfar) — sariq rang"},
            {"q": "أَزْرَق qaysi rang?", "options": ["yashil", "ko'k", "binafsha", "qizil"], "answer": 1, "explain": "أَزْرَق (azraq) — ko'k rang"},
            {"q": "خُبْز so'zi nimani anglatadi?", "options": ["Guruch", "Non", "Go'sht", "Tuz"], "answer": 1, "explain": "خُبْز (khubz) — non"},
            {"q": "لَحْم so'zi nimani anglatadi?", "options": ["Suv", "Ot", "Go'sht", "Meva"], "answer": 2, "explain": "لَحْم (lahm) — go'sht"},
            {"q": "تُفَّاح so'zi nimani anglatadi?", "options": ["Uzum", "Olma", "O'rik", "Shaftoli"], "answer": 1, "explain": "تُفَّاح (tuffah) — olma"},
            {"q": "عِنَب so'zi nimani anglatadi?", "options": ["Olma", "Nok", "Uzum", "Anjir"], "answer": 2, "explain": "عِنَب ('inab) — uzum"},
            {"q": "يَوْم so'zi nimani anglatadi?", "options": ["Hafta", "Oy", "Yil", "Kun"], "answer": 3, "explain": "يَوْم (yawm) — kun"},
            {"q": "أُسْبُوع so'zi nimani anglatadi?", "options": ["Kun", "Hafta", "Oy", "Yil"], "answer": 1, "explain": "أُسْبُوع (usbu') — hafta"},
            {"q": "شَهْر so'zi nimani anglatadi?", "options": ["Kun", "Hafta", "Oy", "Yil"], "answer": 2, "explain": "شَهْر (shahr) — oy (calendar month)"},
            {"q": "سَنَة so'zi nimani anglatadi?", "options": ["Kun", "Hafta", "Oy", "Yil"], "answer": 3, "explain": "سَنَة (sana) — yil"},
            {"q": "مَسَاء so'zi nimani anglatadi?", "options": ["Tong", "Tushlik", "Kechqurun", "Kecha"], "answer": 2, "explain": "مَسَاء (masa') — kechqurun / oqshom"},
            {"q": "لَيْل so'zi nimani anglatadi?", "options": ["Kun", "Tong", "Tush", "Tun/kecha"], "answer": 3, "explain": "لَيْل (layl) — tun / kecha"},
            {"q": "سَيَّارَة so'zi nimani anglatadi?", "options": ["Poyezd", "Samolyot", "Mashina", "Kema"], "answer": 2, "explain": "سَيَّارَة (sayyara) — mashina / avtomobil"},
            {"q": "طَائِرَة so'zi nimani anglatadi?", "options": ["Mashina", "Poyezd", "Kema", "Samolyot"], "answer": 3, "explain": "طَائِرَة (ta'ira) — samolyot"},
            {"q": "مُهَنْدِس kimni anglatadi?", "options": ["Shifokor", "Muhandis (injener)", "Haydovchi", "Savdogar"], "answer": 1, "explain": "مُهَنْدِس (muhandis) — muhandis / injener"},
            {"q": "فَلَّاح kimni anglatadi?", "options": ["Baliqchi", "Dehqon", "Cho'pon", "Savdogar"], "answer": 1, "explain": "فَلَّاح (fallah) — dehqon"},
            {"q": "مَطَار so'zi nimani anglatadi?", "options": ["Vokzal", "Port", "Aeroport", "Avtostansiya"], "answer": 2, "explain": "مَطَار (matar) — aeroport"},
            {"q": "مُسْتَشْفَى so'zi nimani anglatadi?", "options": ["Maktab", "Kasalxona", "Kutubxona", "Do'kon"], "answer": 1, "explain": "مُسْتَشْفَى (mustashfa) — kasalxona"},
            {"q": "جَامِعَة so'zi nimani anglatadi?", "options": ["Maktab", "Universitet", "Masjid", "Kutubxona"], "answer": 1, "explain": "جَامِعَة (jami'a) — universitet"},
            {"q": "سَاعَة so'zi nimani anglatadi?", "options": ["Kun", "Minut", "Soat", "Daqiqa"], "answer": 2, "explain": "سَاعَة (sa'a) — soat (vaqt birligi va soat asbob)"},
            {"q": "ثَلَاثَة qaysi son?", "options": ["ikki", "to'rt", "uch", "olti"], "answer": 2, "explain": "ثَلَاثَة (thalatha) — uch (3)"},
        ]
    },
    "phrases_test": {
        "name": "Kundalik iboralar testi",
        "questions": [
            {"q": "السَّلَامُ عَلَيْكُمْ — bu iboraning to'g'ri javobi:", "options": ["صَبَاحُ الْخَيْرِ", "وَعَلَيْكُمُ السَّلَامُ", "مَعَ السَّلَامَةِ", "إِلَى اللِّقَاءِ"], "answer": 1, "explain": "Salomlashuvga javob: وَعَلَيْكُمُ السَّلَامُ"},
            {"q": "كَيْفَ حَالُكَ؟ so'rog'iga odatdagi javob:", "options": ["لَا أَعْرِفُ", "بِخَيْرٍ، الْحَمْدُ لِلّٰهِ", "مَعَ السَّلَامَةِ", "أَهْلًا وَسَهْلًا"], "answer": 1, "explain": "«Yaxshiman, Allohga shukur» — بِخَيْرٍ، الْحَمْدُ لِلّٰهِ"},
            {"q": "«Xayrli tong!» arabchada:", "options": ["مَسَاءُ الْخَيْرِ", "تُصْبِحُ عَلَى خَيْرٍ", "صَبَاحُ الْخَيْرِ", "أَهْلًا"], "answer": 2, "explain": "صَبَاحُ الْخَيْرِ — xayrli tong! Javobi: صَبَاحُ النُّورِ"},
            {"q": "«Xayrli kech!» arabchada:", "options": ["صَبَاحُ الْخَيْرِ", "مَسَاءُ الْخَيْرِ", "لَيْلَةً سَعِيدَةً", "مَرْحَبًا"], "answer": 1, "explain": "مَسَاءُ الْخَيْرِ — xayrli kech! Javobi: مَسَاءُ النُّورِ"},
            {"q": "«Rahmat!» arabchada:", "options": ["عَفْوًا", "آسِفٌ", "شُكْرًا", "نَعَمْ"], "answer": 2, "explain": "شُكْرًا — rahmat! (شُكْرًا جَزِيلًا — katta rahmat!)"},
            {"q": "«Marhamat (siz xush kelibsiz)» / «Iltimos» arabchada:", "options": ["شُكْرًا", "مِنْ فَضْلِكَ", "عَفْوًا", "بِالتَّوْفِيقِ"], "answer": 2, "explain": "عَفْوًا — xush kelibsiz / marhamat; مِنْ فَضْلِكَ — iltimos (so'ralganda)"},
            {"q": "«Kechirasiz / Uzr» arabchada:", "options": ["شُكْرًا", "نَعَمْ", "آسِفٌ / عَفْوًا", "لَا"], "answer": 2, "explain": "آسِفٌ — uzr so'rash; عَفْوًا — kechirasiz (diqqat jalb qilganda)"},
            {"q": "«Ha» arabchada:", "options": ["لَا", "نَعَمْ", "بَلَى", "أَجَلْ"], "answer": 1, "explain": "نَعَمْ — ha (umumiy tasdiqlash)"},
            {"q": "«Yo'q» arabchada:", "options": ["نَعَمْ", "بَلَى", "لَا", "أَجَلْ"], "answer": 2, "explain": "لَا — yo'q (inkor)"},
            {"q": "«Ko'rishguncha!» arabchada:", "options": ["أَهْلًا", "مَعَ السَّلَامَةِ", "إِلَى اللِّقَاءِ", "تُصْبِحُ عَلَى خَيْرٍ"], "answer": 2, "explain": "إِلَى اللِّقَاءِ — ko'rishguncha! (Xayr demaning so'nggi turi)"},
            {"q": "«Xayr (ketayotganga)» arabchada:", "options": ["مَعَ السَّلَامَةِ", "أَهْلًا وَسَهْلًا", "صَبَاحُ الْخَيْرِ", "بِخَيْرٍ"], "answer": 0, "explain": "مَعَ السَّلَامَةِ — xayr / sog' bo'ling (jo'nayotganga aytiladi)"},
            {"q": "«Xush kelibsiz!» arabchada:", "options": ["مَعَ السَّلَامَةِ", "شُكْرًا", "أَهْلًا وَسَهْلًا", "بِخَيْرٍ"], "answer": 2, "explain": "أَهْلًا وَسَهْلًا — xush kelibsiz!"},
            {"q": "«Mening ismim ...» arabchada:", "options": ["مَا اسْمُكَ؟", "اِسْمِي ...", "أَنَا مِنْ ...", "كَيْفَ حَالُكَ؟"], "answer": 1, "explain": "اِسْمِي ... — mening ismim ... (isming nima? — مَا اسْمُكَ؟)"},
            {"q": "«Bilmayman» arabchada:", "options": ["أَعْرِفُ", "لَا أَعْرِفُ", "فَهِمْتُ", "لَمْ أَفْهَمْ"], "answer": 1, "explain": "لَا أَعْرِفُ — bilmayman"},
            {"q": "«Tushunmadim» arabchada:", "options": ["فَهِمْتُ", "لَا أَعْرِفُ", "لَمْ أَفْهَمْ", "أُرِيدُ"], "answer": 2, "explain": "لَمْ أَفْهَمْ — tushunmadim"},
            {"q": "«Iltimos sekinroq gapiring» arabchada:", "options": ["تَكَلَّمْ بِسُرْعَةٍ", "تَكَلَّمْ بِبُطْءٍ مِنْ فَضْلِكَ", "أَعِدْ مِنْ فَضْلِكَ", "لَا أَفْهَمُ"], "answer": 1, "explain": "تَكَلَّمْ بِبُطْءٍ مِنْ فَضْلِكَ — iltimos sekinroq gapiring"},
            {"q": "«Qayta ayting» arabchada:", "options": ["تَكَلَّمْ بِبُطْءٍ", "أَعِدْ مِنْ فَضْلِكَ", "لَا أَفْهَمُ", "فَهِمْتُ"], "answer": 1, "explain": "أَعِدْ مِنْ فَضْلِكَ — iltimos qaytaring / qayta ayting"},
            {"q": "بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيمِ — qachon aytiladi?", "options": ["Ovqatdan keyin", "Uxlashdan oldin", "Har bir ish boshida", "Uyg'onganda"], "answer": 2, "explain": "Bismillah — har bir ish boshida, ya'ni har narsa boshlanganda aytiladi"},
            {"q": "الْحَمْدُ لِلّٰهِ — qachon aytiladi?", "options": ["Ish boshida", "Aksiranda", "Har qanday sog'liq/ne'mat uchun shukur sifatida", "Xayr aytganda"], "answer": 2, "explain": "Alhamdulillah — shukronalik iborasi, ne'mat/xayr-ehson uchun"},
            {"q": "يَرْحَمُكَ اللّٰهُ — qachon aytiladi?", "options": ["Salomlashganda", "Aksirgan odamga javob sifatida", "Xayrlashganda", "Ovqatlanishdan oldin"], "answer": 1, "explain": "Aksirgan «الْحَمْدُ لِلّٰهِ» deganda unga «يَرْحَمُكَ اللّٰهُ» deyiladi"},
            {"q": "«Alloh qabul qilsin» arabchada:", "options": ["بِإِذْنِ اللّٰهِ", "تَقَبَّلَ اللّٰهُ مِنَّا وَمِنْكُمْ", "جَزَاكَ اللّٰهُ خَيْرًا", "سُبْحَانَ اللّٰهِ"], "answer": 1, "explain": "تَقَبَّلَ اللّٰهُ مِنَّا وَمِنْكُمْ — Alloh bizdan va sizdan qabul qilsin"},
            {"q": "جَزَاكَ اللّٰهُ خَيْرًا iborasi nimani anglatadi?", "options": ["Alloh asrasin", "Alloh yaxshilik bilan mukofotlasin", "Alloh kechirsin", "Alloh qabul qilsin"], "answer": 1, "explain": "جَزَاكَ اللّٰهُ خَيْرًا — Alloh yaxshilik bilan mukofotlasin (rahmatga javob)"},
            {"q": "«Qayerdan kelasiz?» arabchada:", "options": ["مَنْ أَنْتَ؟", "أَيْنَ تَسْكُنُ؟", "مِنْ أَيْنَ أَنْتَ؟", "كَمْ عُمْرُكَ؟"], "answer": 2, "explain": "مِنْ أَيْنَ أَنْتَ؟ — siz qayerdansiz?"},
            {"q": "«Nechanchi yoshdasiz?» arabchada:", "options": ["مَا اسْمُكَ؟", "كَمْ عُمْرُكَ؟", "مَاذَا تَعْمَلُ؟", "أَيْنَ تَسْكُنُ؟"], "answer": 1, "explain": "كَمْ عُمْرُكَ؟ — yoshingiz nechada?"},
            {"q": "«Muborak bo'lsin!» arabchada:", "options": ["بِالتَّوْفِيقِ", "مَبْرُوكَ / أَلْف مَبْرُوكٍ", "بِخَيْرٍ", "جَزَاكَ اللّٰهُ خَيْرًا"], "answer": 1, "explain": "مَبْرُوكَ — muborak bo'lsin! (tabriklar)"},
        ]
    },
    "tajvid_read_test": {
        "name": "Qiroat va imlo testi",
        "questions": [
            {"q": "بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيمِ — nechta so'z?", "options": ["3", "4", "5", "6"], "answer": 1, "explain": "Bismillah 4 ta so'zdan iborat: بِسْمِ | اللّٰهِ | الرَّحْمٰنِ | الرَّحِيمِ"},
            {"q": "الرَّحْمٰنُ so'zida ال qanday o'qiladi?", "options": ["al-Rahmanu", "ar-Rahmanu", "il-Rahmanu", "ul-Rahmanu"], "answer": 1, "explain": "ر shamsiy harf, ل o'qilmaydi, ر ikkilanadi: ar-Rahmanu"},
            {"q": "الرَّحِيمُ so'zining ma'nosi:", "options": ["Qudratli", "Kuchli", "Rahm-shafqatli", "Biluvchi"], "answer": 2, "explain": "الرَّحِيمُ — rahm-shafqatli, rahmat ko'rsatuvchi (Allohning ismi)"},
            {"q": "اللّٰهُ so'zida tashdid qaysi harfda?", "options": ["ا", "ل (birinchi)", "ل (ikkinchi)", "ه"], "answer": 2, "explain": "الله so'zida ikkinchi ل harfida shadda bor: Allohu (yo'g'on / tafxim bilan)"},
            {"q": "قُلْ هُوَ اللّٰهُ أَحَدٌ — qaysi suraning birinchi oyati?", "options": ["Surah Al-Fatiha", "Surah Al-Ikhlas", "Surah Al-Falaq", "Surah An-Nas"], "answer": 1, "explain": "قُلْ هُوَ اللّٰهُ أَحَدٌ — Surah Al-Ikhlas (112-sura)ning birinchi oyati"},
            {"q": "أَعُوذُ بِاللّٰهِ مِنَ الشَّيْطَانِ الرَّجِيمِ — bu nima?", "options": ["Basmalah", "Ta'avvuz", "Tahmid", "Tasbeh"], "answer": 1, "explain": "Ta'avvuz — Qur'on o'qishdan oldin aytiladi"},
            {"q": "سُبْحَانَ اللّٰهِ iborasi nimani anglatadi?", "options": ["Allohga shukur", "Alloh poktir / Alloh subhon", "Alloh ulug'", "Alloh kechirsin"], "answer": 1, "explain": "سُبْحَانَ اللّٰهِ — Alloh har qanday nuqsondan pokdir"},
            {"q": "أَللّٰهُ أَكْبَرُ iborasi nimani anglatadi?", "options": ["Allohga shukur", "Alloh kechirsin", "Alloh har narsadan ulug'", "Alloh bir"], "answer": 2, "explain": "أَللّٰهُ أَكْبَرُ — Alloh (hamma narsadan) buyukdir / ulug'dir"},
            {"q": "لَا إِلٰهَ إِلَّا اللّٰهُ — bu nimaning asosi?", "options": ["Namoz", "Tavhid (Allohning yagonaligi) kalimasi", "Du'o", "Zikr"], "answer": 1, "explain": "لَا إِلٰهَ إِلَّا اللّٰهُ — tavhid kalimasi: Allohdan boshqa iloh yo'q"},
            {"q": "مُحَمَّدٌ رَسُولُ اللّٰهِ — ma'nosi:", "options": ["Muhammad Allohning do'sti", "Muhammad Allohning elchisi/rasuli", "Muhammad Allohning bandasi", "Muhammad Allohning kitobi"], "answer": 1, "explain": "مُحَمَّدٌ رَسُولُ اللّٰهِ — Muhammad Allohning rasuli/elchisi"},
            {"q": "الْفَاتِحَة surasida nechta oyat bor?", "options": ["5", "6", "7", "8"], "answer": 2, "explain": "Al-Fotiha surasi 7 ta oyatdan iborat (بِسْمِ اللّٰهِ... bilan birga)"},
            {"q": "الرَّحْمٰنِ so'zidagi مٰ belgisi nima?", "options": ["Qisqa «a»", "Cho'ziq «ā» (alif maqsura bilan mad)", "Sukun", "Kasra"], "answer": 1, "explain": "مٰ — fathadan keyin alif kelgan cho'ziq «ā»: Rahmāni"},
            {"q": "إِيَّاكَ نَعْبُدُ — ma'nosi:", "options": ["Faqat Seni sevamiz", "Faqat Sendan so'raymiz", "Faqat Sengagina ibodat qilamiz", "Faqat Seni bilabmiz"], "answer": 2, "explain": "إِيَّاكَ نَعْبُدُ — faqat Sengagina ibodat qilamiz (Al-Fotiha 5-oyat)"},
            {"q": "وَإِيَّاكَ نَسْتَعِينُ — ma'nosi:", "options": ["Faqat Sengagina ibodat qilamiz", "Faqat Sendan yordam so'raymiz", "Sendan qo'rqamiz", "Seni sevamiz"], "answer": 1, "explain": "وَإِيَّاكَ نَسْتَعِينُ — faqat Sendan yordam so'raymiz (Al-Fotiha 5-oyat davomi)"},
            {"q": "اِهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ — ma'nosi:", "options": ["Bizni to'g'ri yo'lda saqla", "Bizni to'g'ri yo'lga hidoyat qil", "Bizga kitob ber", "Bizni kechir"], "answer": 1, "explain": "اِهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ — bizni to'g'ri yo'lga hidoyat qil (Al-Fotiha 6-oyat)"},
            {"q": "الْقُرْآنُ الْكَرِيمُ — qanday tarjima qilinadi?", "options": ["Ulug' Qur'on", "Muqaddas Qur'on", "Mukarram Qur'on", "Buyuk Qur'on"], "answer": 2, "explain": "الْكَرِيمُ — mukarram/sharafli; Qur'oni Karim — Mukarram Qur'on"},
            {"q": "الصَّلَاةُ so'zi nimani anglatadi?", "options": ["Ro'za", "Namoz", "Zakot", "Haj"], "answer": 1, "explain": "الصَّلَاةُ — namoz (Islomning ikkinchi rukni)"},
            {"q": "الزَّكَاةُ so'zi nimani anglatadi?", "options": ["Namoz", "Ro'za", "Zakot", "Haj"], "answer": 2, "explain": "الزَّكَاةُ — zakot (Islomning uchinchi rukni)"},
            {"q": "الصَّوْمُ so'zi nimani anglatadi?", "options": ["Namoz", "Ro'za", "Zakot", "Haj"], "answer": 1, "explain": "الصَّوْمُ — ro'za (Islomning to'rtinchi rukni)"},
            {"q": "الْحَجُّ so'zi nimani anglatadi?", "options": ["Zakot", "Ro'za", "Namoz", "Haj"], "answer": 3, "explain": "الْحَجُّ — haj (Islomning beshinchi rukni)"},
            {"q": "رَمَضَانُ so'zi nimani anglatadi?", "options": ["Haj oyi", "Muborak ro'za oyi", "Bayram", "Jumanoz"], "answer": 1, "explain": "رَمَضَانُ — muborak Ramazon oyi (ro'za tutiladi)"},
            {"q": "الْمَسْجِدُ الْحَرَامُ qayerda joylashgan?", "options": ["Madina", "Quddus", "Makka", "Bag'dod"], "answer": 2, "explain": "الْمَسْجِدُ الْحَرَامُ — Makkai Mukarramada joylashgan"},
            {"q": "الْكَعْبَةُ so'zi nimani anglatadi va qayerda?", "options": ["Ka'ba — Madinada", "Ka'ba — Makkada", "Ka'ba — Quddusda", "Ka'ba — Istanbulda"], "answer": 1, "explain": "الْكَعْبَةُ — Ka'ba, Makkai Mukarramada, Masjidil Haromdagi muqaddas ibodat uyi"},
            {"q": "النَّبِيُّ so'zi nimani anglatadi?", "options": ["Sahoba", "Imam", "Payg'ambar", "Olim"], "answer": 2, "explain": "النَّبِيُّ (an-nabiyy) — payg'ambar"},
            {"q": "الصَّحَابَةُ so'zi kimlarni bildiradi?", "options": ["Tobe'inlar", "Payg'ambar sahoblari", "Olimlar", "Imomlar"], "answer": 1, "explain": "الصَّحَابَةُ — Payg'ambarimiz (s.a.v.)ning sahoblari"},
        ]
    },
}

TEST_SESSION_KIND = "test"

def _build_questions(topic: str) -> list[dict] | None:
    if topic == "mixed_test":
        pool = []
        for t in TESTS.values():
            pool.extend(t["questions"])
        random.shuffle(pool)
        return pool[:15]
    test = TESTS.get(topic)
    if not test:
        return None
    qs = test["questions"].copy()
    random.shuffle(qs)
    return qs[:10]

def _topic_title(topic: str) -> str:
    if topic == "mixed_test":
        return "Umumiy imtihon"
    return TESTS[topic]["name"]

@router.message(F.text == "📝 Testlar")
async def show_tests(message: Message):
    await message.answer(
        "📝 <b>Testlar bo'limi</b>\n\n"
        "Bilimingizni sinab ko'ring! Har safar 10 ta tasodifiy savol:\n"
        "• 🔤 Alifbo va harakatlar (30 ta baza)\n"
        "• 📚 Sarf testi (30 ta baza)\n"
        "• 📐 Nahv testi (30 ta baza)\n"
        "• 📖 Lug'at testi (40 ta baza)\n"
        "• 💬 Kundalik iboralar (25 ta baza)\n"
        "• 🕌 Qiroat va imlo (25 ta baza)\n"
        "• 🌟 Umumiy imtihon (180 tadan 15 savol)\n\n"
        "Test mavzusini tanlang:",
        reply_markup=test_topics_kb()
    )

@router.callback_query(F.data == "tests_menu")
async def cb_tests_menu(call: CallbackQuery):
    await call.message.edit_text(
        "📝 <b>Testlar bo'limi</b>\n\n"
        "Test mavzusini tanlang:",
        reply_markup=test_topics_kb()
    )
    await call.answer()

@router.callback_query(F.data.startswith("test_start:"))
async def start_test(call: CallbackQuery):
    topic = call.data.split(":")[1]
    questions = _build_questions(topic)
    if not questions:
        await call.answer("Test topilmadi!", show_alert=True)
        return
    state = {
        "topic": topic,
        "questions": questions,
        "current": 0,
        "score": 0,
        "answered": False,
    }
    await save_session(call.from_user.id, TEST_SESSION_KIND, state)
    await _send_question(call.message, call.from_user.id, edit=True, state=state)
    await call.answer()

async def _send_question(message, user_id: int, edit: bool = False, state: dict | None = None):
    if state is None:
        state = await load_session(user_id, TEST_SESSION_KIND)
    if not state:
        return
    q_idx = state["current"]
    questions = state["questions"]
    if q_idx >= len(questions):
        return
    q = questions[q_idx]
    topic = state["topic"]
    text = (
        f"📝 <b>{_topic_title(topic)}</b>\n\n"
        f"❓ <b>Savol {q_idx + 1}/{len(questions)}:</b>\n"
        f"{q['q']}"
    )
    kb = test_answers_kb(q["options"], q_idx, topic)
    if edit:
        await message.edit_text(text, reply_markup=kb)
    else:
        await message.answer(text, reply_markup=kb)

@router.callback_query(F.data.startswith("answer:"))
async def process_answer(call: CallbackQuery):
    parts = call.data.split(":")
    topic, q_idx_str, chosen_str = parts[1], parts[2], parts[3]
    q_idx = int(q_idx_str)
    chosen = int(chosen_str)
    state = await load_session(call.from_user.id, TEST_SESSION_KIND)
    if not state:
        await call.answer("Test sessiyasi tugagan. Yangidan boshlang!", show_alert=True)
        return
    if state["topic"] != topic or state["current"] != q_idx or state.get("answered"):
        await call.answer("Bu savolga allaqachon javob berilgan yoki test yangilangan!", show_alert=True)
        return

    state["answered"] = True
    q = state["questions"][q_idx]
    correct = q["answer"]
    is_correct = chosen == correct
    if is_correct:
        state["score"] += 1
    result_text = "✅ To'g'ri!" if is_correct else f"❌ Noto'g'ri! To'g'ri javob: <b>{q['options'][correct]}</b>"
    explain_text = f"\n\n💡 <i>{q['explain']}</i>"

    total_q = len(state["questions"])
    current_q = q_idx + 1

    if current_q >= total_q:
        score = state["score"]
        await save_test_result(call.from_user.id, topic, score, total_q)
        await delete_session(call.from_user.id, TEST_SESSION_KIND)
        percent = round(score / total_q * 100)
        grade = "🌟 A'lo!" if percent >= 90 else "👍 Yaxshi!" if percent >= 70 else "💪 Davom eting!"
        await call.message.edit_text(
            f"{result_text}{explain_text}\n\n"
            f"━━━━━━━━━━━━━━\n"
            f"🏁 <b>Test yakunlandi!</b>\n\n"
            f"📊 Natija: <b>{score}/{total_q}</b> ({percent}%)\n"
            f"{grade}",
            reply_markup=test_finish_kb()
        )
    else:
        await save_session(call.from_user.id, TEST_SESSION_KIND, state)
        await call.message.edit_text(
            f"📝 Savol {current_q}/{total_q}:\n{q['q']}\n\n"
            f"{result_text}{explain_text}",
            reply_markup=test_next_kb(topic, q_idx + 1)
        )
    await call.answer()

@router.callback_query(F.data.startswith("test_next:"))
async def test_next(call: CallbackQuery):
    parts = call.data.split(":")
    topic, next_idx_str = parts[1], parts[2]
    next_idx = int(next_idx_str)
    state = await load_session(call.from_user.id, TEST_SESSION_KIND)
    if not state or state["topic"] != topic:
        await call.answer("Test holati topilmadi. Yangidan boshlang!", show_alert=True)
        return
    state["current"] = next_idx
    state["answered"] = False
    await save_session(call.from_user.id, TEST_SESSION_KIND, state)
    await _send_question(call.message, call.from_user.id, edit=True, state=state)
    await call.answer()
