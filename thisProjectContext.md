# thisProjectContext.md — Full Project Context (Maktabatullah-0Deoband)

> Purpose: hand this file + the project folder to an AI (Gemini) so it fully understands the app before making changes.
> Generated from direct inspection of the repository at `C:\phpserver\www\0Deoband` (git remote: `https://github.com/yasinULLAH/Maktabatullah-0Deoband.git`).

---

## 1. Project Summary

**Name:** Darul Ifta Deoband — Offline Fatawa Search Engine (a.k.a. *Maktabatullah 0Deoband*, "Maktabatullah — مکتبۃ اللہ").
**Owner/author:** Yasin Ullah (GitHub: `yasinULLAH`).
**Live site:** https://yasinullah.github.io/Maktabatullah-0Deoband/ (GitHub Pages, static hosting).

An **offline-first, client-side-only PWA** to search ~**66,069 unique** (70,282 raw; 4,213 duplicates dropped) Urdu / English / Hindi fatawa (Q&A) from **Darul Uloom Deoband — Darul Ifta** (Deobandi / Hanafi). There is **no backend, no SQL/MySQL database, no PHP, no build step**. The "database" is a set of static JSON chunks fetched once and cached in the browser's IndexedDB (via `localforage`). The entire UI + logic lives in one file: `index.html`.

There is also a **legacy Windows desktop tool** (`maktab.py` → `gmaktab.exe`, Tkinter) which is the ancestor of the web app: a regex grep over local `.AM`/`.html`/`.txt` files that emits an HTML results page.

UI language: **Urdu (RTL)** by default; fatawa content is Urdu (RTL), English/Hindi (LTR). Per-record `dir` is respected.

Tech stack: vanilla JS (ES5 style, `var`, `function`), jQuery 3 (`jquery.min.js`), `localforage.js`, CSS inside `index.html`, Service Worker, Web App Manifest. Python 3 only for the data-prep script and the desktop tool.

> User rules for this repo (from the owner): **never add code comments**; never run automated browser tests; MySQL (if ever needed) is in PATH with `root/root`.

---

## 2. Directory / File Map

| Path | Size | Role |
|---|---|---|
| `index.html` | ~160 KB, 3182 lines | **The whole app**: HTML + CSS (lines ~34–478) + JS (~840–3182). |
| `sw.js` | 3 KB | Service worker, cache `deoband-shell-v3`. |
| `manifest.webmanifest` | 1 KB | PWA manifest (standalone, rtl, lang ur, theme `#0b57d0`, bg `#ffffff`). |
| `fatawa.js` | 11 KB, 276 lines | Urdu **synonym expansion** `synonoms()` (called with global `inp`). |
| `eng_ur_db.js` | 46 B | Placeholder only (`// English/Urdu offline database placeholder.`). Loaded by index.html and cached by SW. |
| `jquery.min.js` | 87 KB | jQuery (AJAX + DOM). |
| `localforage.js` | 30 KB | IndexedDB wrapper. |
| `icon.png`, `icons/icon-192.png`, `icons/icon-512.png`, `icons/icon-maskable-512.png` | | PWA icons. |
| `update_from_release.py` | 5 KB | **Data pipeline**: raw JSONL → compact chunks + manifest. |
| `data/fatawa_1..5.json` | 27.4 / 23.8 / 19.0 / 27.1 / 11.3 MB | **Production dataset** (compact records, 15,000 per chunk, last has 6,069). |
| `data/manifest.json` | 553 B | Chunk list: `{version:"6", count:66069, totalBytes:108492151, chunks:[{url,count,bytes}...]}`. |
| `darulifta_deoband_qa.jsonl` | 149 MB | Raw full corpus (70,282 records, one JSON per line). Git LFS. |
| `darulifta_deoband_qa.json` | 149 MB | Same corpus as JSON array. Git LFS. |
| `deoband_qa.json` | 64 MB | Older/alternate corpus (Urdu records, e.g. ids `ur-1`, same raw schema). Git LFS. |
| `ur/deobandUrduAll.AM` (+ `.bak`) | 41 MB (72 MB bak) | Legacy Urdu corpus for desktop tool. Format below. Git LFS. |
| `eng/0deobandEngAll.html` (+ `.bak`) | 7.6 MB (8.1 MB bak) | Legacy English corpus for desktop tool. Git LFS. |
| `maktab.py` | 5 KB | Tkinter desktop regex searcher (legacy). |
| `maktab.spec` | | PyInstaller spec (name `maktab`, windowed, `pathex` `D:\soft\MaktabaJibreel\0Deoband`). |
| `gmaktab.exe`, `dist/gmaktab.exe` | 8.5 MB | Built desktop executable. Git LFS. |
| `build/maktab/*` | | PyInstaller build artefacts (ignored by git). |
| `__pycache__/` | | ignored. |
| `style.css` | 213 B | Used only by the desktop tool's generated result page (`p` bg `#a0f6a0`, `span` block `#edf6ea`, font *jameel noori nastaleeq*). The web app does **not** use it. |
| `pdfLoc.txt` | 3 B | Desktop tool: remembered PDF folder path. |
| `تلاش شدہ.htm` / `تلاش_شدہ.htm` | 102 KB | Desktop tool's last generated search-result HTML (output artefact). |
| `whatsapp.txt` | 2 KB | Bilingual WhatsApp promo/share text for the live site. |
| `README.md` | 4 KB | Public docs. |
| `.gitattributes` | | LFS rules for `*.exe`, `*.AM`, `deoband_qa.json`, `eng/0deobandEngAll.html`, `darulifta_deoband_qa.json(l)`. |
| `.gitignore` | | `__pycache__/ build/ dist/ *.bak *.pyc` |
| `.freebuff/project-id` | | Tooling metadata, irrelevant. |

