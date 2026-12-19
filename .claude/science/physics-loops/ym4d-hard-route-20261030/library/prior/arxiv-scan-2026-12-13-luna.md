# Daily mathematics scan — 2026-12-13

## Repo search

Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` with `spectral gap|Poincare|log-Sobolev` and `cubic seed|beta = 7/10|Kotecky.?Preiss|Wilson SU(2)` (bounded `git grep`, output piped to `head`). Relevant hits:

- `origin/main:research/mass-gap/library/gap-kappa-order.md:164–187` says Wilson SU(2) (KP) is neither proved nor refuted: the small-β result is not uniform in volume, the large-β argument has a gap, and the crossover remains open. It needs a link between half-integer charge and single twists across the crossover. This is a nearby polymer/flux question, not the live β=1 cubic-seed estimate.
- `origin/main:research/mass-gap/library/gap-sc-box.md:14–17` records the abstract Sussman–Alpoge finite-polymer/KP theorem and explicitly separates it from the missing activity bounds. The strong-coupling box estimate there is only for β < 1/12800, far from β=1.
- `origin/main:research/mass-gap/library/gap-phys-seed.md` ends by recording that no flow tool across scales was found and the weak-coupling seed remains open. It is a separate seed route.

Credited prior work: `library/prior/repo-search-2026-11-08.md` found no supplier to this hard route. In this lane, `library/gap-walks-push-astra62.md` reaches β=7/10 by exact two-colour link integration and centre parity, while its closed-walk growth blocks the scalar price bound before 4/5. `library/gap-seed1c-astra62.md`, `library/gap-decim-carbon.md` and `library/gap-seed1d-astra62.md` record the failed β=1 first-harmonic, uniform stage-1 and scalar per-face approaches. The remaining target is the cubic seed or full KP bound at β=1 and beyond; `library/gap-crux-skeleton-combined.md` §0b S2 identifies the neutral glueball sector with vacuum subtraction as a separate obstacle.

The open-registry check found no competing owner for the cubic seed, full KP at β=1 or neutral physical seed.

## Scan results

**arXiv:** No in-scope new submissions found. Each of the 11 requested category “new” pages—[math-ph](https://arxiv.org/list/math-ph/new), [hep-lat](https://arxiv.org/list/hep-lat/new), [hep-th](https://arxiv.org/list/hep-th/new), [math.PR](https://arxiv.org/list/math.PR/new), [math.AP](https://arxiv.org/list/math.AP/new), [math.FA](https://arxiv.org/list/math.FA/new), [math.SP](https://arxiv.org/list/math.SP/new), [math.DG](https://arxiv.org/list/math.DG/new), [math.OA](https://arxiv.org/list/math.OA/new), [math.DS](https://arxiv.org/list/math.DS/new) and [math.CA](https://arxiv.org/list/math.CA/new)—showed Friday, Dec 11 as the latest listing, outside the Dec 12–13 window. Thus there were no in-window category submissions to screen and no additional AI-assisted arXiv submissions in that window.

**OpenAI/math:** Twelve preprints were added in the Dec 12 commit ([commit](https://github.com/openai/math/commit/2c4c41bc28c6b9ea621a8ca587988cfff55c269c); [preprints index](https://github.com/openai/math/blob/main/CONTENTS.md)): *Adelic comparison for tensors and Hodge filtrations*; *Algebraic independence of odd zeta values*; *Arithmetic tensor geometry*; *Effective Zilber–Pink for mixed Shimura varieties*; *Monodromy and algebraic relations among periods*; *Schanuel’s conjecture*; *The Mumford–Tate conjecture for abelian varieties*; *The abc conjecture*; *The conjectures of Leopoldt and Gross–Kuzmin*; *The extended Riemann hypothesis for Dedekind zeta functions*; *The p-adic Schanuel conjecture*; *Vojta’s conjecture and strong Bombieri–Lang*. I screened their abstracts in the repository index. The tensor-cost paper uses dyadic tensor approximations and a wire-product cost bound, but its number-theoretic setup supplies no evident estimate for SU(2) Haar contractions, gauge-invariant spectral gaps, volume-uniform mixing or neutral-sector cancellations. The remaining papers concern arithmetic or transcendence statements without a method transfer to these needs. None shortlisted; no promising paper HTML opened.

**Other channels:** The Sussman experiment has no commits after `3932084a9b82` and no releases. The current [alpo.ge](https://alpo.ge/) page is an undated paper list; no new file or release was identifiable. No new repository or release owned by Alpoge, Sussman, OpenAI/math or yang-mills-group was identified. Owner-scoped GitHub queries and release/commit checks found none; the requested `gh search repos --sort updated` command could not connect to GitHub’s API. A third-party fork of the October Yang–Mills archive appeared in the period, but it adds no distinct mathematical result and is not a group-owned release.

No candidate plausibly addresses the live β=1 needs, so none is ranked or shortlisted.

RESULT: 0 in-window arXiv papers and 12 new OpenAI/math preprints screened; 0 shortlisted.
