#!/usr/bin/env python3
"""the algorithmic-similarity family: channel3 /v1/similar neighborhoods.

runs c3sim-2026-10-25 (battery 1: 45 seed terms, 2 seeds x 10 neighbors)
and c3sim2-2026-10-25 (battery 2, owner: "lean into the key as much as
helps": 53 seed terms incl. wear-contexts + metals, 5 seeds x 30
neighbors). third-party, cross-retailer, endorsement-free product
similarity, now with TWO projection channels:

- title: the governed phrase vocabulary on neighbor titles
- attribute: a CURATED, DECLARED map from channel3's structured
  attributes onto vocabulary terms, grounded in the observed value
  distributions (pattern Stars 125x, Sterling silver 461x etc.):
    pattern Stars -> celestial
    jewelry-material Sterling silver / Silver -> metal_silver
    jewelry-material Gold -> metal_gold
    necklace-design Statement -> special_occasion ('statement piece'
      is a governed phrase of that wear-context)
  deliberately NOT mapped: Geometric (conflates deco/modernist),
  Graphic/Characters (media brands), Hearts/Animal (no vocabulary
  terms), gemstone-type (non-solimet). curated maps are visible
  here, vocabulary changes remain owner-authorized.

run dedupe: battery 2 supersedes battery 1 per (term, product_id) -
its limit-30 responses cover battery 1's limit-10 subsets. menu-filter
applies (sign-to-sign = listing-format artifact). self-similarity is
reported per channel, never emitted as an edge. seed validation is
recomputed deterministically from the committed search responses
(title phrase match; jewelry-material match for metal seeds;
query_only recorded when neither holds).
"""
import json, re, hashlib, pathlib, collections, importlib.util

ROOT = pathlib.Path(__file__).resolve().parents[4]
EV = ROOT / "platform" / "discoverability" / "marketplace-evidence"
C3 = EV / "channel3-similar"
VOCABS = ROOT / "offerings" / "styles"
OUT = pathlib.Path(__file__).resolve().parent

spec = importlib.util.spec_from_file_location("prs", EV / "symbol-segment" / "process-raw-segments.py")
prs = importlib.util.module_from_spec(spec); spec.loader.exec_module(prs)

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

ATTR_MAP = {
    ("pattern", "Stars"): "celestial",
    ("jewelry-material", "Sterling silver"): "metal_silver",
    ("jewelry-material", "Silver"): "metal_silver",
    ("jewelry-material", "Gold"): "metal_gold",
    ("necklace-design", "Statement"): "special_occasion",
}
ATTR_VALIDATION = {
    "metal_gold": ("jewelry-material", {"Gold"}),
    "metal_silver": ("jewelry-material", {"Sterling silver", "Silver"}),
    "metal_platinum": ("jewelry-material", {"Platinum"}),
    "metal_copper": ("jewelry-material", {"Copper"}),
}

def attr_terms(p):
    sa = p.get("structured_attributes") or {}
    out = set()
    for k, vs in sa.items():
        for v in (vs if isinstance(vs, list) else [vs]):
            t = ATTR_MAP.get((k, v))
            if t: out.add(t)
    return out

# --- collect similar calls across both batteries, run2 supersedes run1
calls = {}  # (term, pid) -> (sim_fn, search_products)
# later runs supersede earlier per (term, product_id): raw3 (battery 3)
# > raw2 > raw. owner 2026-10-25: "i have 20k ish free keys there" -
# quota is no constraint; battery 3 densified to 15 seeds x 30
# neighbors (671 seed products, ~20k neighbors), so the lift
# statistics graduate from sketch to measurement.
for sim_dir, search_dir, run in [(C3 / "raw" / "similar", C3 / "raw" / "search", "c3sim"),
                                 (C3 / "raw2" / "similar", C3 / "raw2" / "search", "c3sim2"),
                                 (C3 / "raw3" / "similar", C3 / "raw3" / "search", "c3sim3"),
                                 (C3 / "raw4" / "similar", C3 / "raw3" / "search", "c3sim4")]:
    for sf in sorted(search_dir.glob("*.json")):
        term = sf.stem
        try: products = json.loads(sf.read_text()).get("products", [])
        except Exception: products = []
        p2 = sf.parent / f"{term}-p2.json"   # battery 3 page-2 seed pool
        if p2.exists():
            try: products = products + json.loads(p2.read_text()).get("products", [])
            except Exception: pass
        for simf in sorted(sim_dir.glob(f"{term}-*-*.json")):
            term2, idx, pid = simf.name[:-5].rsplit("-", 2)
            if term2 != term: continue
            calls[(term, pid)] = (simf, products, run)

input_hash = hashlib.sha256(json.dumps(
    sorted(str(simf) + ":" + hashlib.sha256(simf.read_bytes()).hexdigest()
           for (simf, _, _) in calls.values())).encode()).hexdigest()