Notes: large LFS files are **not** servable by GitHub Pages — that is why `data/*.json` chunks (plain non-LFS) exist. The code detects LFS pointer text (`isLfsPointer`) and falls back to chunks.

---

## 3. Data / "Database" Layer

### 3.1 Raw corpus schema (`darulifta_deoband_qa.jsonl`, `.json`, `deoband_qa.json`)
One JSON object per record:
```json
{
  "id": "197181", "fatwa_no": "10219/1849/D=12/1446", "key": "en/197181",
  "url": "https://darulifta-deoband.com/home/en/islamic-beliefs/197181",
  "institution": "Darul Uloom Deoband — Darul Ifta", "sect": "Deobandi", "fiqh": "Hanafi",
  "language": "en", "category": "Islamic Beliefs",
  "categories": ["Faiths & Beliefs", "Islamic Beliefs"],
  "date": "Jun 2, 2025", "question_id": "197181", "answer_id": "197181",
  "title": "...", "question": "...", "answer": "Bismillah ...\n(Fatwa: ...)...",
  "scraped_at": "2026-12-13T11:15:...",
  "duplicate_of": "<id, optional; marks duplicates>"
}
```
Languages: `ur`, `en`, `hi`. Old Urdu records (e.g. `ur-1`) have empty `url`, `category`, `date`; `fatwa_no` may be empty.
Upstream source repo/release: `yasinULLAH/Islamic-Fatwa-QA-Corpus`, tag `data-latest`, asset `darulifta_deoband_qa.jsonl`.

### 3.2 Compact record schema (what the app really uses; `data/fatawa_N.json` = JSON array of these)
| Key | Meaning |
|---|---|
| `q` | Question text (HTML comments stripped; falls back to `title` if question empty) |
| `a` | Answer text |
| `d` | Direction: `"ltr"` for en/hi, else `"rtl"` |
| `f` | Fatwa number (optional) |
| `c` | Category (from `category`, else formatted `category_slug`, else last of `categories`) |
| `dt` | Date string (optional) |
| `u` | Source URL on darulifta-deoband.com (only if http/https; optional) |
| `l` | Language code `ur/en/hi` — added in-browser by `buildCompactRecords` for raw records; **not** written by the Python script (language is then inferred via `getRecordLang`, using `d`/Devanagari regex/sample text). |
In memory, `parseDataset` normalizes each to `{q,a,d,f,c,dt,u[,l]}` and later lazily adds `_s` (cached stripped, lowercased-searchable text of `q+a+f+c`).

`data/manifest.json`: `version` ("6"), `count`, `totalBytes`, `chunks[] {url,count,bytes}`.

