#!/usr/bin/env node
// suggest(): the consumer-side surface, built qloo-style, 2026-10-15.
//
// what we copied from how qloo works: similarity is COMPUTED AT QUERY
// TIME from composed signals - it is not a stored edge. signals (seed
// terms, profile seeds) are fused across evidence families, each
// normalized 0-1, weighted, with popularity as a PRIOR inside the fusion
// (never a filter). what we refuse to copy: opacity. every ranked row
// carries its provenance trail - which families contributed, with what
// values, and the why (shared facets, exemplar titles, collections).
//
// families read (all committed, deterministic artifacts):
//   prior      affinity-table.json neighbors (structural, facet-based)
//   seller     corpus-co-occurrence/co-occurrence.jsonl, menu-filtered:
//              sign<->sign pairs are excluded everywhere (listing-format
//              artifact, not buyer affinity - see that README)
//   merch       corpus-co-occurrence/collection-overlaps.jsonl, mapped
//              cross-term pairs only (curated collection map, declared)
//   curator     corpus-co-occurrence/co-curation.jsonl (empty today,
//              contributes zero until storefront captures exist)
//   popularity suggest/prevalence.jsonl (sqrt-damped)
//
// weights are DECLARED priors, not learned - there is no click data to
// learn from. change them in one place, below, and say why in the README.
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const AM = join(HERE, "..");

// 2026-10-25 rebalance: channel3's algorithmic family (CO_SIMILAR_WITH)
// enters at 0.175 - third-party, cross-retailer, opaque model, so it
// corroborates BELOW the prior but ABOVE seller/merch. prior stays the
// spine. declared priors, not learned - change here, note in README.
const WEIGHTS = {
  prior: 0.50,      // the governed structural prior stays the spine
  seller: 0.15,     // marketplace co-titling, menu-filtered
  merch: 0.10,      // brand merchandising acts
  similar: 0.175,   // channel3 /v1/similar (run c3sim-2026-10-25)
  curator: 0.025,   // shopmy curator co-endorsement (empty today)
  popularity: 0.05  // qloo lesson: popularity as prior, sqrt-damped
};

const readJsonl = (p) => readFileSync(p, "utf8").split("\n").filter(Boolean).map(JSON.parse);
const table = JSON.parse(readFileSync(join(AM, "affinity-table.json"), "utf8"));
const seller = readJsonl(join(AM, "corpus-co-occurrence", "co-occurrence.jsonl"));
const merch = readJsonl(join(AM, "corpus-co-occurrence", "collection-overlaps.jsonl"));
const curator = readJsonl(join(AM, "corpus-co-occurrence", "co-curation.jsonl"));
const similar = readJsonl(join(AM, "corpus-co-occurrence", "co-similar.jsonl"));
const prevalence = Object.fromEntries(
  readJsonl(join(HERE, "prevalence.jsonl")).map(r => [r.term, r.title_count]));

const NAMES = Object.fromEntries(table.terms.map(t => [t.term, t.name]));
// axis index (2026-12-24): latent cross-cutting facets (femininity,
// protection, ...) -> [{term, raw, klass, vocabulary}]. axis seeding is
// the disparate-yet-affine surface: one latent theme, every motif that
// carries it, regardless of class (deity / amulet / plant / style / symbol).
const AXES = {};
for (const t of table.terms) {
  for (const [f, info] of Object.entries(t.facets || {})) {
    (AXES[f] ||= []).push({ term: t.term, raw: info.raw, klass: info.class, vocabulary: t.vocabulary });
  }
}
// verticals (owner 2026-12-24: "axes separation is important to not dilute
// it down. spirituality is another vertical"). an axis belongs to the
// vertical whose terms carry it; an axis spanning verticals is a dilution
// bug, not a feature, and is refused. --vertical scopes the surface only -
// cross-vertical evidence (prior, families) is never cut.
const VERTICAL_OF = { "style-vocabulary": "style", "symbol": "symbol",
  "wear-context": "wear-context", "spirituality": "spirituality" };
const axisVertical = (ax) => {
  const verts = new Set((AXES[ax] || []).map(h => VERTICAL_OF[h.vocabulary] || h.vocabulary));
  if (verts.size > 1) throw new Error(`axis '${ax}' spans verticals (${[...verts].join(", ")}) - dilution guard`);
  return [...verts][0] || null;
};
const TERM_VERTICAL = Object.fromEntries(
  table.terms.map(t => [t.term, VERTICAL_OF[t.vocabulary] || t.vocabulary]));
const norm = (v, max) => max > 0 ? Math.min(1, v / max) : 0;
const MAX = {
  seller: Math.max(...seller.map(r => r.count), 1),
  merch: Math.max(...merch.map(r => r.shared_products), 1),
  curator: Math.max(...curator.map(r => r.shared_count || 0), 1),
  similar: Math.max(...similar.map(r => r.count), 1),
  prev: Math.max(...Object.values(prevalence), 1)
};
const isSign = (t) => t.startsWith("sign_");
const menuPair = (a, b) => isSign(a) && isSign(b);

