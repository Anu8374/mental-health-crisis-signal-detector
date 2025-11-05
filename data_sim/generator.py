import json, random, time, hashlib, uuid
from datetime import datetime, timezone
from pathlib import Path

PLATFORMS = ["twitter", "reddit", "youtube", "news"]
GEO = ["US-CA", "US-NY", "US-TX", "US-MI", None]

DATA_OUT = Path(__file__).resolve().parent.parent / "raw.posts.jsonl"
random.seed(42)

def sha(text: str) -> str:
    import hashlib
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]

SEED = {
    "neutral": ["going to class.", "had breakfast.", "watching a movie.", "working on homework."],
    "help": ["i need help.", "talk to someone.", "therapist.", "reach out."],
    "risk_strong": ["end my life", "kill myself", "can't go on", "goodbye everyone", "no one will miss me"],
    "urgency": ["now", "tonight", "right now", "immediately"],
    "negation": ["not suicidal", "feeling better now", "got help"]
}

def make_text(bucket):
    if bucket == "neutral":
        return random.choice(SEED["neutral"])
    if bucket == "help":
        return f"I {random.choice(SEED['help'])}"
    if bucket == "risk":
        return f"I feel like I might {random.choice(SEED['risk_strong'])} {random.choice(SEED['urgency'])}."
    return f"I'm {random.choice(SEED['negation'])}."

def make_post():
    bucket = random.choices(["neutral","help","risk","negated"], weights=[0.70,0.10,0.15,0.05])[0]
    text = make_text(bucket)
    ts = datetime.now(timezone.utc).isoformat()
    post_id = str(uuid.uuid4())
    return {
        "post_id": post_id,
        "post_id_hash": sha(post_id),
        "platform": random.choice(PLATFORMS),
        "timestamp_utc": ts,
        "lang": "en",
        "text": text,
        "geo_coarse": random.choice(GEO),
        "hash_user": sha(str(random.randint(1, 1000000))),
    }

def main(n=200):
    DATA_OUT.unlink(missing_ok=True)
    with open(DATA_OUT, "a", encoding="utf-8") as f:
        for i in range(n):
            f.write(json.dumps(make_post(), ensure_ascii=False) + "\n")
            if i % 25 == 0:
                print(f"wrote {i+1} posts… -> {DATA_OUT.name}")
            time.sleep(0.01)
    print(f"done. total records: {n}. file: {DATA_OUT}")

if __name__ == "__main__":
    main()
