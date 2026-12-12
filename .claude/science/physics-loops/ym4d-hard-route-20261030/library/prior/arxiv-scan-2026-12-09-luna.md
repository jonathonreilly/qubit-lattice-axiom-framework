## Repo search

Searched terms: Kotecky.?Preiss|cubic seed|intermediate coupling|Poincare|spectral gap|log.?Sobolev|neutral glueball|vacuum subtraction, followed by targeted hard-core polymer expansion|Sussman.?Alpoge|Kotecky.?Preiss; also checked the lane's open registry for cubic seed|Kotecky|beta.?=.?1|neutral glueball|vacuum subtraction|intermediate coupling|spectral gap.

Refs: origin/main, pr/10114, pr/10133, pr/10134, pr/10141 (primary repository queries). The exact target-specific queries returned no method addressing the cubic seed or full KP at beta 1. The one close hit is origin/main:research/mass-gap/library/gap-sc-box.md: its source note identifies Sussman–Alpoge's finite-polymer KP theorem as a general convergence tool, while saying its activity estimate is a separate task and no target box activity estimate is supplied. It rebuilds the Dobrushin/KP zero-free criterion for a hard-core gas; this supplies the abstract cluster step, not an SU(2) intermediate-coupling bound. The record also credits the earlier lane plan for time-circle versus cover comparison. No target result is inferred from this method hit.

The lane's open-registry search found only adjacent owners: TP1-AG for a coarse covariance input and TWO-PER for a neutral-purity input. Neither owns this cubic-seed/full-KP target. This scan therefore has no conflicting target owner.

# Daily arXiv scan — 2026-12-09

## Prior-work boundary

The local yardstick is the current rooted-KP endpoint beta = 0.816009490 on even rectangular tori of periods at least 26. The target is still the cubic seed or full KP for 4D SU(2) Wilson at beta = 1, plus the order-one neutral sector with vacuum subtraction. Earlier route constraints already recorded in this lane: the two-colour non-backtracking walk method has a 7/10 certificate and a stated 4/5 ceiling; the unrestricted first-harmonic walk growth rate is 5 and blocks its beta-1 series; scalar per-face or uniform first-stage bounds have not supplied the needed beta-1 activity control. The neutral-sector note warns that wall stiffness alone does not control excited singlets. These are prior results, not re-run here.

The Sussman–Alpoge index and cited outline ranges 1150–1373 give a general finite-polymer connected expansion and rooted-tree KP bound. The outline explicitly separates that combinatorial theorem from the analytic task of proving its activity majorant. This reinforces the repository search disposition: today’s candidates would need to provide the missing gauge-theory activity or neutral-sector bridge to close the target.

## Scan window and method

Window: 2026-12-08 10:43 UTC to 2026-12-09 10:43 UTC. Screened the new primary submissions (excluding cross-lists and replacements) in math-ph, hep-lat, hep-th, math.PR, math.AP, math.FA, math.SP, math.DG, math.OA, math.DS, and math.CA: 195 unique listings. Also checked five AI/Lean-flagged primary papers surfaced outside those categories; overlaps with the listed categories were not counted twice. Titles and abstracts were skimmed; HTML was opened for the most plausible transfers. AI/Lean mentions were treated as search flags, not evidence that the method transfers.

No promising new method for a gauge-invariant spectral gap, uniform-volume mixing, multiscale two-sided RG control, or beta-1 SU(2) cluster activity was found in the core category set. Two methods below have limited, conditional value as proof-pattern prompts.

## Shortlist (ranked)

1. **Yan Ru Pei, [“Mixing-rate and thermal exponents for planar random-cluster models”](https://arxiv.org/abs/2612.12312), arXiv:2612.12312.** The paper combines a loop-parity estimate on a random domain enclosed by a large interface with boundary-condition comparison to deterministic boxes, obtaining a uniform inner-scale mixing exponent for critical planar FK models with q in (1,4). **Possible connection:** its parity-sensitive domain comparison is conceptually near the lane’s use of centre parity, and its scale-uniform mixing estimate is the kind of ingredient sought for clustering along scales. **Required adaptation:** derive an analogue for nonabelian 4D SU(2) Wilson measure at intermediate coupling, including uniform volume control; planar FK duality/nesting and the paper’s critical-model hypotheses do not furnish that bridge. **Confidence: low.**

2. **Gabriel Najmias and Prasad Tetali, [“Mixing Time of a Random Transpositions Chain on Dyck Paths”](https://arxiv.org/abs/2612.13484), arXiv:2612.13484.** A reveal-from-both-ends argument bounds the remaining entropy after exposed path segments, then controls the middle segment; a warm-start bound and spectral-gap estimate yield mixing. **Possible connection:** the entropy-plus-gap proof architecture could inform a gauge-invariant Poincaré or entropy argument. **Required adaptation:** replace the finite Dyck-path chain and legal-transposition geometry with Wilson gauge configurations, construct an appropriate conditional entropy decomposition, and prove a volume-uniform gap at the relevant coupling. It supplies no estimate for that measure. **Confidence: low.**

The other AI/Lean-flagged extras outside the selected category set were combinatorial or geometric (including Lean formalizations and a black-hole gluing construction); their methods showed no closer bridge to the open gauge-theory inputs.

## Other channels

- ethanwsussman/Yang--Mills-LLM-experiment: none since commit 3932084a9b82.
- openai/math preprints: none new in the 24-hour window; the latest visible repository update was earlier. No GitHub releases were listed.
- alpo.ge: none new in the 24-hour window; the page’s listed most recent paper was unchanged. No new release found.
- GitHub repositories/releases for Alpoge, Sussman, openai/math, and yang-mills-group: none surfaced as new within the window. The local gh search could not reach GitHub’s API, so this channel was checked with the connected GitHub search and public repository pages instead. Release pages for openai/math and yang-mills-group/YM show no releases.

## Disposition

No paper supplies the missing beta-1 Wilson activity estimate, cubic seed, or neutral vacuum-subtracted bound. The two low-confidence entries are possible methodological prompts only. This is research triage, not an audit or a change in scientific status. Any computation used in a proof would still need exact checking by the Lean kernel with its trusted base stated; Monte Carlo or unchecked floating point cannot discharge a proof step.

RESULT: 200 papers screened (195 scoped primary submissions plus 5 AI/Lean-flagged primary extras); 2 shortlisted.
