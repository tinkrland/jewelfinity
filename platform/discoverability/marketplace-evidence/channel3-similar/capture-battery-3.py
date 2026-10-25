#!/usr/bin/env python3
"""channel3 CO_SIMILAR_WITH capture battery, run c3sim3-2026-10-25.

owner 2026-10-25: "i have 20k ish free keys there" - quota is no
constraint; densify. battery 3: same 53 seed terms, up to 15 seed
products per term (page-2 search fetch where title validation runs
short), /v1/similar limit 30 per seed. ~890 calls, ~24k neighbors
scanned - the lift statistics graduate from sketch to measurement.
resumable: raw files are the record, manifest appended per call.
"""
import json, re, time, os, hashlib, pathlib, urllib.request, urllib.error

RUN = "c3sim3-2026-10-25"
BASE = pathlib.Path(__file__).resolve().parent
ROOT = BASE.parents[3]
VOCABS = ROOT / "offerings" / "styles"
KEY = os.environ["TRYCHANNEL3_API_KEY"]
SEARCH_URL = "https://api.trychannel3.com/v1/search"
SIMILAR_URL = "https://api.trychannel3.com/v1/similar"
SDIR, IDIR = BASE / "raw3" / "search", BASE / "raw3" / "similar"
MANIFEST = BASE / "capture-manifest-3.jsonl"
SEEDS_PER_TERM, NEIGHBOR_LIMIT, SEARCH_LIMIT = 15, 30, 30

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

def mlog(kind, rec):
    with open(MANIFEST, "a") as f:
        f.write(json.dumps({"run": RUN, "kind": kind, **rec}) + "\n")

seed_registry = {}
for term, query in sorted(SEEDS.items()):
    prods = []
    for page in (1, 2):
        fn = SDIR / f"{term}.json" if page == 1 else SDIR / f"{term}-p2.json"
        if fn.exists():
            d = json.loads(fn.read_text()); prods = d.get("products", [])
        else:
            body = {"query": query, "limit": SEARCH_LIMIT}
            if page == 2:
                tok = json.loads((SDIR / f"{term}.json").read_text()).get("next_page_token")
                if not tok: break
                body["page_token"] = tok
            status, raw = post(SEARCH_URL, body)
            fn.write_bytes(raw)
            mlog("search", {"term": term, "query": query, "page": page, "status": status,
                           "sha256": hashlib.sha256(raw).hexdigest()})
            time.sleep(0.2)
            if status != 200: break
            prods = prods + json.loads(raw).get("products", []) if page == 2 else json.loads(raw).get("products", [])
    if not prods:
        print(f"search {term}: no products", flush=True); continue
    if term in ATTR_VALIDATION:
        attr, vals = ATTR_VALIDATION[term]
        validated = [p for p in prods if vals & set((p.get("structured_attributes") or {}).get(attr) or [])]
        mode = "attribute_match"
    else:
        validated = [p for p in prods if term in match_terms(tokens(p.get("title")))]
        mode = "title_match"
    pool = validated if validated else prods
    picks, seen = [], set()
    for p in pool:
        if p["id"] in seen: continue
        seen.add(p["id"]); picks.append(p)
        if len(picks) == SEEDS_PER_TERM: break
    seed_registry[term] = [(p["id"], p["title"], mode if validated else "query_only") for p in picks]

total_seeds = sum(len(v) for v in seed_registry.values())
print(f"seeds registered: {total_seeds} across {len(seed_registry)} terms", flush=True)
for term, seeds in sorted(seed_registry.items()):
    for i, (pid, title, validation) in enumerate(seeds):
        ifn = IDIR / f"{term}-{i}-{pid}.json"
        if ifn.exists(): continue
        status, raw = post(SIMILAR_URL, {"product_id": pid, "limit": NEIGHBOR_LIMIT})
        ifn.write_bytes(raw)
        mlog("similar", {"term": term, "product_id": pid, "seed_title": title[:100],
             "seed_validation": validation, "status": status,
             "sha256": hashlib.sha256(raw).hexdigest()})
        time.sleep(0.2)
        if status != 200: print(f"similar {term} {pid}: HTTP {status}", flush=True)

mlog("done", {"finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
print(f"done: {len(list(IDIR.glob('*.json')))} similar captured", flush=True)
