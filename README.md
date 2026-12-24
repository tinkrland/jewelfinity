# jewelfinity

the affinity-map taste engine, decoupled from sculptura.

- spec: platform/discoverability/affinity-map.md
- backend map: platform/discoverability/affinity-map/backend.md (consolidated 2026-12-24)
- spirituality vertical (applied 2026-12-24): offerings/styles/spirituality-vocabulary.jsonl + --axis surface
- module: platform/discoverability/affinity-map/ (build + check scripts, config, table, corpus)
  - structural prior: affinity-table.json (61 terms, pinned hashes)
  - evidence families: corpus-co-occurrence/ (seller co-titles, curator
    endorsements, brand merchandising, third-party algorithmic similarity)
  - consumer surface: suggest/ (query-time fusion, provenance trails)
  - graph: provenance-graph/ (why-layer loader + load-all.sh for the families)
  - waiting list: pending-extensions.md (vocabulary candidates, owner-gated)
- marketplace evidence: platform/discoverability/marketplace-evidence/

## the research portion: visual data curation and style analysis research

named by the owner 2026-10-14. the corpus acquisition and analysis work
(marketplace-evidence batteries across the seller and creator-commerce
registers, the solimet gate, the profile and phrase measurements) is the
visual data curation and style analysis research portion of this repo.
pushes and docs from here frame it under this name; the evidence rules
(provenance capture, solimet filtering, no vocabulary change without a
reviewed citation) are its method.

- governed vocabularies (inputs): offerings/styles/*.jsonl