### 3.3 Legacy formats (desktop tool only)
- `ur/deobandUrduAll.AM`: UTF-8 text; one fatwa per line as HTML: `<p>QUESTION<span>(فتوی: NO) ANSWER</span></p>`.
- `eng/0deobandEngAll.html`: same style: `<p>Q<span>A...</span></p>` per line.
- Legacy parser in `index.html` still supports old formats: split on `--1--` or `\n`, markers `&des`, `--2--`, `ترجمہ:` (see `formatResult` legacy branch ~line 2531) — kept for backward compatibility.

### 3.4 Browser storage
| Store | Key | Content |
|---|---|---|
| IndexedDB via localforage | `Data` | Full array of parsed compact records (offline DB). Other keys named by `data-load` attribute for optional collections (`dataC`). |
| localStorage | `db` | Cache version marker; must equal `DB_CACHE_VERSION` (`"6"`) or data is re-downloaded. **Bump `DB_CACHE_VERSION` (and `--version` in `update_from_release.py`/manifest) whenever dataset changes.** |
| localStorage | `did_prefs` | JSON: `theme` (light/sepia/dark), `fontSize` (14–26, default 18), `font` (`nastaleeq`/`clean`/`traditional`), etc. |
| localStorage | `did_bookmarks` | Array of bookmark snapshots (via `makeSnapshot`). |
| localStorage | `did_history` | Reading history list. |
| localStorage | `searchT` | Recent searches joined by `\|`. |
| localStorage | `loada` (property) | `\|`-delimited list of cached optional collections. |
| Cache Storage | `deoband-shell-v3` | App shell (see §6). |

---

## 4. Data Pipeline (`update_from_release.py`)

CLI: `py -3 update_from_release.py [--download] [--version 6]`
1. `--download`: fetch `RELEASE_URL` (`.../Islamic-Fatwa-QA-Corpus/releases/download/data-latest/darulifta_deoband_qa.jsonl`) to `darulifta_deoband_qa.jsonl` (atomic temp+replace, 1 MB streaming).
2. `load_records()`: reads JSONL (preferred) else `darulifta_deoband_qa.json` (accepts list or dict with `records|data|items`); each passed through `compact_record()` which drops `duplicate_of` records and records with neither q nor a; strips `<!-- -->` comments; maps fields per §3.2.
3. `build_chunks()`: deletes old `data/fatawa_*.json`, writes chunks of `CHUNK_SIZE = 15000` as minified UTF-8 JSON (`ensure_ascii=False`), writes `data/manifest.json`.
4. After running: bump `DB_CACHE_VERSION` in `index.html` if users must re-download; consider bumping SW `CACHE_NAME`.

---

## 5. Frontend Architecture (`index.html`)

### 5.1 Script load order
`jquery.min.js` → `localforage.js` → `eng_ur_db.js` → `fatawa.js` → inline `<style id="mainThemeStyle">` → body → one big inline `<script>`.

### 5.2 Views (single-page; `switchTab(name)`)
- `#view-search` — search box `#txt`, in-results filter `#txtR`, recent-search chips `#searchT`, language buttons (`.lang-btn`: all/ur/en/hi; Hindi hidden if none), `#scopeSelect` (all/q/a/f), `#sortSelect` (relevance, default, date_desc, date_asc, fatwa_desc), option chips (`#dpsrch`, `#engsrch`, `#ch` ignore-diacritics, `#od`), collections panel, results `#div`, counters `#cnt`, `#searchSpeed`.
- `#view-topics` — category index (`categoryIndex` built by `buildCategoryIndex`), click → `browseCategoryFatawa`.
- `#view-saved` — bookmarks / history sub-tabs (`currentSavedSubTab`), export text/JSON.
- `#view-settings` — theme, font, font size, fullscreen, dataset stats, forced DB reload.
- Reader modal (`openReaderWithList`, next/prev, copy/share/print/bookmark), syntax-help modal (`openSyntaxModal`, `trySyntaxExample`), toast (`showToast`), loading overlay (`renderLoadingPanel`, `updateLoadingProgress`), install button (`beforeinstallprompt`), online/offline dot (`updateOnlineStatus`), voice search (`webkitSpeechRecognition`, `startVoiceSearch`), top/bottom bars that auto-hide on scroll (`handleScrollFrame`, `setBarsTucked`), infinite scroll + "more" button (`PAGE_BATCH_SIZE = 100`, `renderNextBatch`).

