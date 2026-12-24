# prior art: qloo (taste ai), reviewed 2026-10-09

owner asked for inspiration from qloo.com (https://qloo.com, accessed
2026-10-09; docs.qloo.com; press: match group, michelin, gartner 2026
"set diamond" placement). this is conceptual prior art only - no code,
no data, no dependency. affinity-map stays authored, deterministic,
single-vertical.

## what qloo is

a commercial "cultural ai": a cross-domain cultural graph (600m+
entities, 30t+ co-occurrences, 14+ years of ontology maturation) with
a taste-intelligence layer on top. capabilities: entity enrichment,
taste intelligence, cross-domain recommendations "from one signal or
many", locality intelligence, agent grounding, on-device inference.

## where the spec and qloo agree (validation)

- "privacy as a system boundary, not a policy layer": inference from
  entities, relationships, context, with no identity graph, no direct
  identifiers, stateless per-request inference, anonymized learning.
  the spec's "profiles are derived, private, and invisible" plus the
  no-telemetry, no-cross-site rules are the same line drawn in the
  same place.
- "modeling both the intrinsic character of things and people's
  affinities between them" - this is object character records plus
  buyer affinity profiles, stated in their marketing language.
- explainability from structure: "every result can be explained: which
  entities, which attributes, which affinities" - the determinism
  block's philosophy, independently arrived at.
- their "taste context" surface ("select items to connect tastes to
  explore the cultural qualities of a combination and the additional
  affinities it points toward") is the latent blend, as a product.
  the corpus latent-position demo is the same interaction: pick a few
  seeds, see the predicted neighborhood.

## what to take from it (concepts only)

- "from one signal or many" is the right cold-start framing: the
  profile blend must degrade gracefully from a single follow (weight
  1.0, one direction) to a full seed set. it already does; say so in
  the spec's words, not qloo's.
- co-occurrence as the phase-two feature source: their 30t
  co-occurrences are the industrial-scale version of the spec's
  co-saves/co-follows signal layer. the authored structural prior is
  the cold-start stand-in for exactly what their corpus provides
  warm.
- neighborhood/similarity as the API surface: entity-to-entity
  similarity and "additional affinities it points toward" are the two
  read primitives the affinity table already exposes (neighbor lists,
  expected top-k). worth keeping the interface that shape.

## honest differences

- qloo is learned over a cross-domain corpus (music, film, dining,
  retail, travel); affinity-map is authored and deterministic, one
  vertical, no learned components, evidence-gated vocabulary.
- qloo's determinism claim is about explainable structured output over
  learned models; the engine here is deterministic end to end.
- scale: 600m entities vs 13 styles + 37 symbols + 4 contexts. the
  comparison is about the shape of the thinking, not the size.

## study pass 2026-10-09 (docs.qloo.com)

read their knowledge center: affinity, insights api, score methodology.

- their affinity score: 0 to +1, strength of relationship between
  inputs and outputs. same scale and same name as the engine's scores.
  theirs is "a sophisticated blend of ai models"; ours is authored and
  deterministic. the scale is the kinship, not the machinery.
- their insights api: "predictions draw on two things together: real
  behavioral signal, and a structured knowledge graph of entities, tags,
  and locations that gives that signal cultural context." that is the
  spec's two halves stated as one sentence - the structural prior and
  the engagement layer, each useless without the other.
- their output: "a ranked list of recommendations... ranked by
  affinity", from "a movie they liked, or a musician they follow" as
  input. same shape as the latent blend: a few follows in, a ranked
  affinity list out, cold-start included.
- their compliance framing: inferences from abstracted entity arrays,
  no pii, "compliant by design". the spec's privacy-as-architecture
  stance, again independently arrived at.
- what they do not have: authored, evidence-gated vocabulary, and a
  why-layer you can query per edge. their explainability is model
  output ("which entities, which attributes"), the provenance graph
  here is the actual computation, edge by edge. that is the honest
  difference worth keeping.

## hands-on recon, 2026-10-15 (recon only, no dependency)

owner supplied a hackathon-tier access key; the insights api was exercised
directly to see the mechanics: composed signals (interest entities + tags +
demographics + location) over a typed entity graph, results ranked by a
per-result affinity score, popularity as a prior, silent-ignore parameter
handling, and no "why" exposed anywhere. three lessons went into our
suggest() (2026-10-15, c2fca39): similarity is computed at query time from
composed signals rather than stored as edges; popularity belongs inside the
fusion; and the opacity is the gap to beat - our trails show the facets,
titles and collections behind every score. no qloo code, data or runtime
dependency entered the repo.
