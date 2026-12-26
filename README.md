# Darul Ifta Deoband — Offline Fatawa Search Engine

---

## 📦 Dataset files moved to a GitHub Release (December 2026)

The account's **Git LFS storage quota (10 GB) was exhausted**, so the large
data files that were tracked via Git LFS have been **moved out of the
repository** to the **[data-v1 release](https://github.com/yasinULLAH/Maktabatullah-0Deoband/releases/tag/data-v1)** — release assets are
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

## 🤲 Dua for Acceptance | دعائے قبولیت

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbana taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**

**Urdu:** اے اللہ! ہماری اس محنت اور خدمت کو ہم سے قبول فرما، بے شک تو خوب سننے والا اور خوب جاننے والا ہے۔ یا اللہ! اس پروجیکٹ کو ہمارے لیے ذخیرۂ آخرت بنا اور ہماری اس کاوش کو قبولِ عام و تام سے نواز۔ آمین ثم آمین یا رب العالمین۔

**Dua:** *Allāhumma taqabbal minnā hādhihi al-khidmah, wa-j'alhā dhukhran lanā wa 'ilman nāfi'an wa ṣadaqatan jāriyatan, bi-qabūlin 'āmm tāmm, innaka anta as-Samī'u al-'Alīm. Āmīn.*

> *"Our Lord, accept this from us. Indeed, You are the Hearing, the Knowing."* — **Surah Al-Baqarah 2:127**
