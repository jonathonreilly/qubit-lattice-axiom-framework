# arXiv method scan — 2026-12-15

Provenance: research scan by Codex (laptop); checkout `adff998db`. Research text only; no proof, audit or status change. Scope: new arXiv listings announced 2026-12-15 (not cross-lists or replacements), AI-assisted mathematical submissions in any category, `openai/math` additions, and the named non-arXiv channels.

## Repo search

Terms: `Yang.?Mills|mass gap|Kotecky|Kotecký|cluster expansion|cubic seed|SU(2)` and the targeted follow-up `Kotecky|Kotecký|closed non-backtracking|two-colour link|beta=7/10|cluster expansion|Wilson action|intermediate coupling|Yang-Mills mass gap|glueball|cubic seed`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` in the full Physics repository, outside this lane. Broad search hits included unrelated native-SU(2) notes; the relevant hits were existing connected-expansion literature notes on `origin/main`:

- `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/sources/marginal-connected-expansion-prior-art-20261109.md`: Abdesselam–Procacci–Scoppola is described as giving volume-uniform cumulant/tree and \(\ell^1\)-decay estimates for a massive complex scalar with small positive quartic coupling; the same note says this does not supply a compact gauge quotient or an SU(2) estimate. This is generic expansion machinery, not a beta-1 cubic-seed or neutral-sector result.
- `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/sources/frozen-forest-literature-addendum-20261109.md`: records the Brydges–Kennedy–Abdesselam–Rivasseau forest formula and Lohmann's single-scale machinery as prior methods, with model/cutoff mismatches. These are precedents, not new hard-route bounds.
- `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/sources/connected-response-repo-scan-20261109.md`: existing two-region response estimates are for a one-step posterior and do not provide normalized blocking.

The searches found no outside-lane statement or method that closes the live target. I credit the existing material and did not redo it. The lane's cited method reaches full KP at \(\beta=7/10\) by exact two-colour integration with centre parity (`library/gap-walks-push-astra62.md`, RESULT); the \(\beta=1\) attempts record the first-harmonic walk-growth and scalar per-face barriers (`library/gap-seed1c-astra62.md`, `library/gap-seed1d-astra62.md`). The live targets remain a cubic seed/full KP at \(\beta=1\) and the order-one neutral glueball sector (`library/gap-crux-skeleton-combined.md`, §0b S2). The outline index and cited source ranges were consulted for its conditional KP input; its own text says the activity estimate remains separate (`library/sa-index/chunk-01.md`, lines 129–145; `YM4_sketch_500.tex`, lines 1150–1157, 1271–1280, 1302–1318, 1357–1373, as indexed in the lane notes).

## Screen and shortlist

The Dec 15 announcement digest reports 706 unique papers across all arXiv categories. In this session I checked the dated listings and screened the surfaced candidates for method transfer, excluding cross-lists and replacements. I read the AI-disclosed candidate below in HTML. The available search results did not provide a reliable count for the deduplicated union of the requested category listings, so I do not claim a complete abstract-by-abstract screen of that union. No paper is shortlisted.

### Screened, not shortlisted

- **Mordell–Weil groups on unramified abelian extensions of complex function fields** — Paolo Dolce and Francesco Tropeano, [arXiv:2612.22835](https://arxiv.org/abs/2612.22835). The proof combines monodromy of abelian logarithms with Frobenius acting on logarithmic Chern classes; its outline constructs detecting loops and uses a character criterion to bound rank growth. The paper declares AI use in its HTML (`https://arxiv.org/html/2612.22835`, §“Declaration on the use of AI”). The loop-detection and finite-level reduction pattern is interesting, but its arithmetic-geometric objects do not control SU(2) Haar integrals, Wilson polymer activities, volume-uniform gauge-field gaps, or neutral-sector correlations. It would require a new bridge from gauge observables to that arithmetic structure, for which I see no plausible one. Confidence in non-transfer: **high**.

## Non-arXiv channels

- `openai/math`: **new material found**. Commit [`b114a05`](https://github.com/openai/math/commit/b114a05), dated Dec 15, adds four mathematics manuscripts and Lean formalizations (Beal; Erdős–Mollin–Walsh gaps; simultaneous adelic comparison; absolute spectral-height inequalities). These are number-theoretic/arithmetic methods; no evident transfer to the gauge-theory targets.
- `ethanwsussman/Yang--Mills-LLM-experiment`: **recent activity surfaced; exact comparison not verified**. GitHub activity/search results show additions or revisions to the YM4 sketch, QCD3 manuscripts and a QED3 assembly note in the recent period ([repository activity](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/activity)). The requested compare endpoint and GitHub API were inaccessible in this session, so I cannot establish which commits are after `3932084a9b82` or say “none.”
- `alpo.ge`: **none found**. The checked public papers page exposed no new file or release for the window ([site](https://alpo.ge/)).
- GitHub new repositories/releases for Alpoge, Sussman, `openai/math`, and `yang-mills-group`: **none found** in targeted web searches. The existing `openai/math` repository update is listed above; no new repo or release surfaced.

RESULT: 1 eligible AI-disclosed paper read in depth; 0 shortlisted. The announcement-wide digest reports 706 unique papers; the requested category-subset count was not independently established.
