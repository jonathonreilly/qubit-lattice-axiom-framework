# arXiv and AI mathematics scan — 2026-12-12

Research scan only. It grants no proof, audit, or route status. The dated prior scan `library/prior/arxiv-scan-2026-12-12.md` was absent. This report is pinned to checkout `87cc3af2edbfa5f1131134c9d3891e2de1817150`.

The arXiv `new` pages showed listings for Friday, 11 Dec 2026. Their new-submission sections contained 213 entries total: math-ph 14, hep-lat 4, hep-th 47, math.PR 17, math.AP 50, math.FA 22, math.SP 2, math.DG 24, math.OA 9, math.DS 12, math.CA 12. Cross-lists and replacements were excluded. See the [category listings](https://arxiv.org/list/math-ph/new), [hep-lat](https://arxiv.org/list/hep-lat/new), [hep-th](https://arxiv.org/list/hep-th/new), [math.PR](https://arxiv.org/list/math.PR/new), [math.AP](https://arxiv.org/list/math.AP/new), [math.FA](https://arxiv.org/list/math.FA/new), [math.SP](https://arxiv.org/list/math.SP/new), [math.DG](https://arxiv.org/list/math.DG/new), [math.OA](https://arxiv.org/list/math.OA/new), [math.DS](https://arxiv.org/list/math.DS/new), and [math.CA](https://arxiv.org/list/math.CA/new).

## Repo search

Terms searched: `Yang.Mills`, `Poincaré`, `log-Sobolev`, `Kotecky`, `cluster expansion`, `SU(2) Wilson`, `beta = 1`, then `cubic seed`, `full Kotecky`, `walk growth`, `uniform stage`, `scalar per-face`, `order-one neutral`, and `vacuum subtraction`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`; Markdown and TeX only, with the broad pass capped by `head` as requested.

- `pr/10134:.claude/science/physics-loops/ym4d-hard-route-20261030/parts/upper-chain.md:38–39` states that entropy and strong data processing give “no log-Sobolev with rare wells, and no gain at fixed data,” and that “the gap fails on metastable rough sets.” This is close prior work on spectral-gap/mixing methods and argues against repeating those approaches as if new.
- `pr/10134:.claude/science/physics-loops/ym4d-hard-route-20261030/parts/upper-chain.md:1321,1419` says log-Sobolev controls deep/far dependence only conditionally, while “a constant can be non-zero” in the inner/outer cross-ratio; it also states that log-Sobolev fails with rare wells. This directly narrows the kind of spatial-mixing result that would transfer.
- `pr/10134:.claude/science/physics-loops/ym4d-hard-route-20261030/parts/hard-core--independent.md:736` says the activity is “multiplied by L^4 per level” without analytic vacuum subtraction, causing the LF-count to diverge in the stated regime. This is close to cluster-expansion approaches, but it does not supply the live beta-one seed.

The broad pass also returned many lexical false positives outside YM4. The focused pass found no separate repository result that covers the live beta-one cubic-seed/full-KP target. The open-registry search found no matching owner row for that target; the Kotecký–Preiss conditional-law entries there concern a different statement.

## Open target and yardstick

`FINISH.md` currently records full rooted Kotecký–Preiss for bare Wilson SU(2) through `beta = 0.816009490`, uniformly on even rectangular four-tori with periods at least 26 and arbitrary plaquette signs. The current live gap remains a cubic seed or full KP at `beta = 1`; the order-one neutral sector still needs vacuum subtraction. The checked walk method retains centre parity and reaches `beta = 7/10`; its endpoint is limited by walk growth. Earlier unrestricted signed-walk, stage-uniform, and scalar-per-face attempts at `beta = 1` stopped at their stated obstructions. I treated those as prior results, not fresh work. Nothing in this scan changes the yardstick.

## Ranked shortlist

### 1. Absence of Phase Transitions in the Repulsive Blume–Emery–Griffiths Model on the Square and Honeycomb Lattices

Paulo C. Lima, [arXiv:2612.15911](https://arxiv.org/abs/2612.15911), submitted 9 Dec 2026; [HTML](https://arxiv.org/html/2612.15911v1).

The paper proves uniform exponential strong spatial mixing and analytic pressure using exact multicomponent partition-ratio recursions, a quadratic contraction in nonlinear potential coordinates, and self-avoiding-walk growth. A finite Bernstein-basis positivity certificate reduces the key continuum inequality to exact rational coefficient checks; the acknowledgments credit ChatGPT and Claude assistance.

This method addresses volume-uniform mixing and exact finite certificates, which are relevant to the live need for clustering and uniform local bounds. The substantial adaptation would be to replace the finite three-state spin recursion with gauge-invariant conditional data for SU(2) Wilson fields, retain Haar and loop constraints, and control the larger four-dimensional branching rate at order-one coupling. Its parameter region and model do not establish any Yang–Mills bound. **Confidence: low.**

Other papers inspected were not shortlisted. The scale-invariant Poincaré result on Sierpiński carpets uses multiscale minimizing flows for scalar graph energies, with no evident route to a Wilson gauge-field inequality. The Schrieffer–Wolff/quantum Peierls result concerns low-density fermions and approximate translation symmetry; it gives no spectral-gap estimate. These are methodically interesting but too far from this target for a candidate entry.

## Other channels

- Sussman–Alpoge repository commits after `3932084a9b82`: **none**; GitHub compare reports zero commits ahead of the current default branch ([compare](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/compare/3932084a9b82...main)).
- `alpo.ge` new files or releases: **none observed** on the current site ([alpo.ge](https://alpo.ge/)).
- `openai/math` preprints: **none in the last 24 hours**; its history page's latest addition is dated 4 Dec 2026 ([history](https://github.com/openai/math/blob/main/history.md)).
- GitHub repositories/releases from Alpoge, Sussman, `openai/math`, or `yang-mills-group`: **none found in the last 24 hours**. The targeted repository searches produced no qualifying new repository, and the checked repositories had no releases.
- AI-assisted arXiv papers outside the named categories: no additional qualifying paper identified in the last-day searches. The shortlisted Lima paper is itself AI-assisted and already appears in math-ph.

RESULT: 213 new primary-category submissions screened across math-ph, hep-lat, hep-th, math.PR, math.AP, math.FA, math.SP, math.DG, math.OA, math.DS, and math.CA; 1 shortlisted.