### 5.3 Key global state
`Words` (all records), `currentMatches` (`[{item, regs, score}]`), `filteredMatches` (secondary filter result or `null`), `renderedCount`, `currentLang`, `currentScope`, `currentSort`, `currentCategory`, `currentTab`, `categoryIndex`, `cardRegistry` (Map rid → record), `readerList/readerIndex`, `searchSeq` (cancels stale searches), `datasetStats`, `inp` (the processed query string; **shared global with `fatawa.js`**).

### 5.4 Function index (name:line) — for navigation
Utils: `escapeHtml` 917, `formatSlug` 921, `fastHash` 926 (FNV-1a), `getRecordId` 940, `getRecordLang` 950, `matchesLangFilter` 964, `matchesCategoryFilter` 969, `toAsciiDigits` 975 (Arabic-Indic/Urdu digits → ASCII), `fatwaNoDir` 983, `stripForSearch` 986, `getSearchText` 990, `makeRegex` 1003 (falls back to escaped literal on invalid regex), `splitTopLevel` 1012.
Prefs/UI: `getSavedPrefs`/`savePrefs` 1035/1042, `setTheme` 1049, `cycleTheme` 1077, fullscreen 1083–1130, `setFontSize` 1131, `setUrduFont` 1144, `showToast` 1165.
Bookmarks/history: 1180–1270; `formatFatwaPlainText` 1272, `copyTextToClipboard` 1285, `shareFatwaItem` 1304, `exportBookmarks` 1315.
Navigation: `switchTab` 1356, `buildCategoryIndex` 1380, `renderTopicsView` 1436, `selectCategory` 1460, `browseCategoryFatawa` 1487, `renderSavedView` 1512, reader 1536–1620.
Data loading: `buildCompactRecords` 1750, `isLfsPointer` 1810, `parseDataset` 1814, `theRand` 1861 (random sample shown on empty query), `forceReloadDatabase` 1901, `dataC` 1910, `loadChunksFromManifest` 2143, `fetchOneChunk` 2158 (1 retry after 800 ms), `loadSingleDataUrl` 2204, `loadDatabaseFromNetwork` 2220, `finalizePayload` 2234, `markDatabaseReady` 2114, `applyUrlDeepLink` 2063, `syncUrlQuery` 2103.
Search: `searchTT`/`excs`/recent list 2342–2395, `highlightHtmlChunk` 2400, `formatResult` 2480, `renderNextBatch` 2564, `computeRelevanceScore` 2600, `sortEntries` 2620, `filterItems` 2639, **`clmm` 2647 (core engine)**, `rns3` 2806 (secondary filter), `rns2` 2903 / `rns` 2958 (search entry points), `datam` 2919, `onToggleOption` 2879, `handleCardContainerClick` 3032.
`String.prototype.rp` (~line 889) is the synonym-regex helper used by `fatawa.js`.

### 5.5 Boot / data load flow
1. If `localStorage.db !== DB_CACHE_VERSION` → `loadDatabaseFromNetwork()`:
   try `RELEASE_DATA_URL` (GitHub release JSONL) → else `data/manifest.json` chunks → else `darulifta_deoband_qa.jsonl` → else `darulifta_deoband_qa.json` → else `handleFail`.
   Then `parseDataset` → `localforage.setItem("Data", items)` → `localStorage.db = version` → `markDatabaseReady()`.
2. Else → `localforage.getItem("Data")`; if missing/invalid → network path.
3. `markDatabaseReady` → builds category index, applies URL deep-link, enables search input, shows random sample via `theRand()` when no query.
4. Full-screen loader shows progress (bytes/percent) on first load only.

### 5.6 Deep links (URL params)
`?q=<query>`, `?lang=ur|en|hi|all`, `?cat=<category>`, `?fatwa=<number substring>` (opens reader). `syncUrlQuery` updates the URL.

---

## 6. PWA / Service Worker

