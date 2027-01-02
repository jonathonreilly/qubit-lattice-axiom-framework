## Repo search

ArXiv scan — 2026-12-16. Research scan only; no proof or status is claimed. The checkout is pinned at `cb28f15bef658c1c221e3a77cdcbbd72545061c3`.

Terms searched: `cubic seed`, `full rooted Kotecky`, `two-colour link integration`, `closed non-backtracking walks`, `growth five`, `neutral spectator`, and (for the symmetry candidate) `Ward identity`, `rotational invariance`, and `far-sphere flux`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`.

The focused searches found no direct proof of the beta-one cubic seed or full KP at beta one, and no measure-level Ward argument matching the new Φ⁴ paper. A nearby result in `research/mass-gap/library/gap-mid-check.md:107` gives the periodic seed below `beta < 1/18` by a real-coupling Dobrushin comparison; the same note says this is strong coupling and gives no order-one seed. It is not close to the live beta-one target.

For the outline’s O(4) clause, the source at [YM4_sketch_500.tex, lines 6991-7004](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L6991-L7004) makes O(4) invariance equivalent to vanishing far-shell flux and leaves the Ward identity and bulk-artefact vanishing open. The index locates this at `.claude/science/physics-loops/ym4d-hard-route-20261030/library/sa-index/chunk-06.md:109-120`. The new Φ⁴ method is a distinct possible route to that open symmetry step. The existing repository’s new hard-route records, including the 0.8160 full-KP endpoint (`.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:73`), remain the closest route-specific baseline; neither endpoint nor the registered beta-one cubic seed is supplied by these scan results.

The Sussman–Alpoge outline’s general polymer theorem is conditional on the incompatible-activity KP bound; its application separately leaves the analytic activity estimates open (`.claude/science/physics-loops/ym4d-hard-route-20261030/library/sa-index/chunk-01.md:115-145`; [YM4_sketch_500.tex, lines 1153-1373](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1153-L1373)). Thus a general cluster-expansion theorem alone would not close the current Wilson activity estimate.

## Scan and shortlist

At lookup time, the arXiv “new” pages showed listings for Thursday, 17 December 2026. I screened the new-submission sections (not cross-lists or replacements) in math-ph (14), hep-lat (4), hep-th (38), math.PR (38), math.AP (76), math.FA (22), math.SP (4), math.DG (27), math.OA (8), math.DS (20), and math.CA (12): 263 papers. The pages display the Dec. 17 announcement batch; the requested label is Dec. 16. In addition, the AI/Lean scan found one newly submitted paper from cs.LO cross-listed to math-ph, bringing the identified arXiv total to 264. I opened the HTML for the two most promising papers below and the AI-produced curve-shortening paper.

### 1. Rotational invariance of the Φ⁴ model on the plane — Paweł Duch

[arXiv:2612.26637](https://arxiv.org/abs/2612.26637) · [HTML](https://arxiv.org/html/2612.26637v1)

The paper derives a Ward identity from Schwinger–Dyson integration by parts, then uses the identity again to replace the singular stress tensor with local (L^2) observables. Reflection positivity and their reflection parities make the cutoff-boundary contribution vanish as compactly supported vector fields approach a rotation. This directly addresses the outline’s open O(4)/rotation step. To transfer it, one would need the corresponding integration-by-parts identity for gauge-invariant SU(2) observables, suitable local (L^2) stress representatives despite gauge constraints, and the required reflection parities and boundary estimate in four dimensions. The paper itself distinguishes its probability-measure argument from the Yang–Mills correlation-function route. **Confidence: medium** for the symmetry step; it supplies neither the order-one seed nor KP activity bounds.

### 2. Entropic Ricci Curvature of the Symmetric Group — Severin Nilsson, Martin Rapaport, Prasad Tetali

[arXiv:2612.25400](https://arxiv.org/abs/2612.25400) · [HTML](https://arxiv.org/html/2612.25400)

For random transpositions, the authors group overlapping moves into six-state blocks and combine a blockwise entropy-curvature estimate with the exact repeated-move contribution before optimizing over densities. This is a possible design input for the open gauge-invariant spectral-gap or log-Sobolev problem. The state space and generator are different: one would need local blocks compatible with SU(2) link integration and gauge invariance, then estimates uniform in volume and at intermediate coupling. **Confidence: low.**

Other AI/Lean disclosures were screened but not shortlisted: the $c_0$ fixed-point renorming paper ([arXiv:2612.25339](https://arxiv.org/abs/2612.25339)); the Claude-designed, Lean-formalized curve-shortening entropy argument ([arXiv:2612.26293](https://arxiv.org/abs/2612.26293)); and the Lean-assisted quasisymmetry rigidity paper, a new cs.LO submission cross-listed to math-ph ([arXiv:2612.27180](https://arxiv.org/abs/2612.27180)). Their fixed-point, parabolic-geometry, and MHD-specific arguments do not supply a close method for the listed Wilson targets.

## Other channels

- **Sussman–Alpoge GitHub:** no visible activity in the last 24 hours on the repository’s [activity page](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/activity); its latest displayed push was two days old. GitHub’s compare view for the requested base `3932084a9b82` was inaccessible, so the exact post-base commit list was not independently checked.
- **alpo.ge:** none found. The [site](https://alpo.ge/) showed no new file or release announcement.
- **openai/math preprints:** none in the last 24 hours. The [commit history](https://github.com/openai/math/commits/main) showed its latest preprint update on Dec. 15, adding Dec. 14 manuscripts.
- **New AI-mathematics GitHub repositories/releases:** one recent repository surfaced: [AndrewVSutherland/alpoge-anon-claude](https://github.com/AndrewVSutherland/alpoge-anon-claude), published Dec. 16, containing Lean proofs of statements Alpöge published Dec. 7. It is not a new method for the Wilson targets. GitHub’s sorted-by-update search was blocked in this environment, so this is a surfaced result, not an exhaustive repository census.

RESULT: 264 arXiv papers screened; 2 shortlisted.
