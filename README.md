# Darul Ifta Deoband — Offline Fatawa Search Engine

---

## 📦 Dataset files moved to a GitHub Release (December 2026)

The account's **Git LFS storage quota (10 GB) was exhausted**, so the large
data files that were tracked via Git LFS have been **moved out of the
repository** to the **[data-v1 release](../../releases/tag/data-v1)** — release assets are
free and do not count against the LFS quota.

Moved: `darulifta_deoband_qa.jsonl`, `ur/deobandUrduAll.AM`, `eng/0deobandEngAll.html`, `gmaktab.exe`. Deleted: the `.json` array duplicates (`darulifta_deoband_qa.json`, `deoband_qa.json`). The web app's production chunks (`data/fatawa_*.json`) were plain git files and remain untouched.

> History was rewritten with `git filter-repo` so the old LFS objects can be
> garbage-collected; commit hashes before 2026-12-26 have changed.



An offline-first browser search engine for **66,069 unique** (**70,282 total**) Urdu, English, and Hindi Fatawa (Q&A) from **Darul Uloom Deoband (Darul Ifta)**, powered by client-side IndexedDB caching (`localforage`), Urdu synonym expansion, diacritic-insensitive matching, and regular expression (Regex) search.

**Live Site:** https://yasinullah.github.io/Maktabatullah-0Deoband/

## Purpose

Designed for researchers, students, and everyday readers who want fast, offline, bilingual access to Darul Ifta Deoband rulings without relying on slow online round-trips for every query. Once loaded on the first visit, the compacted Q&A index is cached locally in the browser's IndexedDB so subsequent visits and searches run instantaneously.

## Dataset (`darulifta_deoband_qa.json` / `.jsonl` & `data/fatawa_*.json`)

- **66,069** unique Fatawa (`70,282` total records with `4,213` marked duplicates automatically excluded)
- Includes Fatwa numbers, categories/topics, dates, and direct links to `darulifta-deoband.com` where available.
- **Sync from public release:** run `py -3 update_from_release.py --download` to fetch the latest `darulifta_deoband_qa.jsonl` from `Islamic-Fatwa-QA-Corpus` `data-latest` release and rebuild `data/fatawa_*.json` + `data/manifest.json`.

## Features

- **Offline-First PWA:** Installable on desktop and mobile. A service worker caches the app shell and a persistent IndexedDB copy of the full dataset is saved on first load, so searches work completely without internet afterwards.
- **Full-Screen First-Time Loader:** Progress bar with downloaded size / percentage and clear Urdu status messages on initial cache setup.
- **Diacritic-Insensitive Search:** Ignores Arabic/Urdu tashkeel and normalizes character variants (`ا/آ/أ/إ`, `ک/ك`, `ی/ي/ى`, `ہ/ھ/ة/ۃ`, `و/ؤ`).
- **Urdu Synonym Expansion:** Expands common fiqhi/Urdu synonyms automatically via `fatawa.js`.
- **Regex & Multi-Term Filtering:** Supports Urdu punctuation shortcuts, OR (`&`) / word-group (`/`) queries, and secondary instant filtering within results.
- **Language Filter:** Switch anytime between `تمام` (All), `اردو` (Urdu), `हिन्दी` (Hindi), and `English`.
- **Topics, Bookmarks & Reading History:** Browse by category, save fatawa, and export bookmarks as text or JSON.
- **Light / Sepia / Dark Themes & Urdu Fonts:** White (light) theme by default, with Nastaliq, simple, and Naskh/Arabic font options plus adjustable reader font size.
- **Auto-Hiding Navigation & Fullscreen Mode:** Top bar and mobile bottom navigation glide away while scrolling down and return when scrolling up; one-tap fullscreen toggle in the header and settings.
- **Direct Source Links & Metadata:** Displays category tags, Fatwa numbers, dates, and source links where available.

## Usage

Because the app fetches `darulifta_deoband_qa.json` via XHR, serve the directory over HTTP (do not open directly as `file://`):

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/` in your browser.


---

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