pairs = {}
self_sim_title = collections.Counter(); self_sim_attr = collections.Counter()
scanned = 0; val_modes = collections.Counter()
# lift correction: attribute values are UNEVENLY common (Gold sits on
# ~41% of all products). a pair term->metal_gold at base rate is a
# popularity artifact, not affinity - the zodiac-menu lesson in a new
# coat. lift = P(attr-term | neighbors of this seed term) /
# P(attr-term | all neighbors scanned); declared threshold 1.25.
term_neighbors = collections.Counter()   # seed term -> neighbors scanned
attr_global = collections.Counter()        # attr-projected term -> product count
attr_by_term = collections.defaultdict(collections.Counter)  # seed -> nb -> count
for (term, pid), (simf, search_products, run) in sorted(calls.items()):
    seed = next((p for p in search_products if p.get("id") == pid), None)
    if term in ATTR_VALIDATION:
        attr, vals = ATTR_VALIDATION[term]
        valid = seed and vals & set((seed.get("structured_attributes") or {}).get(attr) or [])
        mode = "attribute_match" if valid else "query_only"
    else:
        valid = seed and term in match_terms(tokens(seed.get("title")))
        mode = "title_match" if valid else "query_only"
    val_modes[(run, mode)] += 1
    neighbors = json.loads(simf.read_text()).get("products", [])
    for p in neighbors:
        scanned += 1
        term_neighbors[term] += 1
        title_t = match_terms(tokens(p.get("title")))
        attr_t = attr_terms(p)
        for t in attr_t: attr_global[t] += 1
        for t in attr_t: attr_by_term[term][t] += 1
        clean = prs.solimet_check(p.get("title") or "")
        for nb in sorted(title_t | attr_t):
            if nb == term:
                if nb in title_t: self_sim_title[term] += 1
                if nb in attr_t: self_sim_attr[term] += 1
                continue
            if term.startswith("sign_") and nb.startswith("sign_"): continue  # menu filter
            d = pairs.setdefault((term, nb), {"count_title": 0, "count_attr": 0,
                                              "clean": 0, "exemplars": [], "seeds": []})
            if nb in title_t: d["count_title"] += 1
            if nb in attr_t: d["count_attr"] += 1
            d["clean"] += int(bool(clean))
            if len(d["exemplars"]) < 3: d["exemplars"].append(p.get("title", "")[:90])
            if (seed.get("title") or "?")[:60] not in d["seeds"]:
                d["seeds"].append((seed.get("title") or "?")[:60])

LIFT_THRESHOLD = 1.25  # declared: attr pairs must exceed base rate by 25%

def attr_lift(a, b):
    if attr_global[b] == 0 or term_neighbors[a] == 0: return None
    return (attr_by_term[a][b] / term_neighbors[a]) / (attr_global[b] / scanned)

with open(OUT / "co-similar.jsonl", "w") as f:
    for (a, b), d in sorted(pairs.items()):
        count = d["count_title"] + d["count_attr"]
        f.write(json.dumps({
            "term_a": a, "term_b": b, "count": count,
            "count_title": d["count_title"], "count_attr": d["count_attr"],
            "attr_lift": round(attr_lift(a, b) or 0, 3),
            "clean": d["clean"], "seed_products": d["seeds"][:2],
            "exemplars": d["exemplars"], "input_hash": input_hash}, ensure_ascii=False) + "\n")

def esc(s): return str(s).replace("\\", "\\\\").replace("'", "\\'")
stmts = []
print("attr base rates (global):", {t: f"{c/scanned:.2f}" for t, c in attr_global.most_common()})
for (a, b), d in sorted(pairs.items()):
    n_title, n_attr = d["count_title"], d["count_attr"]
    lift = attr_lift(a, b) or 0
    kept = n_title >= 2 or (n_attr >= 2 and lift >= LIFT_THRESHOLD)
    if not kept: continue
    stmts.append(
        f"MATCH (a:Term {{id: '{a}'}}), (b:Term {{id: '{b}'}}) "
        f"MERGE (a)-[:CO_SIMILAR_WITH {{count: {n_title + n_attr}, "
        f"count_title: {n_title}, count_attr: {n_attr}, attr_lift: {round(lift, 3)}, clean: {d['clean']}, "
        f"input_hash: '{input_hash}'}}]->(b)")
with open(OUT / "load-cosimilar.cypher", "w") as f:
    f.write("// channel3 /v1/similar family, runs c3sim + c3sim2 2026-10-25\n")
    f.write(f"// input_hash {input_hash}\n// apply after load.cypher\n")
    for s in stmts: f.write(s + ";\n")

total_pairs = len(pairs)
print(f"similar calls merged: {len(calls)}; neighbors scanned: {scanned}; pairs: {total_pairs}; edges (count>=2): {len(stmts)}")
print("validation modes:", dict(val_modes))
print("self-sim title top:", self_sim_title.most_common(4))
print("self-sim attr top:", self_sim_attr.most_common(4))
for (a, b), d in sorted(pairs.items(),
                       key=lambda kv: -(kv[1]["count_title"] + kv[1]["count_attr"]))[:18]:
    print(f"  {d['count_title']+d['count_attr']:3} (t{d['count_title']}/a{d['count_attr']})  {a:24} -> {b}")