- `sw.js`: `CACHE_NAME = "deoband-shell-v3"`; precaches `./`, `index.html`, `jquery.min.js`, `localforage.js`, `eng_ur_db.js`, `fatawa.js`, `icon.png`, 3 icons, `manifest.webmanifest` (each fetched with `cache:"reload"`, individual failures tolerated); `skipWaiting` + `clients.claim`; old caches deleted on activate; `SKIP_WAITING` message supported.
- Fetch strategy: ignores non-GET, cross-origin, and **never intercepts** `/data/*.json`, `*_qa.json(l)`, `*.AM` (data lives in IndexedDB instead). Navigations = network-first with fallback to cached `index.html`, then an Urdu offline page. Other same-origin assets = cache-first with runtime caching.
- **When you change shell files, bump `CACHE_NAME`** (and add new shell files to `SHELL_URLS`).
- Manifest: `id ./`, `start_url ./`, `display standalone`, `dir rtl`, `lang ur`, categories books/education/reference/lifestyle.

---

## 7. Search Engine Logic (most important)

Pipeline when the user searches (`rns2` → builds `inp` → `synonoms()` → `clmm`):
1. Raw query normalized (Urdu punctuation shortcuts converted to regex; digits → ASCII).
2. `fatawa.js: synonoms()` rewrites `inp` using `inp = inp.rp("a-b-c")`: for each group, any occurrence of a member in the query is replaced with `(a|b|c)`; spaces inside members become `.{0,}`. Trailing `٪` in a member removes strict boundaries (see below). The original query is appended: `inp = inp + "&" + inps` (OR branch with the unexpanded query). Entries are Urdu fiqh synonym groups (e.g. `حیض-ماہ واری-ناپاکی`, `ربوا-ربا%-سود-الربا`, `قرض-ادھار-دين`); stems intentionally truncated (e.g. `دوسر`, `حاملہ`) to match inflections.
3. In `clmm` (if "ignore diacritics" `#ch` is on): character-variant classes — `و/ؤ`, `ك/ک`, `آ/ا/أ/إ`, `ى/ی/ي`, `ہ/ھ/ة/ۃ/ه`, `م/مٰ`; harakat removed.
4. `word٪` → whole-word match using boundary class `[\s،۔؟!():؛\-]`. `@`→`[`, `#`→`]`, `!`→`,` (so users can type char classes/quantifiers without conflicts).
5. Split top-level on `&` → **OR branches**; each branch split on `.*` (via `splitTopLevel`, paren/escape-aware) → **AND terms** (all must match in the same record). Each term → `RegExp(..., "i")` through `makeRegex`.
6. Loop all `Words`; skip those failing `matchesLangFilter` / `matchesCategoryFilter`; test against `getSearchText(item, currentScope)` (scope `all` = cached `_s` of `q+a+f+c`; `q`, `a`, `f` scopes available). De-duplicate via `Set`.
7. Score (`computeRelevanceScore`, only if sort=relevance): +80 if fatwa number contains raw query, +45 if question contains raw query, +22 per regex matching the question, +25 if all match. Other sorts: `date_desc/asc` (`parseDateVal`), `fatwa_desc` (`parseFatwaNum`), `default` (dataset order).
8. Render first 100 (`renderNextBatch`), highlight matches (`highlightHtmlChunk` — HTML/entity-safe), show result count + ms. `searchSeq` guards against out-of-order async runs.
9. Secondary filter box `#txtR` → `rns3`: same operator vocabulary (e.g. `۔`→`.{0,}`, `،`→`.+`, `(\d)۔(\d*)`→`.{n,m}`), applied over `currentMatches` → `filteredMatches`.

