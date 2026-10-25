# channel3 algorithmic-similarity capture (run c3sim-2026-10-25)

owner 2026-10-25: "idk if trychannel3.com api helps lmk" -> it does:
/v1/similar returns channel3's own closest-neighbor model over 100M+
deduped products, cross-retailer - a third-party, endorsement-free
similarity register we have never had a source for (qloo recon taught
the architecture; this is a native register in it).

capture: 45 seed-term searches (13 style + 12 sign + 21 tarot; metals
and elements are not seedable queries - they project as neighbors) +
86 /v1/similar calls on seed products, all under the default-plan
quota (10k/day). raw responses + sha256s in capture-manifest.json;
v3 solimet gate applies to titles in the family build.

headlines, in marketplace-evidence/../affinity-map/corpus-co-occurrence/
co-similar.jsonl (17 pairs over 860 neighbors scanned):
- tarot_star -> celestial (2): channel3's visual model independently
  bridges the star card to celestial jewelry - the exact bridge our
  prior holds strongest and aweinspired merchandises
- tarot_chariot -> sign_leo, tarot_strength -> sign_taurus,
  tarot_magician -> sign_aquarius, tarot_justice -> sign_libra:
  astro-tarot correspondences recovered from product images alone
- tarot_devil -> gothic (2): the gothic-tarot bridge corroborated
- georgian -> ceremony_commitment (8): antique-style wedding sets
- self-similarity (source term in its own neighbors): scorpio 13,
  celestial 9 - the model is consistent on our seeds

honest limits: 17 pairs is thin (neighbor titles are brand-catalog
language - same coverage wall the merchandising family hit); the
recovered pairs are correspondences, not noise, which is what makes
the family worth loading. structured_attributes (pattern, materials,
designs) are captured in the raw responses and remain an unmined
third-party taxonomy for future attribute-based projection that could
bypass the title wall entirely.
