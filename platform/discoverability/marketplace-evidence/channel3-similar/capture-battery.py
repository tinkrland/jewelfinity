#!/usr/bin/env python3
"""channel3 CO_SIMILAR_WITH capture battery, run c3sim-2026-10-25.

owner 2026-10-25: "fair, do it" - build the algorithmic-similarity
family from channel3's /v1/similar (third-party, cross-retailer,
endorsement-free, per the qloo lessons the fusion surfaces read).

battery: one /v1/search per seed term (13 style + 12 sign + 21 tarot;
metals/elements/wear-contexts are not seedable queries - they project
as neighbors), then /v1/similar on the top title-validated seed
products per term (query-only validation for phraseless tarot seeds,
recorded honestly in the manifest and the family output).

quota: default plan 10,000/day, 10/s; this battery is ~46 searches +
~90 similar calls, throttled, 429-aware (Retry-After: 5).
"""
import json, re, time, os, hashlib, pathlib, urllib.request

RUN = "c3sim-2026-10-25"
BASE = pathlib.Path(__file__).resolve().parent
ROOT = BASE.parents[3]
VOCABS = ROOT / "offerings" / "styles"
KEY = os.environ["TRYCHANNEL3_API_KEY"]
SEARCH_URL = "https://api.trychannel3.com/v1/search"
SIMILAR_URL = "https://api.trychannel3.com/v1/similar"

SEEDS = {}
for line in (VOCABS / "style-vocabulary.jsonl").read_text().splitlines():
    if line.strip():
        r = json.loads(line)
        SEEDS[r["style_id"]] = f"{r['name'].replace(' style','')} jewelry"
for line in (VOCABS / "symbol-vocabulary.jsonl").read_text().splitlines():
    if not line.strip(): continue
    r = json.loads(line)
    if r["symbol_id"].startswith("sign_"):
        SEEDS[r["symbol_id"]] = f"{r['name']} jewelry"
    elif r["symbol_id"].startswith("tarot_"):
        SEEDS[r["symbol_id"]] = f"the {r['name']} tarot necklace"

def tokens(s):
    return [t for t in re.split(r"[^a-z0-9]+", (s or "").lower()) if t]

phrase_index = []
for vf in sorted(VOCABS.glob("*-vocabulary.jsonl")):
    for line in vf.read_text().splitlines():
        if not line.strip(): continue
        rec = json.loads(line)
        tid = rec.get("style_id") or rec.get("symbol_id") or rec.get("context_id")
        for ph in rec.get("phrases") or []:
            phrase_index.append((tid, tokens(ph)))

def match_terms(tt):
    matched = set()
    for term, ph in phrase_index:
        n = len(ph)
        for i in range(len(tt) - n + 1):
            if tt[i:i+n] == ph:
                matched.add(term); break
    return matched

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
        except Exception as e:
            if attempt < retries: time.sleep(2); continue
            raise
    raise RuntimeError("unreachable")

manifest = {"run": RUN, "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "search_calls": [], "similar_calls": []}
sdir, idir = BASE / "raw" / "search", BASE / "raw" / "similar"
seed_registry = {}  # term -> [(product_id, title, validation)]
for term, query in sorted(SEEDS.items()):
    status, raw = post(SEARCH_URL, {"query": query, "limit": 20})
    fn = sdir / f"{term}.json"; fn.write_bytes(raw)
    manifest["search_calls"].append({"term": term, "query": query, "status": status,
        "sha256": hashlib.sha256(raw).hexdigest()})
    if status != 200: print(f"search {term}: HTTP {status}"); continue
    prods = json.loads(raw).get("products", [])
    validated = [p for p in prods if term in match_terms(tokens(p.get("title")))]
    for p in prods:
        t = tokens(p.get("title")); seed_registry.setdefault(term, [])
    picks, seen = [], set()
    pool = validated if validated else prods
    for p in pool:
        if p["id"] in seen: continue
        seen.add(p["id"])
        picks.append(p)
        if len(picks) == 2: break
    seed_registry[term] = [(p["id"], p["title"], "title_match" if validated else "query_only")
                           for p in picks]
    time.sleep(0.2)
    print(f"search {term:24} {len(prods):2} products, validated {len(validated):2}, seeds {len(picks)}")

for term, seeds in sorted(seed_registry.items()):
    for i, (pid, title, validation) in enumerate(seeds):
        status, raw = post(SIMILAR_URL, {"product_id": pid, "limit": 10})
        fn = idir / f"{term}-{i}-{pid}.json"; fn.write_bytes(raw)
        manifest["similar_calls"].append({
            "term": term, "product_id": pid, "seed_title": title[:100],
            "seed_validation": validation, "status": status,
            "sha256": hashlib.sha256(raw).hexdigest()})
        time.sleep(0.2)
        if status != 200: print(f"similar {term} {pid}: HTTP {status}")

manifest["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
json.dump(manifest, open(BASE / "capture-manifest.json", "w"), indent=1)
ok_s = sum(1 for c in manifest["search_calls"] if c["status"] == 200)
ok_i = sum(1 for c in manifest["similar_calls"] if c["status"] == 200)
print(f"\ndone: {ok_s}/{len(manifest['search_calls'])} searches, {ok_i}/{len(manifest['similar_calls'])} similar OK")
