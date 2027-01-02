# arXiv method scan — 2026-12-14

Provenance: research scan by Codex, gpt-6-luna/high, checkout `71efdaa2f2d513ffe0b4cb2b3f4448977b0b9b4b`. This is not an audit and carries no scientific status.

## Repo search

Terms: `Yang-Mills`, `Kotecky-Preiss`, `cluster expansion`, `Wilson SU(2)`, `816009490`, `cubic seed`, `glueball`, `order-one neutral`, and `beta=1`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`. The broad query returned literature and prior-route notes; the target-specific query in the YM hard-route folder found no matches on those refs. No hit provided a new method for the cubic-seed/KP-at-1 or neutral-sector target. The current route notes establish the relevant bottlenecks: the walk method reaches beta 0.7 but not 0.8 (`library/gap-walks-push-astra62.md`); separate beta=1 attempts hit walk-growth and per-face-cost barriers (`library/gap-seed1c-astra62.md`, `library/gap-seed1d-astra62.md`); the neutral glueball sector remains open (`library/gap-crux-skeleton-combined.md`, §0b S2). No `library/prior/repo-search-2026-11-08.md` or task-supplied “Repo prior work” lines were present.

## Scope and screening

Used the arXiv new-submission window announced Monday 14 Dec (not cross-lists or replacements), across math-ph, hep-lat, hep-th, math.PR, math.AP, math.FA, math.SP, math.DG, math.OA, math.DS and math.CA; separately searched for AI/Lean disclosure across categories. A contemporaneous API digest reports 269 unique new papers in that announcement window. Titles and abstracts were screened for transferable proof methods; the candidate below was read in HTML. No target-ready method emerged. A separate 14 Dec arXiv digest is a useful window/count cross-check: [daily digest](https://home.ba.infn.it/~marrone/highlights/2026-12-14.html).

## Shortlist (ranked)

1. **A sharp bound for weighted Bernoulli sums at their means** — Shiao Liu, [arXiv:2612.17934](https://arxiv.org/abs/2612.17934). It combines deletion/exclusion couplings, joint moment comparisons that preserve cancellations in the actual remainder, a four-colour Fourier/spectral argument, and exact rational certificates for residual continuous inequalities. The transferable idea is to structure a hard inequality proof so analytic exclusions leave compact domains for exact certificates; this could inform a rigorous finite-domain sub-lemma or certificate interface for a KP price/cubic seed, and potentially Lean-checkable arithmetic. **Adaptation is substantial:** the theorem concerns independent weighted Bernoulli variables, not correlated SU(2) Haar integrals or polymer activities, and supplies no gauge-field spectral gap, volume-uniform estimate, or scale-chain clustering. Confidence: **low**.

## Non-arXiv channels

- `openai/math` preprints: none in the 14 Dec window. The [repository history](https://github.com/openai/math/commits/main/) shows a 15 Dec commit adding four manuscripts, after this scan window.
- `ethanwsussman/Yang--Mills-LLM-experiment`: no commits after `3932084a9b82` in the checked default-branch comparison; no releases ([compare](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/compare/3932084a9b82...main)).
- `alpo.ge`: no new file or release visible on the checked site ([alpo.ge](https://alpo.ge/)).
- GitHub repositories/releases for Alpoge, Sussman, `openai/math`, and `yang-mills-group`: none found in the window. Search results for the Sussman repository were existing copies/forks, not newly updated mathematics from those groups.

RESULT: 269 unique new arXiv papers screened; 1 shortlisted.
