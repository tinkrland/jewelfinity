# spirituality storefronts: firecrawl captures (run c3store-2026-12-24)

owner 2026-12-24: "feel free to do this research w apify querit adaptionlabs
firecrawl etc". apify key present but unused (firecrawl is the designated
storefront tool); adaptionlabs confirmed again useless (not a crawler).

## captures

| store | products | solimet-clean | provenance |
|---|---|---|---|
| karmaandluck.com/collections/all | 52 | 28 | capture-manifest.json |
| tohumdesign.com/collections/all | 100 | 87 | capture-manifest.json |

method: firecrawl v2 /scrape (v1 returns 410 gone - retired), markdown,
product titles from /products/ links, solimet v3 gate parity (word-boundary
regexes copied from symbol-segment/process-raw-segments.py).

## findings

1. karma & luck is stone-heavy (52 -> 28 clean; opal/labradorite/pearl in
titles), tohum is solimet-friendly (87/100).
2. title-level spirituality projection is thin (the brand-title wall again):
K&L clean titles carry lotus 3, hamsa 2, evil eye 1; tohum clean titles
carry ZERO vocabulary phrases.
3. the COLLECTION taxonomy is the better projection unit:
- evil eye has dedicated collections at BOTH brands
  (karmaandluck: evil-eye-jewelry; tohum: tohum-evil-eye + evil-eye-bracelets)
  - the strongest merchandising evidence yet for the amuletic arm.
- karma & luck also merchandises angel numbers ("angel-numbers-by-spiritual-
  gangster-and-karma-and-luck"), numerology-gifts, and an omamori collection
  - direct storefront evidence for the personal-symbol register beyond
  channel3 presence.
- tohum: magical-nature, samsara, crystal lines (stone-heavy lines sit
  outside solimet; the metal lines are the capturable part).
4. gate gap measured: labradorite x2 and hematite x4 in captured titles
  pass the v3 solimet gate as clean - the stone list needs those two words
  (and the broader gem-variety tail) before this gate runs on gem-heavy
  storefronts at scale. flagged, not silently patched.

## implications

- new extension candidates from the storefront taxonomy: omamori (japanese
  protective amulet), numerology as a merchandised axis; both await owner
  authorization like every vocabulary change.
- projection unit for future storefront batteries should be collections +
  product titles, with collections weighted first (they are the brand's own
  taxonomy, not keyword luck).

## gate v4 correction (2026-12-24, owner "patch it")

the earlier note here claimed "Multi-Stone slips v3" and gift cards pass -
both were artifacts of this capture's projection script carrying an
incomplete copy of the gate. the real v3 list already contains bare
stone/stones/gem/gems and "gift card". the genuine gap was the
gem-variety tail only: labradorite x2, hematite x4 in these catalogs.
gate bumped to v4 (42 variety words), re-ran every corpus: exactly 3
titles flagged, all shopify brand catalogs; platform corpora unchanged.
