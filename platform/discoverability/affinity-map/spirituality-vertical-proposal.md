# proposal: the spirituality vertical - mythic, amuletic, botanical (draft, not applied)

source: owner direction 2026-12-24: "consider one vertical for spirituality
or spiritual stuff which then connects to mythology (greek roman norse
etc.) based, some are like yk leaves or plants people hold of importance
like flowers".

status: APPLIED 2026-12-24 (owner authorization: "authorized, yes").
scope applied: offerings/styles/spirituality-vocabulary.jsonl v0.1.0 (26
terms: 10 deities, 9 amulets, 7 plants, every record citation-backed from
runs qsv-2026-12-24 / c3sv2-2026-12-24); config v0.3.0 (fourth input +
features/axes facet crosswalk); prior rebuilt (87 terms, 380 checks pass,
existing pairwise scores invariant); suggest() gains --axis seeding (the
disparate-yet-affine surface). evidence: 22 channel3 presence queries all
30/30 stocked; the feminine-cluster probe (venus seed neighborhood carries
medusa x2, gorgon, rose, moon - weak but real market corroboration).
original draft follows, unedited except this header.
terms authored. evidence captured under
marketplace-evidence/channel3-spirituality-vertical/ (run c3sv-2026-12-24).

## the thesis

one vertical, three arms, one bridge.

1. mythic / deity - greek (medusa, athena, aphrodite, artemis, apollo,
   poseidon, persephone), roman equivalents (venus, minerva, diana),
   norse (mjolnir, valknut, yggdrasil, freyja, ravens), egyptian (ankh,
   eye of horus, scarab, isis).
2. amuletic / protective - evil eye (nazar), hamsa, triquetra, scarab,
   valknut-as-protection. these are apotropaic: "keeps harm away" is a
   different semantic from "depicts a deity", and the split should be
   explicit.
3. botanical / sacred plants - laurel (apollo, victory), olive (athena,
   peace), oak (zeus, strength), lotus (egypt, purity), rose (aphrodite,
   venus), clover (fortune), plus the twelve birth flowers (calendar
   facts: attributes, never affinity edges).

the bridge: the classical correspondence chain the vocabulary already
half-encodes. deity -> planet -> metal -> sign -> plant -> day. gold=sun
is already a facet on metal_gold; signs already carry rulers; elements
already carry metals. the vertical extends the SAME chain to deities and
plants. it does not invent a new semantic system, it completes an
existing one.

## why a separate vertical, not just more symbol terms

- it is a distinct semantic layer: personal/cultural meaning, not style.
  same ruling as the personal-symbol register in pending-extensions.md -
  do not flatten identity symbolism into style facets.
- the product graph confirms it is an island, measured: five mythic seeds
  (medusa, evil eye, mjolnir, lotus, athena) and their /v1/similar
  neighborhoods produced ONE vocabulary-term hit across 100 neighbors.
  the register is unreachable from the current vocabulary. that is the
  gap, quantified.

## market evidence (run c3sv-2026-12-24)

- 14 presence queries, 30/30 fully stocked each: medusa, goddess, athena,
  mjolnir, ankh, eye of horus, evil eye, hamsa, valknut, laurel, lotus,
  rose, olive leaf, four-leaf clover.
- brand ecosystems already specialize here: awe inspired spans
  goddess/athena/mjolnir (5 of 30 mjolnir results); karma and luck
  (horus, lotus); tohum (horus, evil eye); sofia zakia (medusa); hermina
  athens (athena); jennifer meyer (hamsa); spero london (ankh, clover).
- the brand-side merchandising capture (2026-10-14) already measured the
  same vertical from the other direction: awe inspired runs goddesses 57,
  medusa 35, tarot 20, snake 17, triple moon 15 products, and its
  67-product goddess x celestial overlap is the strongest brand-asserted
  bridge the current vocabulary cannot express.
- the attribute channel already sees the classical links: athena products
  carry pattern Leaves (the olive), medusa carries Animal (the serpents),
  lotus is Floral 17/30, olive leaf is Leaves 17/30, mjolnir even lands
  on channel3's "everlasting knot" attribute (knotwork vocabulary).
- the 2026-12-24 research ties in: the birth-flower register IS sacred-
  plant symbolism with a calendar; angel numbers are the number-mystic
  arm's modern form; the cnn zodiac-revival evidence shows the market
  appetite for meaning-carrying jewelry generally.

## the correspondence chain, worked (the bridge and the discipline)

chain: deity -> planet -> metal -> sign -> plant -> day.

- venus / aphrodite -> venus -> copper -> taurus + libra -> rose -> friday
- apollo -> sun -> gold -> leo -> laurel
- artemis / diana -> moon -> silver -> cancer
- norse day-mapping (a real bridge into the day/planet layer): thor ->
  jupiter -> thursday, odin -> mercury -> wednesday, freyja -> venus ->
  friday.

discipline: every chain link needs a reviewed citation before it becomes
a facet (standing evidence rule: no vocabulary change without a reviewed
citation, owner authorization required). the chain is the reason the
vertical connects to the existing vocabulary instead of floating free -
and the reason it can be verified against the market rather than asserted.

## solimet fit

mythic, amuletic and botanical forms are all metal-engravable:
solimet-native, no stone dependence. (birthstone stays the outlier in the
personal-symbol register; the solimet-compatible form there is birth-
month/enamel, not gemstone facets.)

## proposed facet shape (not authored)

- class: deity | amulet | plant
- pantheon: greek | roman | norse | egyptian | none
- attributes: animal, plant, planet, metal, element (reuse existing facet
  names where they already exist; add none)
- apotropaic: true | false
- correspondence_chain: [planet, metal, sign, plant, day], each link
  citation-gated

## evidence plan, if authorized

1. channel3 battery per arm: the 14 presence queries are done; extend to
   the full pantheon lists, then measure similarity neighborhoods against
   the existing families (does medusa bridge gothic? does laurel bridge
   apollo-adjacent celestial? measure, do not assume).
2. merchandising: awe inspired's goddess/viking collections are already
   captured; extend to karma and luck and tohum storefronts.
3. vocabulary authoring: owner-reviewed citation pass on the chain, then
   terms + facets, then prior rebuild, then family rebuild, then suggest
   validation. nothing before the citation pass.

## what this is not

- not a religion classification. it is protection/meaning symbolism, not
  belief.
- not style facets. distinct semantic layer, same ruling as the
  personal-symbol register.
- not authored yet. awaiting explicit owner authorization.

## provenance

- run c3sv-2026-12-24: 14 searches + 5 similar calls; raw json + sha256
  in capture-manifest.json / capture-manifest-similar.json.
- merchandising structure capture 2026-10-14 and personal-symbol
  research 2026-12-24: already committed, linked above.
