# Darul Ifta Deoband — Offline Fatawa Search Engine

An offline-first browser search engine for **46,797** Urdu and English Fatawa (Q&A) from **Darul Uloom Deoband (Darul Ifta)**, powered by client-side IndexedDB caching (`localforage`), Urdu synonym expansion, diacritic-insensitive matching, and regular expression (Regex) search.

**Live Site:** https://yasinullah.github.io/Maktabatullah-0Deoband/

## Purpose

Designed for researchers, students, and everyday readers who want fast, offline, bilingual access to Darul Ifta Deoband rulings without relying on slow online round-trips for every query. Once loaded on the first visit, the compacted Q&A index is cached locally in the browser's IndexedDB so subsequent visits and searches run instantaneously.

## Dataset (`darulifta_deoband_qa.json`)

- **46,797** unique Fatawa (`51,010` raw records with `4,213` marked duplicates automatically excluded)
  - **38,022** Urdu Q&As
  - **8,775** English Q&As
- Includes Fatwa numbers (`23,931`), categories/topics (`25,756`), dates (`15,444`), and direct links to the original rulings on `darulifta-deoband.com` (`25,756`).

## Features

- **Full-Screen First-Time Loader:** Progress bar with downloaded size / percentage and clear Urdu status messages on initial cache setup.
- **Diacritic-Insensitive Search:** Ignores Arabic/Urdu tashkeel and normalizes character variants (`ا/آ/أ/إ`, `ک/ك`, `ی/ي/ى`, `ہ/ھ/ة/ۃ`, `و/ؤ`).
- **Urdu Synonym Expansion:** Expands common fiqhi/Urdu synonyms automatically via `fatawa.js`.
- **Regex & Multi-Term Filtering:** Supports Urdu punctuation shortcuts, OR (`&`) / word-group (`/`) queries, and secondary instant filtering within results.
- **Language Filter:** Switch anytime between `تمام` (All), `اردو` (Urdu), and `English`.
- **Direct Source Links & Metadata:** Displays category tags, Fatwa numbers, dates, and source links where available.

## Usage

Because the app fetches `darulifta_deoband_qa.json` via XHR, serve the directory over HTTP (do not open directly as `file://`):

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/` in your browser.
