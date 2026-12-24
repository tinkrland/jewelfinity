# personal-symbol register: birth flowers, birthstones, birth constellations, angel numbers

research run 2026-12-24 (querit qps-2026-12-24, channel3 c3ps-2026-12-24).
owner question: birth flowers / birth stones / birth constellation jewelry
people often wear? angel numbers (444 555 777, 11:11 etc.).

## the four systems

### birth flowers (12 months, primary + second, meanings)
chart follows the old farmer's almanac for flowers and meanings (the two
almanacs agree on all 12 primaries; second flowers vary by source, so the
primary is the safe choice for gifts or tattoos):

january carnation / snowdrop - love, fascination, hope
february violet / primrose - modesty, loyalty, youthfulness
march daffodil / jonquil - new beginnings, rebirth, prosperity
april daisy / sweet pea - innocence, purity, gratitude
may lily of the valley / hawthorn - happiness, sweetness, hope
june rose / honeysuckle - love, passion, affection
july larkspur / water lily - positivity, lightness, purity
august gladiolus / poppy - strength, remembrance, peace
september aster / morning glory - patience, love, affection
october marigold / cosmos - creativity, passion, joy
november chrysanthemum (peony on some lists) - friendship, loyalty, honesty
december narcissus (paperwhite) / holly - rebirth, hope, protection

origins: roman birthday celebrations, meanings codified by victorian
floriography. color still changes meaning within a flower.

### birthstones (modern vs traditional)
modern list set in 1912 by the national association of jewelers; the
traditional list descends from polish custom (16th-18th c.). the modern
list favored transparent gems so mother's rings could be built cleanly;
both lists stay in circulation and shoppers mix them freely (igs).

modern: jan garnet, feb amethyst, mar aquamarine, apr diamond, may emerald,
jun pearl, jul ruby, aug peridot, sep sapphire, oct tourmaline,
nov golden topaz, dec blue zircon
traditional: jan garnet, feb amethyst, mar bloodstone, apr diamond,
may emerald, jun pearl, jul ruby, aug sardonyx, sep sapphire, oct opal,
nov citrine/topaz, dec turquoise/lapis
recent additions (spinel, citrine, tanzanite) keep the chart moving.
symbolism is per stone (garnet protection/vitality, amethyst spirituality,
aquamarine seafaring/marital happiness, diamond eternal love, emerald
intelligence, ruby strength, peridot... sapphire fidelity, etc.).

### birth constellations
the twelve zodiac signs are the birth-constellation family and are already
governed vocabulary (sign_*). the distinct product form is the engraved
star-map / constellation-line piece ("when stars align", engraved
constellation necklaces) - it carries the sign semantically without ever
naming it, so title-keyword corpora under-count it.

### angel numbers
repeating numbers treated as messages (numerology, "the vibration of
numbers"): 111, 222, 333, 444, 555, 666, 777, 888, 999, 1111, plus clock
times 11:11 and 1:11. 11:11 is the most popular (the wish ritual). elle's
resident astrologer ties them to astrology - 444 to cancer (fourth sign).
numbers can also be personal (a specific number "chosen" for you, e.g.
906), which is why custom-number pieces exist alongside the canonical set.

## demand evidence

- market: customized jewelry usd 42.25b (2026) -> usd 104.89b (2032),
  16% cagr; personalization named as a primary growth driver
  (researchandmarkets via accio, 2026-12).
- zodiac: cnn (2026-03-20) - van cleef & arpels relaunching zodiaque at a
  more accessible entry (~$2,740); mytheresa reports astrological, zodiac
  and celestial pieces among its strongest-performing fine jewelry, with
  fine jewelry growing at triple-digit rates; 886 by royal mint's zodiac
  line became its #2 bestseller; goossens' astro collection ranks top five
  across europe and asia; tiktok #witchtok has 6m+ videos. milamore: not
  all twelve signs sell equally - pisces, virgo, gemini, libra, scorpio
  clients most inclined (consistent with our marketplace prevalence where
  virgo/libra/scorpio top the sign counts).
- birth flower: birth-flower name necklaces already move on amazon
  (~$12.22, 221 units/month for one listing) and alibaba b2b birth-flower
  pendants show ~1,059 orders.
- angel numbers: amazon/desertcart carry 111-444 pendant lines; 777 has
  its own niche product write-ups; carter eve and venice of east run
  trend pieces on them.
- product-graph presence (channel3, 6 queries x 30 results): every family
  fully stocked - birth flower 30/30, birthstone 30/30, constellation
  30/30, zodiac 30/30, angel number 30/30, and even the 4-digit "1111
  necklace" query returns dedicated products ("synchronistic 1111
  necklace", "the 1111 necklace").

## implications for the affinity-map (owner-gated)

- solimet compatibility: birth flower, constellation and angel number are
  metal-engravable and solimet-native. birthstone is stone-based - the
  only one of the four outside the stone-free facet vocabulary; the
  solimet bridge is birthstone-color enamel or stone-free birth-month
  charm forms.
- vocabulary: zodiac signs already exist (sign_*). birth flowers, angel
  numbers and constellation-line engraving are NEW axes = extension
  candidates pending explicit owner authorization (standing rule).
- design warning: birth month -> flower/stone and birth date -> sign are
  FACT pairings (deterministic calendar), not learned affinities. they
  belong in the engine as attribute assignments, not as similarity edges.
  only cross-family taste questions are affinity questions (e.g. does the
  angel-number register skew celestial, does the birth-flower register
  skew floral/victorian).
- testable next: angel-number terms vs celestial/gothic neighbors;
  birth-flower register vs the floral facet (georgian carries floral
  0.4); constellation-engraving products vs sign terms.

## provenance and limits

- querit run qps-2026-12-24: 10 queries, raw json + sha256 per query in
  capture-manifest.json (5 results each).
- channel3 run c3ps-2026-12-24: 6 searches x 30, manifest with sha256 in
  ../channel3-personal-symbols/.
- limits: market figures are vendor-reported; querit depth is 5 results
  per query; some cited pages 404 on first url form (cnn, accio zodiac,
  carter eve) and were re-read via corrected urls where available.
- sources: evryjewels birth-flower chart (old farmer's/farmers' almanac
  attribution), igs birthstone chart, elle angel numbers, cnn gen-z
  astrology jewelry, accio personalised jewellery (researchandmarkets
  figures), ajluxe birth-flower guide, rapaport birthstone piece.
