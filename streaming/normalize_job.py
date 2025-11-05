import json, re
from pathlib import Path

RAW = Path(__file__).resolve().parent.parent / "raw.posts.jsonl"
OUT = Path(__file__).resolve().parent.parent / "nlp.cleaned.jsonl"

URL_RE = re.compile(r"https?://\S+", re.IGNORECASE)
HANDLE_RE = re.compile(r"@[A-Za-z0-9_]+")
WS_RE = re.compile(r"\s+")

KEEP_FIELDS = ["post_id_hash", "platform", "timestamp_utc", "lang", "geo_coarse", "hash_user"]

def clean_text(t: str) -> str:
    """Basic text cleanup: lowercase, remove URLs, handles, and extra spaces"""
    t = t.lower()
    t = URL_RE.sub("", t)
    t = HANDLE_RE.sub("", t)
    t = WS_RE.sub(" ", t).strip()
    return t

def main():
    if not RAW.exists():
        raise SystemExit(f"Missing {RAW}. Run data_sim/generator.py first.")

    OUT.unlink(missing_ok=True)
    n_in = n_out = 0

    with open(RAW, "r", encoding="utf-8") as src, open(OUT, "a", encoding="utf-8") as dst:
        for line in src:
            n_in += 1
            try:
                rec = json.loads(line)
            except Exception:
                continue

            text = rec.get("text", "")
            rec_clean = {k: rec.get(k) for k in KEEP_FIELDS}
            rec_clean["text_clean"] = clean_text(text)
            dst.write(json.dumps(rec_clean, ensure_ascii=False) + "\n")
            n_out += 1

    print(f"normalized {n_out}/{n_in} records -> {OUT}")

if __name__ == "__main__":
    main()