Operator cheat-sheet (also in the app's syntax modal and mirrored in `maktab.py`): `&` OR; `/` alternatives within a group; `.*` AND-separator between terms; `٪` suffix = exact word; `۔` any chars; `،` `.+`; `؟` short wildcard; `'` optional char; `؛` optional word; `"` up to ~4 chars; `a:b` char class; `ء` ignored.

---

## 8. Result card & reader

`formatResult(item, regs, list, idx)` builds `<p class="result-card" dir="rtl|ltr" data-rid="...">` with `.theQ` (question, clickable → reader), `.theA`-style answer block, meta (category, fatwa no. with BiDi fix `fatwaNoDir`, date), source link ("دارالافتاء ↗" / "Darul Ifta ↗") and action buttons (`data-action` = read / bookmark / copy / share) handled by delegated `handleCardContainerClick`. Record id (`getRecordId`) = `u_<hash(url)>` if URL, else `f_<hash(fatwa+q prefix)>`, else hash of text sample; cached in `cardRegistry`.
Text is HTML-escaped; newlines → `<br>` (3+ collapsed to 2).

---

## 9. Desktop Legacy Tool (`maktab.py`)

Tkinter GUI (`Maktabatullah مکتبۃ اللہ`). Checkboxes for corpus folders `ur` (default checked) and `eng`; optional custom folder; asks once for the PDF folder (saved to `pdfLoc.txt`). On search: converts the Urdu-operator query to regex (same operator family as the web app), walks selected folder(s) for `.AM`, `.html`, `.txt`, tests each line (all space-separated terms must match; `&` = OR), appends hits to `تلاش شدہ.htm` (with `style.css`), rewrites `file://D:/soft/MaktabaJibreel/PDF` links to the chosen PDF location, opens the result in the browser, shows count. Build: `pyinstaller maktab.spec` (Python 3.7 era `.pyc`). Not part of the web deployment.

---

## 10. Run, Build, Deploy

- **Run locally** (must be HTTP, not `file://`): `python -m http.server 8000` in the project root → http://localhost:8000/ (or serve via the existing `C:\phpserver\www` web server).
- **Refresh data:** `py -3 update_from_release.py --download` → commit `data/*.json`; bump `DB_CACHE_VERSION` (+ SW cache if shell changed).
- **Deploy:** push to `main`; GitHub Pages serves static files. LFS files are not served — keep the app reading only `data/` chunks (or the release URL).
- Recent git history: PWA/offline hardening → chunked non-LFS data → dataset update to 70,282 → UI redesign (white default theme, auto-hide nav, fullscreen) → RTL fatwa-number bidi fix → README du'a.

---

## 11. Conventions & Gotchas for Future Development

1. **No comments in code** (owner's rule). Keep ES5 `var`/`function` style, tabs for indentation, to match the file.
2. All logic is in one inline script; there are no modules, bundler, or tests. Globals are shared (`inp`, `Words`) — `fatawa.js` mutates global `inp`.
3. Any change to data format ⇒ update **both** `compact_record` (Python) and `buildCompactRecords`/`parseDataset` (JS), then bump `DB_CACHE_VERSION`.
4. Any change to shell assets ⇒ bump `CACHE_NAME` in `sw.js` and update `SHELL_URLS`.
5. Don't route `data/*.json` through the SW (deliberately excluded; ~108 MB).
6. Search is O(N) regex over ~66k records in the main thread; heavy regexes can freeze UI; `searchSeq` and `makeRegex` fallbacks exist. A Web Worker would be a natural improvement.
7. Urdu text subtleties: many char variants (Arabic vs Urdu ya/kaf/heh), harakat, Urdu/Arabic-Indic digits (always `toAsciiDigits` before comparing), RTL/LTR mixing in fatwa numbers (`fatwaNoDir`).
8. `getRecordLang` infers language when `l` is missing — don't assume `l` is present on chunk data.
9. Hindi filter button appears only if Hindi records exist in the loaded data.
10. Stats claimed in README/manifest: 66,069 unique; keep those in sync (`manifest.webmanifest` description, `README.md`, `whatsapp.txt` which still says 46,797 — outdated).
11. Source attribution/ethics: content belongs to Darul Ifta Deoband; links back to the original site must be preserved; project is shared as *Sadaqah Jariyah*.
12. The `.bak`, `build/`, `dist/`, `gmaktab.exe`, `__pycache__` items are artefacts — don't edit.

---

## 12. Quick Prompt for Gemini

> You are working on a static, offline-first, Urdu-RTL PWA (`index.html` single file) that searches 66k Darul Ifta Deoband fatawa stored in IndexedDB (localforage), loaded from `data/fatawa_*.json` chunks via `data/manifest.json`. Read `thisProjectContext.md` first. Rules: no code comments; no browser automation tests; keep vanilla ES5 + jQuery style; bump `DB_CACHE_VERSION` / `CACHE_NAME` when data/shell change; never serve large data through the service worker.
