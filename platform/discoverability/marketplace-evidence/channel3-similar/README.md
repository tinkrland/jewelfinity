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


## battery 3 (run c3sim3-2026-10-25): quota is no constraint

owner 2026-10-25: "i have 20k ish free keys there". battery 3: same
53 seed terms, up to 15 seed products each (page-2 search fetch
where validation ran short), /v1/similar limit 30. 671 seeds x 30 =
20,775 neighbors scanned (was 7,387); total channel3 usage across
all three batteries ~1,180 calls. raw3/ + capture-manifest-3.jsonl;
builder dedupes raw3 > raw2 > raw per (term, product_id).

the lift statistics graduate from sketch to measurement (base
rates on 20,775 neighbors: gold .42, silver .26, stars .07,
statement .02). 407 pairs, 191 edges survive the declared gates.

findings at measurement grade:
- tarot_star -> celestial: 232 neighbors (67 title + 165 attribute),
  lift 5.39. and it is the whole tarot cluster now: moon 82,
  justice 80 (lift 1.99), strength 72, magician 64, tower 62,
  temperance 61, sun 56, death 55, devil 51, world 51, hermit 50 -
  tarot jewelry is VISUALLY STARRY, so a third-party vision model
  tags Stars on it; title channel independently confirms. the prior's
  tarot-celestial facet bridge, corroborated in product imagery
- the statement cluster emerges: art_deco -> special_occasion lift
  6.04, metal_copper 3.13, tarot_wheel_of_fortune 2.76,
  organic_modern 2.34, gothic 1.97, retro 1.96 - bold aesthetics
  are statement necklaces in the market (small counts, low base
  rate; noted, not over-claimed)
- era x metal holds at scale: ceremony_commitment -> gold 1.96,
  egyptian_revival -> gold 1.91, sign_leo -> gold 1.90; gothic ->
  silver 1.90, sign_libra -> silver 1.97, tarot_hanged_man ->
  silver 2.46
- georgian -> ceremony_commitment 76 title-channel (antique
  wedding) - the strongest pure-title edge in the family

fusion validation: tarot_star -> celestial 0.408 with prior +
232x similar; profile-003 surfaces the moon at rank 1 with THREE
families agreeing in one row (prior via silver's moon facet,
82x via celestial seeds, 142x via silver seeds).


## battery 4 (run c3sim4-2026-10-25): the astro-tarot question

owner: "fair, continue that w a new question then". question: does
third-party similarity recover the astro-tarot correspondences?
battery 4: 600 additional /v1/similar calls on unseen tarot seed
products (up to 45 seeds per card; the capture glob accidentally
matched page-2 search files, doubling the planned seed pools - more
data, same gates; -p2 filenames normalized in raw4). total channel3
usage ~2,120 of ~20k.

the answer lives in corpus-co-occurrence/README.md: GD table not
recovered (2/11 at scale), generic tarot->aquarius audience overlap
IS real (1.2x median, card-independent), cross-listing confound
rejected (0% themed), prior's restraint vindicated. the family
rebuild with raw4: 1,292 calls, 38,704 neighbors, 481 pairs, 262
edges; tarot_star->celestial at 1,106 neighbors.
