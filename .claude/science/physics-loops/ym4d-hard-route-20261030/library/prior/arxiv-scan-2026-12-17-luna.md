# ArXiv scan — 2026-12-17 (incremental)

## Repo search

Terms searched: `cubic seed`, `full rooted Kotecky`, `Kotecky-Preiss`, `two-colour link integration`, `non-backtracking walks`, `walk growth`, `beta-one seed`, `neutral glueball`, `order-one neutral`, and `Yang-Mills Ward identity`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141`, in Markdown and TeX files.

- `origin/main:research/mass-gap/library/gap-sc-box.md:20–38` proves a zero-free partition-function and free-energy bound for SU(2) on a three-dimensional box with periodic time, at `|β| ≤ 1/12800`. It notes a general KP theorem but treats strong coupling and a different geometry; it is far from the four-dimensional β=1 target.
- `pr/10141:research/ym4d/library/tp1.md:152–158` gives the TP1-AG conditional route for a positive stopped law with Gaussian free covariance. Its conditional logarithmic Sobolev step still needs derivative/Hessian bounds on the non-Gaussian conditional exponent (or a uniform KP input). This is a distinct soft-kernel RG route, not a bound for the bare Wilson measure at β=1.
- `pr/10133:research/ym4d/APPROACH_REGISTRY.md:228` records conditional reflection positivity/Balaban/crossover work and a one-link Dobrushin uniqueness result for SU(2) only at β<1/9; the crossover remains open. This is also far from a β=1 result.

No direct proof or method for the cubic seed or full rooted KP bound at β=1 appeared in this repository search. The local `library/open-registry.md` has no owner row for either target.

## ArXiv results

The category “new” pages still show the Thursday, 17 December batch already catalogued in the 12/16 scan: 263 entries across the eleven requested categories, plus one AI-related cross-list, for 264 unique entries. No later batch appeared. The previous report’s two shortlisted methods remain the prior scan’s entries; this incremental scan adds no shortlist. See [the 12/16 scan](arxiv-scan-2026-12-16-luna.md).

Two AI disclosures in that batch were not named in the prior written summary. I checked their abstracts and HTML; neither offers a plausible method for the open YM estimates.

1. **Michael A. Dritschel, Michael T. Jury, and Scott McCullough, “Contractive representations of commutative logmodular algebras are completely contractive,” [arXiv:2612.25506](https://arxiv.org/abs/2612.25506).** The authors disclose assistance from Claude Opus 5.5 and ChatGPT 6.1 sol. The method extends an operator modulus map from a positive cone to positive invertibles, then uses positive extension to obtain complete contractivity. It would require a relevant gauge-observable representation inside a commutative logmodular algebra, with the needed contractivity; no such bridge is apparent, and it supplies no Wilson activity, volume-uniform gap, or clustering estimate. **Confidence: low; not shortlisted.**
2. **Fan Yang and Jiagang Yang, “Aperiodic Classes, Newhouse Phenomenon and the Strong Palis Conjecture,” [arXiv:2612.26711](https://arxiv.org/abs/2612.26711).** The authors say ChatGPT 6.3 Astra generated four proposed proofs under their guidance and that they have not fully checked them. The announcement uses dynamical-systems tools including entropy, pseudo-orbits, hyperbolicity, and perturbations. These do not presently address gauge-field inequalities, Wilson activities, or a multiscale estimate, and the proposed proofs are not fully checked. **Confidence: low; not shortlisted.**

For the target baseline, the indexed Sussman–Alpoge outline states its general KP/cluster-expansion result conditionally on activity summability; verifying the activity estimate remains a separate analytic task (`library/sa-index/chunk-01.md:1153–1157, 1273–1279, 1310–1326, 1368–1373`; public source: [YM4_sketch_500.tex at the cited revision](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1150-L1373)). The current live need is the β=1 cubic seed or full KP estimate, followed by control of the order-one neutral sector. Existing attempts stop short: the two-colour walk method reaches β=7/10, while the signed-walk growth and scalar per-face cost attempts fail at β=1; stiffness alone does not force the neutral-sector exit (`library/gap-walks-push-astra62.md:141–153`, `library/gap-seed1c-astra62.md:48–80`, `library/gap-seed1d-astra62.md:110–133`, `library/gap-crux-skeleton-combined.md:153–161`).

## Other channels

- **Sussman–Alpoge GitHub repository:** none. Comparing `3932084a9b82` with `main` showed no commits after that revision; no release was listed ([comparison](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/compare/3932084a9b82...main), [releases](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/releases)).
- **alpo.ge:** none; no new file or release was found.
- **openai/math preprints:** none. The latest repository update was the December 15 addition, and no release was listed ([commit history](https://github.com/openai/math/commits/main), [releases](https://github.com/openai/math/releases)).
- **GitHub repositories/releases posting AI-produced mathematics:** no distinct new matching repository or release found in the bounded search. The previously surfaced [alpoge-anon-claude repository](https://github.com/AndrewVSutherland/alpoge-anon-claude) was created and last pushed on December 16, so it was already present in the 12/16 scan.

RESULT: 264 unique arXiv entries screened in the current batch (0 additional entries since the 12/16 scan; 2 previously omitted AI disclosures checked here); 0 new papers shortlisted.
