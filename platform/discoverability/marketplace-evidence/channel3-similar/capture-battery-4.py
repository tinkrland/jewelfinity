#!/usr/bin/env python3
"""channel3 battery 4 (run c3sim4-2026-10-25): tarot-deep.

new question (owner 2026-10-25: "continue that w a new question"):
does third-party product similarity recover the astro-tarot
correspondences, or is the measured sign elevation a witchy-shop
cross-listing artifact? battery 4 doubles the per-card sign
statistics: seed products 15-30 for each of the 21 tarot cards
(seeds 0-14 are battery 3's), /v1/similar limit 30 each. ~315 calls.
resumable as before; raw files are the record.
"""
import json, time, os, hashlib, pathlib, urllib.request, urllib.error

RUN = "c3sim4-2026-10-25"
BASE = pathlib.Path(__file__).resolve().parent
ROOT = BASE.parents[3]
VOCABS = ROOT / "offerings" / "styles"
KEY = os.environ["TRYCHANNEL3_API_KEY"]
SIMILAR_URL = "https://api.trychannel3.com/v1/similar"
IDIR = BASE / "raw4" / "similar"
SDIR3 = BASE / "raw3" / "search"
IDIR3 = BASE / "raw3" / "similar"
MANIFEST = BASE / "capture-manifest-4.jsonl"

def post(url, body, retries=2):
    data = json.dumps(body).encode()
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, headers={
            "x-api-key": KEY, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < retries:
                time.sleep(5); continue
            return e.code, e.read()
        except Exception:
            if attempt < retries: time.sleep(2); continue
            raise
    raise RuntimeError("unreachable")

def mlog(kind, rec):
    with open(MANIFEST, "a") as f:
        f.write(json.dumps({"run": RUN, "kind": kind, **rec}) + "\n")

done = 0
for sf in sorted(SDIR3.glob("tarot_*.json")):
    term = sf.stem
    prods = json.loads(sf.read_text()).get("products", [])
    p2 = SDIR3 / f"{term}-p2.json"
    if p2.exists():
        prods = prods + json.loads(p2.read_text()).get("products", [])
    seen_ids = set()
    for f3 in IDIR3.glob(f"{term}-*-*.json"):
        seen_ids.add(f3.name[:-5].rsplit("-", 2)[2])
    pool = [p for p in prods if p["id"] not in seen_ids][:15]
    for i, p in enumerate(pool):
        ifn = IDIR / f"{term}-{i}-{p['id']}.json"
        if ifn.exists(): continue
        status, raw = post(SIMILAR_URL, {"product_id": p["id"], "limit": 30})
        ifn.write_bytes(raw)
        mlog("similar", {"term": term, "product_id": p["id"],
             "seed_title": p.get("title", "")[:100],
             "seed_validation": "query_only", "status": status,
             "sha256": hashlib.sha256(raw).hexdigest()})
        time.sleep(0.2)
        done += 1
        if status != 200: print(f"similar {term} {p['id']}: HTTP {status}", flush=True)
mlog("done", {"finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
print(f"battery 4 done: {done} similar calls", flush=True)
