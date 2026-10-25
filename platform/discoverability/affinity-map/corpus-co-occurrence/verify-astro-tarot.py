#!/usr/bin/env python3
"""NEW QUESTION (owner 2026-10-25: "continue that w a new question"):
does third-party product similarity recover the astro-tarot
correspondences - or is the measured sign elevation a witchy-shop
cross-listing artifact?

channel3 /v1/similar neighborhoods around tarot-seeded products,
batteries 3+4 (21 cards, up to 45 seeds per card x 30 neighbors =
26,563 tarot-seeded neighbors; battery 4's -p2 naming bug is
normalized in raw4). sign terms project from neighbor titles via the
governed single-name phrases. lift = rate in the card's neighbors /
rate in the 20,115-neighbor battery-3 pool. confound metric: a
sign-name neighbor whose title is ITSELF tarot-themed (tarot|arcana|
witch|mystic|spiritual|occult|divination) is a cross-listed product
of a witchy shop, not correspondence evidence.
"""
import json, re, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parents[4]
C3 = ROOT / "platform" / "discoverability" / "marketplace-evidence" / "channel3-similar"
VOCABS = ROOT / "offerings" / "styles"

def tokens(s):
    return [t for t in re.split(r"[^a-z0-9]+", (s or "").lower()) if t]

sign_names = {}
for line in (VOCABS / "symbol-vocabulary.jsonl").read_text().splitlines():
    if not line.strip(): continue
    r = json.loads(line)
    if r.get("symbol_id", "").startswith("sign_") and r.get("phrases"):
        sign_names[r["symbol_id"]] = r["phrases"][0]

def match_signs(tt):
    return {sid for sid, ph in sign_names.items() if ph in tt}

TAROT_WORDS = {"tarot", "arcana", "witch", "witchy", "mystic", "mystical",
               "spiritual", "occult", "esoteric", "divination"}

# sign base rates: battery-3 pool, all seed terms
glob = collections.Counter(); glob_n = 0
for simf in sorted((C3 / "raw3" / "similar").glob("*.json")):
    for p in json.loads(simf.read_text()).get("products", []):
        glob_n += 1
        for s in match_signs(tokens(p.get("title") or "")): glob[s] += 1
base = {s: c / glob_n for s, c in glob.items()}

# tarot-seeded neighbors, batteries 3+4 merged (seeds disjoint by construction)
tarot_sign = collections.defaultdict(lambda: collections.defaultdict(list))
tarot_n = collections.Counter()
for simdir in [(C3 / "raw3" / "similar"), (C3 / "raw4" / "similar")]:
    for simf in sorted(simdir.glob("tarot_*.json")):
        card = simf.name[:-5].rsplit("-", 2)[0]
        for p in json.loads(simf.read_text()).get("products", []):
            tarot_n[card] += 1
            tt = tokens(p.get("title") or "")
            themed = bool(set(tt) & TAROT_WORDS)
            for s in match_signs(tt):
                tarot_sign[card][s].append(themed)

GD = {"tarot_justice": "sign_libra", "tarot_wheel_of_fortune": "sign_sagittarius",
      "tarot_death": "sign_scorpio", "tarot_devil": "sign_capricorn", "tarot_star": "sign_aquarius",
      "tarot_moon": "sign_pisces", "tarot_strength": "sign_leo", "tarot_temperance": "sign_sagittarius",
      "tarot_hermit": "sign_virgo", "tarot_chariot": "sign_cancer", "tarot_lovers": "sign_gemini"}

total_nb = sum(tarot_n.values())
total_sign = sum(len(v) for c in tarot_sign.values() for v in c.values())
print(f"tarot-seeded neighbors (b3+b4): {total_nb}; sign-title hits: {total_sign}")
print(f"\ncard | top sign lift (hits/n) | themed-share | GD")
gd_hits = 0; gd_ranked = 0
rows = []
for card in sorted(tarot_sign):
    n = tarot_n[card]
    scored = []
    for s, themed in tarot_sign[card].items():
        c = len(themed)
        if base.get(s, 0) > 0 and c >= 3:
            scored.append(((c / n) / base[s], s, c, themed))
    scored.sort(reverse=True)
    if not scored: continue
    lift, s, c, themed = scored[0]
    xl = sum(themed) / len(themed)
    gd = GD.get(card)
    mark = ""
    if gd:
        gd_ranked += 1
        hit = any(x[1] == gd for x in scored[:2])
        gd_hits += int(hit)
        mark = f"{gd.split('_')[1]}{' HIT' if hit else ''}"
    rows.append((card, s, lift, c, n, xl, mark))
    print(f"  {card.replace('tarot_',''):17} {s.split('_')[1]:10} {lift:4.1f}x ({c:2}/{n})  {xl:4.0%}  {mark}")
print(f"\nGD top-2 recovery: {gd_hits}/{gd_ranked}")

# card-independence: the generic witchy-shop elevation
for target in ["sign_aquarius", "sign_taurus"]:
    rates = {c: len(tarot_sign[c].get(target, [])) / tarot_n[c] for c in tarot_n if tarot_n[c] > 400}
    b = base.get(target, 0)
    vals = sorted(rates.values())
    print(f"{target.split('_')[1]}: base {b:.4f}, card rates min/med/max "
          f"{vals[0]/b:.1f}x/{vals[len(vals)//2]/b:.1f}x/{vals[-1]/b:.1f}x across {len(vals)} cards")
xl_shares = [r[5] for r in rows]
print(f"tarot-themed share of top-sign neighbor products: median {sorted(xl_shares)[len(xl_shares)//2]:.0%}")
