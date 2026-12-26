# affinity backend (jewelfinity), consolidated 2026-12-24

one structural prior, four evidence families, one consumer surface, one
graph. everything deterministic, rebuildable, provenance-carrying, and
stone-free per the solimet rule. this file is the map of the whole
backend; each component's own readme carries its detail.

## the shape

    inputs: governed vocabularies (146 terms: 13 style + 44 symbol + 4 wear-context
            + 26 spirituality, owner-authorized 2026-12-24)
      -> structural prior            affinity-table.json (146 terms, pinned input/output hashes)
      -> evidence families (four)    built over committed captures, one jsonl + one cypher each
      -> consumer surface            suggest/suggest.mjs (query-time fusion, provenance trails)
      -> falkordb                    why-layer + the families as separate relationship families

the graph never holds primary truth. every artifact below is the truth;
the graph is derived and droppable. recommendations are a surface on top
of the understanding, never a marketing push (spec ruling, unchanged).

## components, build order, and commands

1. structural prior (cold-start taste table)
   - build:   node platform/discoverability/affinity-map/build-affinity-table.mjs
   - check:   node platform/discoverability/affinity-map/check-affinity-table.mjs
   - out:     affinity-table.json  (per term: facets + ranked neighbors with
              weighted shared-facet explanations; byte-identical on rebuild)

2. popularity prior (for the consumer surface)
   - build:   python3 platform/discoverability/affinity-map/suggest/build-prevalence.py
   - out:     suggest/prevalence.jsonl (25 phrase-bearing terms over the 20
              gated corpora; 486 term-bearing clean titles; input_hash pinned)

