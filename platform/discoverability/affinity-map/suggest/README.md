# suggest(): the consumer-side surface, qloo-style, ours transparent

owner 2026-10-15 ("do it"), after reconnaissance on how qloo's taste api
works (recon only, never production). the core lesson copied: similarity is
COMPUTED AT QUERY TIME from composed signals, not stored as edges. the
lesson refused: opacity. every ranked row carries its provenance trail -
which families contributed, with what values, and the why (shared facets,
exemplar titles, collections).

## usage

    node suggest.mjs --seed celestial [--seed gothic] [--top 10] [--json]
    node suggest.mjs --profile profile-003-celestial-dreamer
    node suggest.mjs --axis femininity        # the disparate-yet-affine surface

seeds are vocabulary term ids. profiles load corpus/profiles/*.json
(seeded_affinities keys are read as seeds; weights refine later).

## families read (all committed, deterministic artifacts)

| family     | artifact                                        | note |
|------------|-------------------------------------------------|------|
| prior      | affinity-table.json neighbors                   | the structural spine, facet-based |
| seller     | corpus-co-occurrence/co-occurrence.jsonl        | marketplace co-titling, sign<->sign menu pairs excluded |
| merch      | corpus-co-occurrence/collection-overlaps.jsonl  | brand merchandising acts, curated collection map |
| similar    | corpus-co-occurrence/co-similar.jsonl           | channel3 /v1/similar, runs c3sim..c3sim4, lift-gated |
| curator    | corpus-co-occurrence/co-curation.jsonl          | empty today; contributes zero until storefront captures |
| popularity | suggest/prevalence.jsonl                        | title prevalence over the 20 gated corpora, sqrt-damped |

## weights (declared priors, not learned - there is no click data to learn from)

| weight     | value | why |
|------------|-------|-----|
| prior      | 0.50  | the governed structural prior stays the spine |
| similar    | 0.175 | third-party opaque model: corroborates below prior, above seller |
| seller     | 0.15  | marketplace co-titling is real but keyword-inflated |
| merch      | 0.10  | brand acts are deliberate but sparse |
| curator    | 0.025 | empty today; kept for the storefront era |
| popularity | 0.05  | qloo lesson: popularity as a prior inside the fusion, never a filter |

seeds compose additively (sum capped at 1): more supporting seeds = more
evidence. change weights here only, and say why in this file.

## axis seeding (2026-12-24): the disparate-yet-affine surface

`--axis femininity` ranks every term carrying that declared axis facet,
regardless of class - venus/aphrodite, freyja, isis, medusa, persephone,
rose, artemis, pomegranate (then aegis, lotus, athena, evil eye, hamsa).
axes are not terms and families are term-keyed, so axis mode fuses nothing
else: the declared axis weight is the ranking. this is the owner's example
made executable ("with just femininity you get the venus icon but also
medusa, the aegis, the evil eye"). axes come from the spirituality vertical
(config v0.3.0) plus any existing facet of class `axis`.

## honest limits

- weights are declared, not learned; the fusion is a judgment, visible.
- the curator family contributes zero until storefront captures exist.
- tarot cards are phraseless, so their popularity is 0 and they rank on
  prior + evidence alone (documented, not a bug).
- the falkordb port lives in suggest-queries.cypher; this file is the
  reference implementation until the instance is live.
