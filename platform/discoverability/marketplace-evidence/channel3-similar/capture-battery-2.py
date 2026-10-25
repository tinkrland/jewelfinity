#!/usr/bin/env python3
"""channel3 CO_SIMILAR_WITH capture battery, run c3sim2-2026-10-25.

owner 2026-10-25: "lean into use of the key as much as helps for
build" - enlarged battery: 53 seed terms (45 prior + 4 wear-context +
4 metal seeds), search limit 30, up to 5 seed products per term,
/v1/similar limit 30 per seed. metals validate via the
jewelry-material attribute (title phrases are absent for most
metals); wear contexts validate via title phrases. quota: default
plan 10,000/day, 10/s; this run is ~320 calls, throttled, 429-aware.
"""
import json, re, time, os, hashlib, pathlib, urllib.request, urllib.error

RUN = "c3sim2-2026-10-25"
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
for vf in ["symbol-vocabulary.jsonl", "wear-context-vocabulary.jsonl"]:
    for line in (VOCABS / vf).read_text().splitlines():
        if not line.strip(): continue
        r = json.loads(line)
        if r.get("symbol_id", "").startswith("sign_"):
            SEEDS[r["symbol_id"]] = f"{r['name']} jewelry"
        elif r.get("symbol_id", "").startswith("tarot_"):
            SEEDS[r["symbol_id"]] = f"the {r['name']} tarot necklace"
        elif r.get("context_id") == "everyday_wear": SEEDS[r["context_id"]] = "everyday jewelry"
        elif r.get("context_id") == "stacks": SEEDS[r["context_id"]] = "stacking rings"
        elif r.get("context_id") == "special_occasion": SEEDS[r["context_id"]] = "statement jewelry"
        elif r.get("context_id") == "ceremony_commitment": SEEDS[r["context_id"]] = "engagement ring"
SEEDS["metal_gold"] = "gold jewelry"
SEEDS["metal_silver"] = "sterling silver jewelry"
SEEDS["metal_platinum"] = "platinum jewelry"
SEEDS["metal_copper"] = "copper jewelry"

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

ATTR_VALIDATION = {
    "metal_gold": ("jewelry-material", {"Gold"}),
    "metal_silver": ("jewelry-material", {"Sterling silver", "Silver"}),
    "metal_platinum": ("jewelry-material", {"Platinum"}),
    "metal_copper": ("jewelry-material", {"Copper"}),
}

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

MANIFEST = BASE / "capture-manifest-2.jsonl"
sdir, idir = BASE / "raw2" / "search", BASE / "raw2" / "similar"
def mlog(kind, rec):
    rec = {"run": RUN, "kind": kind, **rec}
    with open(MANIFEST, "a") as f: f.write(json.dumps(rec) + "\n")
seed_registry = {}
done_sim = {ln.split("-", 2)[2].rsplit(".", 1)[0]
            for f in idir.glob("*.json")
            for ln in [f.name]}
for term, query in sorted(SEEDS.items()):
    sfn = sdir / f"{term}.json"
    if sfn.exists():
        status, raw = 200, sfn.read_bytes()
    else:
        status, raw = post(SEARCH_URL, {"query": query, "limit": 30})
        sfn.write_bytes(raw)
        mlog("search", {"term": term, "query": query, "status": status,
            "sha256": hashlib.sha256(raw).hexdigest()})
        time.sleep(0.2)
    if status != 200:
        print(f"search {term}: HTTP {status}"); continue
    prods = json.loads(raw).get("products", [])
    if term in ATTR_VALIDATION:
        attr, vals = ATTR_VALIDATION[term]
        validated = [p for p in prods if vals & set((p.get("structured_attributes") or {}).get(attr) or [])]
        vmode = "attribute_match"
    else:
        validated = [p for p in prods if term in match_terms(tokens(p.get("title")))]
        vmode = "title_match"
    picks, seen = [], set()
    for p in (validated if validated else prods):
        if p["id"] in seen: continue
        seen.add(p["id"]); picks.append(p)
        if len(picks) == 5: break
    seed_registry[term] = [(p["id"], p["title"], vmode if validated else "query_only")
                           for p in picks]
    time.sleep(0.2)
    print(f"search {term:24} {len(prods):2} products, validated {len(validated):2}, seeds {len(picks)}")

for term, seeds in sorted(seed_registry.items()):
    for i, (pid, title, validation) in enumerate(seeds):
        ifn = idir / f"{term}-{i}-{pid}.json"
        if ifn.exists(): continue
        status, raw = post(SIMILAR_URL, {"product_id": pid, "limit": 30})
        ifn.write_bytes(raw)
        mlog("similar", {"term": term, "product_id": pid, "seed_title": title[:100],
            "seed_validation": validation, "status": status,
            "sha256": hashlib.sha256(raw).hexdigest()})
        time.sleep(0.2)
        if status != 200: print(f"similar {term} {pid}: HTTP {status}", flush=True)

mlog("done", {"finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
n_s = len(list(sdir.glob("*.json"))); n_i = len(list(idir.glob("*.json")))
print(f"\ndone: {n_s} searches, {n_i} similar captured", flush=True)
