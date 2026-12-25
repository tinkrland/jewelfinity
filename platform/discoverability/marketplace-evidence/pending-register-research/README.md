# pending-register research: decoupled evidence dossier (run c3pr-2026-12-24)

owner 2026-12-24: "keep it decoupled from the main engine but do the
research anyway." this dossier is EVIDENCE ONLY. no vocabulary record,
no config change, no prior rebuild, no suggest() change. the engine at
main 52bec48 is untouched; vocabulary authoring for everything below
remains owner-gated per the standing rule.

## what was measured

### channel3 presence (10 candidates, all stocked 30/30)
y2k, pearl, butterfly, initial, angel-number, omamori, numerology,
birth-flower, tree-of-life, serpent. raw searches + sha256 in
channel3/ and capture-manifest.json.

### bridge probes (the disparate-yet-affine test)
- omamori seed -> 15 neighbors carry evil eye x6, eye x8, charm x3.
  the japanese protective amulet sits directly beside the mediterranean
  evil eye in channel3's similarity space. this is the strongest single
  piece of evidence yet that the amuletic arm generalizes across
  pantheons and cultures: protection is a latent axis the market
  itself clusters on.
- angel-number seed -> 15 neighbors carry number x10. the number
  cluster is self-coherent (numbers stay with numbers), which supports
  treating angel numbers as their own register rather than as charms.

### storefront capture (karmaandluck angel-number + omamori collections)
- angel-number collection: 41 product titles, 36 solimet-clean.
- omamori collection: 38 product titles, 28 solimet-clean.
- the two pages share 17 chrome titles (site-wide best-sellers block)
  but differ beyond that (41 vs 38, order differs) - real collection
  content, captured via firecrawl v2.
- clean titles carry vocabulary-adjacent names directly: "Velvet Aegis
  Multi-Stone Hamsa Necklace", "Warden of Peace Gold Evil Eye & Hamsa
  Tennis Bracelet". aegis, hamsa and evil eye are already engine terms;
  the collections are merchandising them alongside angel numbers.

### gate observations (flagged, not patched)
- "Multi-Stone" pieces slip the v3 gate when no named stone appears in
  the title ("Multi-Stone" is not a gate token). karma & luck titles are
  gem-loaded, so this matters at scale.
- collection captures include gift cards in product lists; strip them
  in any projection pass.

## what this does NOT do

- adds no terms (omamori, numerology, y2k, butterfly, initial, pearl,
  tree-of-life, serpent stay candidates in pending-extensions.md)
- changes no weights, families or config
- wires nothing into suggest() or the graph

## provenance

run c3pr-2026-12-24. channel3: 10 searches + 2 similar calls, raw json
+ sha256 in capture-manifest.json. firecrawl v2: 2 collection captures.
querit brand-axis citations live in
../querit-2026-12-24-personal-symbols/brand-axes-trends.json.