3. evidence families (all in corpus-co-occurrence/)
   - seller register:        python3 build-co-occurrence.py
       -> co-occurrence.jsonl (93 pairs) + load-cooccurrence.cypher (69 edges)
       source: the 20 committed .solimet.jsonl corpora (3,050 titles, all
       registers' batteries since 2026-10-09). gates: solimet v3, count>=2,
       zodiac menu filter (sign-to-sign pairs are a listing-format artifact).
   - curator register:       python3 build-co-curation.py
       -> co-curation.jsonl (0 rows, structurally empty) + load-cocuration.cypher
       source: shopmy 2026-10-14 battery (786 named curator avatars, 280
       products attributed, 247 with curators). empty at term level: no
       curator endorses two different term-bearing products. the gate to
       non-empty is storefront-level capture, not more search cards.
   - merchandising acts:     python3 build-co-merchandising.py
       -> co-merchandising.jsonl (0 term pairs) + collection-overlaps.jsonl
       (23 collection pairs, 216 cross-membership products) + load-comerchandised.cypher
       source: 23 themed collections across evryjewels / aweinspired /
       caitlynminimalist (public shopify json, 1,374 products). brand
       themes mostly live outside the vocabulary; the one measured
       cross-term assertion is celestial x tarot family (awe inspired
       merchandises tarot pendant + 5-card spread in both astrology and
       tarot collections).
   - algorithmic similarity:  python3 build-co-similar.py
       -> co-similar.jsonl (481 pairs) + load-cosimilar.cypher (262 edges)
       source: channel3 /v1/similar, runs c3sim..c3sim4 (1,292 similar
       calls, 38,704 neighbors, ~2,100 of a ~20k free-call allowance).
       projection: title phrases + curated declared attribute map
       (pattern Stars->celestial, sterling silver/silver->metal_silver,
       gold->metal_gold, statement->special_occasion). gates: title count>=2
       OR attribute count>=2 with lift>=1.25 against the neighbor base rate
       (popularity is a prior, not evidence), menu filter, solimet v3.

4. consumer surface
   - run:     node platform/discoverability/affinity-map/suggest/suggest.mjs --seed celestial
              node .../suggest.mjs --profile profile-003-celestial-dreamer --top 5
   - weights (declared priors, not learned, one line to change):
              prior 0.50 / similar 0.175 / seller 0.15 / merch 0.10 /
              curator 0.025 / popularity 0.05
   - composition: additive across seeds (sum capped at 1); every ranked row
     carries its trail (family, value, why: shared facets, exemplar titles,
     collections). the transparency is the differentiator vs prior art.
   - falkordb port: suggest/suggest-queries.cypher

5. graph load (when an instance is available)
   - ./provenance-graph/load-all.sh [host] [port] [graph]
   - order: load.cypher (why-layer, 1,527 statements) first, then
     load-cooccurrence, load-cocuration, load-comerchandised, load-cosimilar.
     families are separate relationship types; the why-layer never depends
     on them.

## verticals (owner 2026-12-24: "spirituality is another vertical")

four separate layers: style, symbol, wear-context, spirituality. each
vocabulary input declares its vertical (config v0.3.1). separation rules,
enforced in suggest.mjs:

- axes never merge across verticals. an axis belongs to the vertical whose
  terms carry it (femininity -> spirituality); an axis spanning verticals
  is refused as a dilution bug, not celebrated as breadth.
- joint axis queries (--axis a --axis b) must resolve to ONE vertical.
- --vertical scopes the SURFACE (which vertical's terms may appear in
  results). it never cuts the evidence: cross-vertical affinity (prior,
  families) still flows - celestial's neighbors are tarot cards, which is
  the point of the union. scoping and scoring are different concerns.
- axes inside a vertical stay separate too: softness, rage and motherhood
  are distinct axes, never collapsed into one femininity scalar.

## the spirituality vertical arms (v0.2.0, 2026-12-26)

deities 12, amulets 9, plants 24, animals 20. botany expanded (lily, tulip,
daisy, sunflower, forget-me-not, violet, iris, peony, cherry blossom, fern,
ivy, maple, thistle, poppy, lavender, eucalyptus, wheat) and the fauna arm
added (dove, swan, owl, deer, serpent, butterfly, bee, raven, wolf, horse,
lion, turtle, koi, crane, rabbit, dragonfly, phoenix, peacock, dragon,
hummingbird) - each cited from querit run qbf-2026-12-26, presence measured
at channel3 run c3bf-2026-12-26 (28/28 families stocked 30/30). new axes:
fidelity, grace, transformation, freedom, prosperity, endurance, longevity.

## gates and policies (hold for every family)

- solimet v3 title gate on all corpus work (stone-free).
- zodiac menu filter: sign-to-sign pairs from personalization-menu listings
  are never edges (a listing format, not affinity).
- popularity is a prior, never evidence: attribute-channel pairs need
  lift >= 1.25 against the neighbor base rate.
- curated maps are declared and visible (collection->term, attribute->term),
  never inferred from text.
- no vocabulary change without explicit owner authorization (see
  pending-extensions.md for the waiting list).
- provenance: run id, queries, sha256 per capture; input hashes inside every
  artifact; captures immutable.

## status (2026-12-24)

| layer              | artifact                          | state                  | evidence |
|--------------------|-----------------------------------|------------------------|----------|
| structural prior   | affinity-table.json               | implemented, verified  | 146 terms, pinned hashes, 380 checks |
| spirituality vert. | spirituality-vocabulary.jsonl     | applied 2026-12-24     | 26 terms, cited, stone-free |
| axis surface       | suggest.mjs --axis                | applied 2026-12-24     | latent themes: femininity, protection, ... |
| popularity prior   | suggest/prevalence.jsonl          | implemented            | 25 terms, 20 corpora |
| seller family      | co-occurrence.jsonl + cypher      | implemented            | 93 pairs / 69 edges |
| curator family     | co-curation.jsonl + cypher        | empty (gate: storefronts) | 0 rows |
| merchandising      | collection-overlaps.jsonl + cypher | structure captured    | 23 pairs / 216 products |
| similarity family  | co-similar.jsonl + cypher         | implemented, measured  | 481 pairs / 262 edges |
| consumer surface   | suggest/suggest.mjs               | implemented, validated | weights above |
| why-layer graph    | provenance-graph/load.cypher      | authored, validated    | 1,527 statements |
| personal symbols   | querit-2026-12-24-personal-symbols | research landed       | 10 querit queries + 6 channel3 |

the whole chain rebuilds byte-identical today (all five builders run clean,
git tree unchanged). falkordb apply stays authored-until-instance; the
load-all script is the moment it becomes one command.

## open items (in priority order)

1. vocabulary extensions (owner authorization required): the brand
   merchandising axes and the personal-symbol register - see
   pending-extensions.md. this is the highest-value unblock: 67 measured
   goddess x celestial products cannot be expressed today.
2. curator storefront capture (shopmy curator shops / ltk creator product
   pages behind the confirmed auth0 login door): the gate to a non-empty
   curator family and the first behavioral-adjacent signal.
3. live falkordb apply + the suggest-queries.cypher port verification.
4. channel3 headroom (~18k calls) reserved for new questions, not
   re-densification.

## honest limits

- the evidence families are thin by construction: sellers title to one
  symbol family per listing (1.2% multi-term), brand catalogs speak
  product-line language (the phrase wall), and the attribute channel
  mediates through a curated map.
- the market does not recover esoteric correspondences: astro-tarot
  golden-dawn structure held 2/11 at scale; the measured tarot signal is a
  card-independent aquarius audience overlap (recorded, not edged).
- weights are declared priors. they are auditable and one line to change,
  but they are not learned, and nothing here should be read as a trained
  model.
- spirituality vertical proposal (draft 2026-12-24): mythic/amuletic/botanical, correspondence-chain bridge, evidence captured; awaiting authorization.
