# Alpoge releases, 2026-12-07: transfer to YM4D

Provenance: GPT-6 Codex, research note at checkout `049f2113f94bc7b37bb2e44f7fcbf3633dc5921c5`; not an audit and grants no status. I read bounded source ranges and did not run a Lean build or numerical computation. The two sources are treated separately below. No Balaban paper was fetched; for those citations I use only the repository's `library/lit-balaban.md` and cited account passages.

## Repo search

Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141` with `git grep -n -i -E`, restricted to `*.md` and `*.tex`, with capped output. Terms: `exotic four-sphere`, `generalized Seiberg-Witten`, `monopole equations`; `Uhlenbeck`, `epsilon-regularity`, `bubbling`, `neck gluing`, `weighted analysis`, `exponential decay`; `E(r)`, `Phi_2(D)`, `flat-tube`, `single-tube`, `neutral seed`, `twist identities`; `abc over number fields`, `Szpiro`, `effective Roth`, `subspace theorem`, `Mordell`, `Shafarevich`, `Vojta`, `Zilber-Pink`. The exact exotic-sphere / monopole and arithmetic-release terms produced no YM4D research-surface hit. Exact E(r), Phi_2, tube and twist terms likewise produced no hit in `research/ym4d/`; current E(r) activity is in this lane. No number-theory result matched.

Closest relevant hit: `pr/10141:research/ym4d/library/fp1.md` (also returned on `origin/main` for the Uhlenbeck/decay search). Its statement is a flat-background Wilson lattice package: a positive flat precision, exponentially decaying precision and constrained-covariance kernels, stability under periodisation and unitary flat holonomies, and a small-energy lattice gauge estimate. Lemma 7 derives inverse-kernel decay by weighted conjugation for fixed-coordinate conditioning, while explicitly withholding the claim for general nonlocal constraints. This is an existing, concrete lattice method, but its stated domain is the flat Gaussian/nonpivot problem; it supplies neither an interacting order-one Wilson estimate nor E(r). `research/ym4d/library/ym4-assembly.md` §4 credits the flat package to Balaban and its cited development. The matching files on `pr/10114`, `pr/10133`, and `pr/10134` gave no closer new-method result.

## Existing target and duplicate-work check

The prior `library/prior/alpoge-2026-12-07-luna.md` was absent at the start of this run. The existing related study is FINISH row 2222 and `library/gap-s4-lit-luna.md`: it had already compared generalized-monopole compactness, bubbling, Chern-Weil energy control and gluing with the Wilson-measure gap route, concluding that no uniform Wilson or lattice-cutoff supplier follows. The December 7 exotic-sphere source is a different paper, but its possible PDE mechanism is in this already-screened method class. I use that recorded comparison and assess only whether this source adds a concrete Wilson step; I do not repeat the earlier survey. No corresponding named owner for these two December 7 sources appears in `library/open-registry.md`.

The current target is still open. FINISH row 2336 records the low-energy complement work and says the twist identities provide a new expression for the same unknown; row 2338 proves a pressure-subtraction identity but leaves its Wilson target open; row 2339 records a large-beta ray result and two single-style K3s, while explicitly failing to prove or refute E(r) on either October or the Sussman-Alpoge family. The neutral low-energy weight at fixed physical side remains unbounded. Row 2337's owner decisions leave the side free and prioritize E(r). These are the relevant consumers for this comparison.

For the Sussman-Alpoge outline, I used `library/sa-index/README.md` and `library/sa-index/chunk-08.md` around rows 9047–9079 and 9413–9577, including neighbouring status rows. The cited source ranges in `YM4_sketch_500.tex` were 9060–9079, 9413–9430, 9477–9496 and 9516–9577. They describe exponential decay for an explicitly defined classical flat Wilson precision/covariance: the flat spectral gap is supplemented by a uniform complex strip for the exact symbols, contour shifting, and a finite-cell inverse argument. The index classifies the flat assumptions and the extensions beyond the actual flat operator as separate hypotheses or open requirements. This existing mechanism is much closer to the YM lattice measure than the monopole source, and it still does not control E(r) at intermediate coupling. `library/lattice-uhlenbeck.md` and `library/a3-response.md` §§1–3 also already record the lattice small-energy gauge and a flat multiscale response/hole-filling method. The open registry's actual-operator and admission obligations remain explicit; no source-to-Wilson map is supplied by the new paper.

Earlier Alpoge RH-transfer work is also on record (FINISH rows 1481, 1482, 1486, 1487; `library/gap-rh-tools-transfer-fable.md`, `library/gap-rh-tools-transfer-astra62.md`, `library/gap-rh-tools-transfer-check-opus.md`, and `library/prior/gap-rh-explainer-rest-luna.md`). Its checked comparison already says the RH proof's arithmetic integrality has no counterpart for real Wilson masses and that trigger R7 would need an independently proved archimedean size bound. The second release below supplies no proof or definitions that change that assessment.

## Source 1 — *An exotic four-sphere from monopole equations*

Public source: [manolesc/ExoticFourSphere](https://github.com/manolesc/ExoticFourSphere), especially `outline.pdf`, `exotic4sphere.pdf` §§8.1–8.3, and the `MonopoleEquations/` Lean sources. I read outline pp. 2–3 and 19–23 and the detailed compactness passage in the full write-up, pp. 61–67.

### (a) Mechanism for E(r), the neutral seed, or an open need

**No direct mechanism.** The closest concrete method is the annular hole-filling argument in full write-up §8.2, Proposition 8.6(c), pp. 65–66: Chern–Weil charge quantization controls curvature energy in a shell by adjacent shells; iteration gives weighted annular decay, with epsilon-regularity converting shell energy to pointwise jet bounds. Section 8.3, Proposition 8.8, uses those bounds for compactness modulo gauge and identifies energy lost in bubbles; the outline summarizes this at pp. 21–23. This is a real continuum PDE mechanism for solution sequences of the generalized Seiberg-Witten system.

Its hypotheses and output do not meet an E(r) or neutral-seed consumer. The article studies classical solutions on a fixed compact manifold, with a spinor, a moment map, bounded background, anti-self-dual energy and quantized topological charge. E(r) concerns a normalized partition-function / transfer-spectrum estimate for typical fields of the four-dimensional SU(2) Wilson measure at a fixed physical side. No map from the monopole solution space, its energy identity, or its annular inequalities to that Wilson measure or its neutral transfer weights is stated. In particular, there is no volume- and cutoff-uniform estimate at intermediate coupling. Transferring hole-filling would require a new inequality for the Wilson law and a proof of its needed shell comparison; that is a new missing lemma, not a step this source supplies.

This is already close to the method class screened in row 2222 and `gap-s4-lit-luna.md`. The December 7 paper adds a detailed version of the same continuum analytic mechanisms, but no new connection to E(r), the neutral seed, or the remaining Wilson measure needs. Status: source method described; YM4 transfer not proved or proposed as a claim.

### (b) Lean reuse

**No reusable exact-rational/kernel-checkable arithmetic infrastructure identified.** The repository's `lean-toolchain` specifies Lean 4.33.1; its README describes code for the smooth four-dimensional Poincare result. The inspected analytic modules use ordinary Lean/Mathlib proofs for smoothness, derivatives, norms and geometric inequalities; `norm_num` appears for local rational constants. A bounded search of `MonopoleEquations/` found no `native_decide` or `sorry`, but I did not build the repository, so this is a source-text observation, not an independent kernel replay. I found no reusable finite certificate format, exact rational table, or computation that would discharge an SU(2) Wilson estimate. The geometry and monopole-specific analytic definitions do not directly import into the current lattice Lean files.

### (c) Already on our record?

**Yes, at the mechanism-class level.** Row 2222 and `library/gap-s4-lit-luna.md` already recorded that monopole compactness, epsilon regularity, bubble trees and neck decay do not give uniform Wilson-measure bounds. The more specific flat-lattice counterparts and limits are in `library/fp1.md`, `library/lattice-uhlenbeck.md`, `library/a3-response.md`, and the SA outline ranges above. The new source is not an E(r) result and does not displace the open Wilson estimates.

## Source 2 — `statements_only` Lean release

Public source: [alpo.ge statements-only tarball](https://alpo.ge/statements_only.tar.gz); inspected sample files `AbcInequalityRationals.lean`, `EffectiveRoth.lean`, `VojtaConjecture.lean`, and `SzpiroConjecture.lean`. The directory contains 41 Lean files and all 41 contain `sorry`; for example, `AbcInequalityRationals.statement` and `EffectiveRoth.statement` end in `:= sorry`. The files state conjectures and effective arithmetic targets, but release neither their proofs nor central definitions.

### (a) Mechanism for E(r), the neutral seed, or an open need

**None.** A list of number-theoretic theorem statements has no proof technique, inequality derivation, construction, decomposition, or computation to transfer to a Wilson partition function, a neutral transfer spectrum, or any listed lattice need. It offers no concrete step, assumptions-to-conclusion bridge, or failure test for E(r). The earlier RH transfer result remains unchanged: arithmetic integrality has no analogue for real Wilson masses, and a hypothetical R7 bridge would itself need a proved size bound.

### (b) Lean reuse

**No.** Since every released theorem body is `sorry` and the central definitions are absent, these files provide no kernel-checked theorem or exact-arithmetic infrastructure to reuse. This source was not built; a statement-only file is not evidence that its theorem is proved.

### (c) Already on our record?

The specific 41-file release is not on the YM4D record and no matching owner appears in `library/open-registry.md`. It adds no mechanism for the target, so it does not duplicate a proof row; the only relevant prior comparison is the RH-tool transfer work in rows 1481–1487.

RESULT: Source 1 — MECHANISM no; LEAN-REUSE no. Its classical annular compactness method is already screened at the method-class level and has no proved Wilson-measure transfer. Source 2 — MECHANISM no; LEAN-REUSE no. Its 41 statements-only files contain no proof method or reusable checked result. No E(r), neutral-seed, or open Wilson estimate moved.