// index families by unordered pair key
const pairIndex = (rows, val, filt) => {
  const m = new Map();
  for (const r of rows) {
    const [a, b] = [r.term_a, r.term_b].filter(Boolean);
    if (filt && !filt(r, a, b)) continue;
    const k = [a, b].sort().join("|");
    if (!m.has(k)) m.set(k, { rows: [] });
    m.get(k).rows.push(r);
  }
  return m;
};
const SELLER = pairIndex(seller, null, (r, a, b) => !menuPair(a, b));
const MERCH = pairIndex(merch, null, (r, a, b) => a && b && a !== b);
const CURATOR = pairIndex(curator, null, (r, a, b) => a && b);
const SIMILAR = pairIndex(similar, null, (r, a, b) => a && b);

const PRIOR = new Map(); // neighbor -> [{from, score, shared}]
for (const t of table.terms)
  for (const n of t.neighbors || [])
    (PRIOR.get(n.term) || PRIOR.set(n.term, []).get(n.term))
      .push({ from: t.term, score: n.score, shared: n.shared_facets || [] });

function evidence(seeds, candidate) {
  const priorHits = seeds.flatMap(s => (PRIOR.get(candidate) || [])
    .filter(h => h.from === s));
  // additive composition, like every other family: more supporting
  // seeds = more evidence, capped at 1. qloo composes signals; so do we.
  const prior = Math.min(1, priorHits.reduce((a, h) => a + h.score, 0));

  let sellerV = 0, sellerWhy = [];
  for (const s of seeds) {
    const hit = SELLER.get([s, candidate].sort().join("|"));
    if (hit) {
      const r = hit.rows[0];
      sellerV += norm(r.count, MAX.seller);
      sellerWhy.push(`${r.count}x co-titled, ${r.exemplars[0]}`);
    }
  }
  let merchV = 0, merchWhy = [];
  for (const s of seeds) {
    const hit = MERCH.get([s, candidate].sort().join("|"));
    if (hit) {
      const r = hit.rows[0];
      merchV += norm(r.shared_products, MAX.merch);
      merchWhy.push(`${r.brand} merchandises ${r.shared_products} products across ${r.collection_a} x ${r.collection_b}`);
    }
  }
  let curatorV = 0, curatorWhy = [];
  for (const s of seeds) {
    const hit = CURATOR.get([s, candidate].sort().join("|"));
    if (hit) {
      const r = hit.rows[0];
      curatorV += norm(r.shared_count, MAX.curator);
      curatorWhy.push(`${r.shared_count} shared curators`);
    }
  }
  let similarV = 0, similarWhy = [];
  for (const s2 of seeds) {
    const hit = SIMILAR.get([s2, candidate].sort().join("|"));
    if (hit) {
      const r = hit.rows[0];
      similarV += norm(r.count, MAX.similar);
      similarWhy.push(`channel3 deems ${r.count}x similar (${r.exemplars[0]})`);
    }
  }
  const pop = Math.sqrt(norm(prevalence[candidate] || 0, MAX.prev));
  return { prior, seller: Math.min(1, sellerV), merch: Math.min(1, merchV),
           similar: Math.min(1, similarV),
           curator: Math.min(1, curatorV), popularity: pop,
           priorHits, sellerWhy, merchWhy, similarWhy, curatorWhy };
}

function suggest(seeds, topN = 10) {
  const bad = seeds.filter(s => !NAMES[s]);
  if (bad.length) throw new Error(`unknown terms: ${bad.join(", ")}`);
  const all = table.terms.map(t => t.term).filter(t => !seeds.includes(t));
  const scored = all.map(cand => {
    const e = evidence(seeds, cand);
    const score = Object.entries(WEIGHTS)
      .reduce((a, [k, w]) => a + w * e[k], 0);
    const why = [];
    if (e.priorHits.length) {
      const h = e.priorHits.sort((x, y) => y.score - x.score)[0];
      const top = h.shared.slice(0, 2).map(f => f.facet).join(", ");
      why.push(`prior ${h.score.toFixed(3)} via ${h.from}${top ? ` (${top})` : ""}`);
    }
    why.push(...e.sellerWhy.map(s => `seller: ${s}`));
    why.push(...e.merchWhy.map(s => `merch: ${s}`));
    why.push(...e.similarWhy.map(s => `similar: ${s}`));
    why.push(...e.curatorWhy.map(s => `curator: ${s}`));
    why.push(`popularity ${e.popularity.toFixed(2)} (${prevalence[cand] || 0} titles)`);
    return { term: cand, name: NAMES[cand], score, evidence: e, why };
  });
  return scored.sort((a, b) => b.score - a.score).slice(0, topN);
}

