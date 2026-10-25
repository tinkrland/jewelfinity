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


## battery 2 (run c3sim2-2026-10-25): lean into the key

owner 2026-10-25: "feel free to lean into use of the key as much as
helps for build". 53 seed terms (prior 45 + 4 wear-contexts + 4
metals), search limit 30, 5 seeds per term, /v1/similar limit 30:
~320 more calls, all HTTP 200 (total channel3 usage ~450 of the
10k/day default quota). raw2/ + capture-manifest-2.jsonl.

two projection channels now (build-co-similar.py):
- title (governed phrase vocabulary)
- attribute: CURATED, DECLARED map grounded in observed value
  distributions (1760 products inventoried first): pattern Stars ->
  celestial; Sterling silver/Silver -> metal_silver; Gold ->
  metal_gold; necklace-design Statement -> special_occasion
  ('statement piece' is a governed phrase). deliberately unmapped:
  Geometric (conflates deco/modernist), Graphic/Characters (media
  brands), Hearts/Animal (no terms), gemstone-type (non-solimet).

the base-rate lesson (applied, not ignored): Gold sits on 40% of all
products, Sterling silver 28% - every term's neighbors carry them at
base rate. raw counts are popularity artifacts (the zodiac-menu
lesson in a new coat), so attribute pairs require lift >= 1.25
(declared): P(attr-term | these neighbors) / P(attr-term | all 7,387
neighbors). title pairs keep the count>=2 convention. 121 edges of
310 pairs survive.

what survives lift is REAL correspondence, not base rate:
- tarot_star -> celestial: lift 7.88, 112 neighbors - the star
  bridge corroborated at by far the highest elevation in the family
- victorian -> gold 2.02, georgian/edwardian -> gold 1.92/1.77:
  the antique eras are gold-dominant in actual product data
- gothic -> silver 1.71, the tarot cards cluster silver-dominant
  (hanged man 2.31, high priestess 1.64, justice 1.59...): the
  witchy aesthetic is silver in the market, era x metal and aesthetic
  x metal correspondences the physical-axes proposal wanted, now
  measured
- ceremony_commitment -> gold 1.92: wedding bands are gold

run dedupe: battery 2 supersedes battery 1 per (term, product_id).
seed validation recomputed deterministically from committed search
responses (title_match / attribute_match for metals / query_only).
