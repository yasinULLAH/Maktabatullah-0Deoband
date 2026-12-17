import argparse
import glob
import json
import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
RELEASE_URL = "https://github.com/yasinULLAH/Islamic-Fatwa-QA-Corpus/releases/download/data-latest/darulifta_deoband_qa.jsonl"
JSONL_PATH = os.path.join(ROOT, "darulifta_deoband_qa.jsonl")
JSON_PATH = os.path.join(ROOT, "darulifta_deoband_qa.json")
DATA_DIR = os.path.join(ROOT, "data")
MANIFEST_PATH = os.path.join(DATA_DIR, "manifest.json")
CHUNK_SIZE = 15000


def atomic_write_text(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def download_release_jsonl(dest_path):
    req = urllib.request.Request(RELEASE_URL, headers={"User-Agent": "Maktabatullah-0Deoband-Updater"})
    tmp = dest_path + ".tmp"
    with urllib.request.urlopen(req, timeout=120) as resp, open(tmp, "wb") as out_f:
        while True:
            chunk = resp.read(1024 * 1024)
            if not chunk:
                break
            out_f.write(chunk)
        out_f.flush()
        os.fsync(out_f.fileno())
    os.replace(tmp, dest_path)


def format_slug(slug):
    if not slug:
        return ""
    return " ".join(w.capitalize() for w in str(slug).split("-") if w)


def compact_record(rec):
    if not isinstance(rec, dict) or rec.get("duplicate_of"):
        return None
    q = re.sub(r"<!--[\s\S]*?-->", "", str(rec.get("question") or "")).strip()
    if not q and rec.get("title"):
        q = re.sub(r"<!--[\s\S]*?-->", "", str(rec.get("title") or "")).strip()
    a = re.sub(r"<!--[\s\S]*?-->", "", str(rec.get("answer") or "")).strip()
    if not q and not a:
        return None
    lang = str(rec.get("language") or "").lower()
    out = {
        "q": q,
        "a": a,
        "d": "ltr" if (lang.startswith("en") or lang.startswith("hi")) else "rtl",
    }
    if rec.get("fatwa_no"):
        out["f"] = str(rec["fatwa_no"]).strip()
    cat = str(rec.get("category") or "").strip()
    if not cat and rec.get("category_slug"):
        cat = format_slug(rec["category_slug"])
    if not cat and isinstance(rec.get("categories"), list) and rec["categories"]:
        cat = str(rec["categories"][-1] or "").strip()
    if cat:
        out["c"] = cat
    if rec.get("date"):
        out["dt"] = str(rec["date"]).strip()
    url = str(rec.get("url") or "").strip()
    if url.startswith(("http://", "https://")):
        out["u"] = url
    return out


def load_records():
    records = []
    if os.path.exists(JSONL_PATH):
        with open(JSONL_PATH, "r", encoding="utf-8") as handle:
            for line in handle:
                s = line.strip()
                if not s:
                    continue
                item = compact_record(json.loads(s))
                if item:
                    records.append(item)
        return records
    if os.path.exists(JSON_PATH):
        with open(JSON_PATH, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
        if isinstance(raw, dict):
            raw = raw.get("records") or raw.get("data") or raw.get("items") or []
        for rec in raw:
            item = compact_record(rec)
            if item:
                records.append(item)
    return records


def build_chunks(records, version="6"):
    os.makedirs(DATA_DIR, exist_ok=True)
    for old_chunk in glob.glob(os.path.join(DATA_DIR, "fatawa_*.json")):
        os.remove(old_chunk)
    chunks = []
    total_bytes = 0
    for idx in range(0, len(records), CHUNK_SIZE):
        part_num = (idx // CHUNK_SIZE) + 1
        part = records[idx : idx + CHUNK_SIZE]
        rel_url = f"data/fatawa_{part_num}.json"
        out_path = os.path.join(ROOT, rel_url)
        payload = json.dumps(part, ensure_ascii=False, separators=(",", ":"))
        atomic_write_text(out_path, payload)
        size = os.path.getsize(out_path)
        total_bytes += size
        chunks.append({"url": rel_url, "count": len(part), "bytes": size})
    manifest = {
        "version": version,
        "count": len(records),
        "totalBytes": total_bytes,
        "chunks": chunks,
    }
    atomic_write_text(MANIFEST_PATH, json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    return manifest


def main():
    parser = argparse.ArgumentParser(description="Build 0Deoband chunks from release or local files.")
    parser.add_argument("--download", action="store_true", help="Download latest darulifta_deoband_qa.jsonl from GitHub release first")
    parser.add_argument("--version", default="6")
    args = parser.parse_args()

    if args.download:
        print(f"Downloading {RELEASE_URL}...")
        download_release_jsonl(JSONL_PATH)

    records = load_records()
    manifest = build_chunks(records, version=args.version)
    print(f"Built {len(manifest['chunks'])} chunks | {manifest['count']:,} records | {manifest['totalBytes'] / (1024*1024):.2f} MB")


if __name__ == "__main__":
    main()