// cli
const argv = process.argv.slice(2);
const seeds = [];
const axisArgs = [];
let profile = null, topN = 10, asJson = false, verticalArg = null;
for (let i = 0; i < argv.length; i++) {
  if (argv[i] === "--seed") seeds.push(argv[++i]);
  else if (argv[i] === "--profile") profile = argv[++i];
  else if (argv[i] === "--top") topN = +argv[++i];
  else if (argv[i] === "--json") asJson = true;
  else if (argv[i] === "--vertical") verticalArg = argv[++i];
  else if (argv[i] === "--axis") axisArgs.push(argv[++i]);
}
if (profile) {
  const path = profile.match(/^\//) ? profile : join(AM, "corpus", "profiles", profile.endsWith(".json") ? profile : `${profile}.json`);
  const p = JSON.parse(readFileSync(path, "utf8"));
  if (p.seeded_affinities) seeds.push(...Object.keys(p.seeded_affinities)); // weights refine later, README
  else if (p.seeds) seeds.push(...p.seeds);
  else throw new Error(`no seeds found in ${path}`);
}
// ---- axis mode: one latent theme -> every motif carrying it.
// not fused with term families: an axis is not a term and families are
// term-keyed. the declared axis weight IS the ranking (deterministic).
// multiple axes = ONE joint ranking (the plane, not a list): a motif
// carrying both sides scores on both. additive, capped at 1, like every
// other family. owner 2026-12-24: femininity splits into softness and
// rage sides, motherhood on its own axis - joints make that queryable.
if (axisArgs.length > 1) {
  const jv = new Set(axisArgs.map(axisVertical));
  if (jv.size > 1) { console.error(`joint axes span verticals (${[...jv].join(", ")}) - refused: one vertical per joint query`); process.exit(1); }
  const pool = new Map();
  for (const ax of axisArgs)
    for (const h of (AXES[ax] || []))
      (pool.get(h.term) || pool.set(h.term, { term: h.term, klass: h.klass, vocabulary: h.vocabulary, parts: {} }).get(h.term))
        .parts[ax] = h.raw;
  const joint = [...pool.values()].map(r => ({
    ...r,
    score: Object.values(r.parts).reduce((a, v) => a + v, 0) / axisArgs.length
  })).sort((a, b) => b.score - a.score || a.term.localeCompare(b.term));
  const top = joint.slice(0, topN);
  if (asJson) console.log(JSON.stringify({ axes: axisArgs, terms: top }, null, 1));
  else {
    console.log(`suggest() joint axes [${axisArgs.join(" + ")}] - ${joint.length} terms carry at least one`);
    top.forEach((h, i) => {
      console.log(`\n${i + 1}. ${NAMES[h.term] || h.term}  —  ${h.score.toFixed(3)}`);
      console.log(`     · ${Object.entries(h.parts).map(([a, v]) => `${a} ${v.toFixed(2)}`).join(" · ")} · ${h.vocabulary}`);
    });
  }
  process.exit(0);
}
if (axisArgs.length) {
  for (const ax of axisArgs) {
    const hits = (AXES[ax] || []).slice()
      .sort((a, b) => b.raw - a.raw || a.term.localeCompare(b.term));
    if (!hits.length) { console.error(`no terms carry axis '${ax}'`); process.exitCode = 1; continue; }
    const top = hits.slice(0, topN);
    if (asJson) console.log(JSON.stringify({ axis: ax, terms: top }, null, 1));
    else {
      console.log(`suggest() axis [${ax}] (vertical: ${axisVertical(ax)}) - ${hits.length} terms carry it (declared axis facet, raw weight)`);
      top.forEach((h, i) => {
        console.log(`\n${i + 1}. ${NAMES[h.term] || h.term}  —  ${h.raw.toFixed(3)}`);
        console.log(`     · axis ${ax} ${h.raw.toFixed(2)} (${h.klass}) · ${h.vocabulary}`);
      });
    }
  }
  process.exit(process.exitCode || 0);
}
if (!seeds.length) { console.error("usage: suggest.mjs --seed celestial | --axis femininity [--profile p-003] [--top 10] [--json]"); process.exit(1); }

let results = suggest(seeds, topN);
// --vertical scopes the SURFACE (which vertical's terms may appear);
// evidence still flows across verticals - the prior and families are
// never cut by this flag (owner 2026-12-24).
if (verticalArg) results = results.filter(r => TERM_VERTICAL[r.term] === verticalArg);
if (asJson) console.log(JSON.stringify({ seeds, weights: WEIGHTS, results }, null, 1));
else {
  console.log(`suggest() for [${seeds.join(", ")}]  (weights: ${JSON.stringify(WEIGHTS)})`);
  results.forEach((r, i) => {
    console.log(`\n${i + 1}. ${r.name}  —  ${r.score.toFixed(3)}`);
    r.why.forEach(w => console.log(`     · ${w}`));
  });
}
