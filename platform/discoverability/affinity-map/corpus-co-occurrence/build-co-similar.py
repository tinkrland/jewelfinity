#!/usr/bin/env python3
"""the algorithmic-similarity family: channel3 /v1/similar neighborhoods,
run c3sim-2026-10-25 (owner 2026-10-25: "fair, do it").

third-party, cross-retailer, endorsement-free product similarity -
the register qloo's recon surfaced, now ours with provenance. for each
seed term's seed products, channel3's own model returns its closest
neighbors; we project neighbor titles through the phrase vocabulary and
pair them with the source term. menu-filter applies (sign-to-sign =
listing-format artifact, same policy as the seller family). seed
honesty: phraseless tarot seeds are query_only validated; neighbors
carrying the SOURCE term itself count as self_similarity (reported,
never emitted as an edge).
"""
import json, re, hashlib, pathlib, collections, importlib.util

ROOT = pathlib.Path(__file__).resolve().parents[4]
EV = ROOT / "platform" / "discoverability" / "marketplace-evidence"
C3 = EV / "channel3-similar"
VOCABS = ROOT / "offerings" / "styles"
OUT = pathlib.Path(__file__).resolve().parent
RAW_SIM = C3 / "raw" / "similar"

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

manifest = json.load(open(C3 / "capture-manifest.json"))
input_hash = hashlib.sha256(json.dumps(
    sorted(c["sha256"] for c in manifest["search_calls"] + manifest["similar_calls"])).encode()).hexdigest()

pairs = {}
self_sim = collections.Counter(); scanned = 0
for call in manifest["similar_calls"]:
    if call["status"] != 200: continue
    fn = next(RAW_SIM.glob(f"{call['term']}-*-{call['product_id']}.json"))
    prods = json.loads(fn.read_text()).get("products", [])
    src = call["term"]
    for p in prods:
        scanned += 1
        tt = match_terms(tokens(p.get("title")))
        clean = prs.solimet_check(p.get("title") or "")
        for nb in tt:
            if nb == src:
                self_sim[src] += 1; continue
            if src.startswith("sign_") and nb.startswith("sign_"): continue  # menu filter
            d = pairs.setdefault((src, nb), {"count": 0, "clean": 0, "exemplars": [], "seeds": []})
            d["count"] += 1
            d["clean"] += int(bool(clean))
            if len(d["exemplars"]) < 3: d["exemplars"].append(p.get("title", "")[:90])
            if call["seed_title"][:60] not in d["seeds"]: d["seeds"].append(call["seed_title"][:60])

with open(OUT / "co-similar.jsonl", "w") as f:
    for (a, b), d in sorted(pairs.items()):
        f.write(json.dumps({
            "term_a": a, "term_b": b, "count": d["count"], "clean": d["clean"],
            "seed_products": d["seeds"][:2],
            "exemplars": d["exemplars"], "input_hash": input_hash}, ensure_ascii=False) + "\n")

def esc(s): return str(s).replace("\\", "\\\\").replace("'", "\\'")
stmts = []
for (a, b), d in sorted(pairs.items()):
    if d["count"] < 2: continue
    stmts.append(
        f"MATCH (a:Term {{id: '{a}'}}), (b:Term {{id: '{b}'}}) "
        f"MERGE (a)-[:CO_SIMILAR_WITH {{count: {d['count']}, clean: {d['clean']}, "
        f"input_hash: '{input_hash}'}}]->(b)")
with open(OUT / "load-cosimilar.cypher", "w") as f:
    f.write("// channel3 /v1/similar family, run c3sim-2026-10-25\n")
    f.write(f"// input_hash {input_hash}\n// apply after load.cypher\n")
    for s in stmts: f.write(s + ";\n")

print(f"neighbors scanned: {scanned}; distinct pairs: {len(pairs)}; edges (count>=2): {len(stmts)}")
print("self-similarity top (source term present in its own neighbors):", self_sim.most_common(5))
for (a, b), d in sorted(pairs.items(), key=lambda kv: -kv[1]["count"])[:16]:
    print(f"  {d['count']:3}  {a:24} -> {b}")
