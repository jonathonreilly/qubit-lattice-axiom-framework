# arXiv method scan — 2026-12-07

Research reading only. No proof status is granted. Checked at 2026-12-07 10:42 UTC. The arXiv category pages displayed Monday, 7 December 2026 as their latest “new submissions” listings.

## Repo search

Terms: `gap-walks-push-astra62|two-colour walk|two-colour.*non-backtracking|Wilson.*character.*polymer`; `cubicDefect|cubic seed|neutralPhysicalSeed`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`.

- The first, method-specific query found no hits. The exact cubic-target query found one near hit, duplicated on `pr/10114` and `pr/10133`: `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/checks/review_mixed_cap_chart_source_first_findings.md:156`. Its statement is: “Each distinct selected vertex contributes a cubic seed; a signed no-side singleton can instead use the even quartic/cubic-square seed.” This is a local Gaussian-coordinate moment bound, not a Wilson plaquette seed or a Kotecký–Preiss estimate. It is a terminology-level connection only.
- The wider `full Kotecky|Kotecky-Preiss|O-KP|beta=1` search hit its 100-line cap and was not used to claim absence. No relevant target supplier appeared in its inspected output.

The checkout is pinned at `4eda5cfe4`. Its current notes record full bare-Wilson KP through `0.816009490`, while the live strong-side target has shifted toward effective actions (`FINISH.md`, Yardstick, updated 2026-12-05). The beta-one cubic-seed/full-KP alternatives remain open in `library/gap-seed1d-astra62.md`. `library/open-registry.md` has no arXiv-scan owner; R11 is a separate relative-transport trigger, not ownership of this scan. The scan therefore is not duplicated or assigned elsewhere.

## Existing target and outline boundary

The indexed outline calls the polymer criterion a separate analytic task: small-field integration must first supply activities satisfying the summability test (`library/sa-index/chunk-01.md:247,251`; `library/sa-index/obligations.md:38,42`). Its application also needs the covariance, localization counts, source radii, boundary costs, derivatives, and a separate weighted large-field estimate (`library/sa-index/chunk-02.md:8`). I checked those bounded passages in `YM4_sketch_500.tex` at lines 1150–1157, 1271–1280, 1302–1318, 1357–1373, and 2195–2239. The account’s CA-I `4.6:prop-logarithm-convergence` assumes its activity-bound hypotheses (`theorem_0_complete_account_raw_I.tex:22645–22662`). These are convergence consumers, not a proof of the order-one-coupling activity estimates.

The relevant local results delimit what a new method would need to improve:

- `library/gap-walks-push-astra62.md` reaches full KP at beta `7/10` by two-colour link integration, closed non-backtracking walks, and centre parity. Its positive walk price cannot pass `4/5`.
- `library/gap-seed1c-astra62.md` shows the separate signed first-harmonic series has growth rate five and fails at beta one. It does not refute the full cubic seed.
- `library/gap-decim-carbon.md` carries that first-stage obstruction into a two-colour decimation attempt. Its own effective-action and KP falsifiers fail at beta one.
- `library/gap-seed1d-astra62.md` kills the one-scalar-per-face completion bound at beta one; correlations between neighbouring sites remain open.
- `library/gap-crux-skeleton-combined.md:153–159` records the checked neutral-spectator obstruction: wall stiffness alone cannot control the cubic defect. The order-one neutral sector and vacuum subtraction remain relevant.

## Ranked candidates

### 1. Stationary densities of random maps with additive BV noise: existence, regularity and certified Ulam approximation — low confidence

Maria José Pacifico, Ricardo Bioni Liberalquino, and Isaia Nisoli. [arXiv:2612.06793](https://arxiv.org/abs/2612.06793).

The paper proves explicit (L^1) discretization errors for a noisy transfer operator, then uses a coarse-to-fine recursion to turn a finite-grid contraction check into mixing and stationary-density bounds at every finer grid. Its examples use directed interval arithmetic with rounding bounds; the paper’s method is an especially concrete template for certified finite computation and transfer-operator control. See the [HTML](https://arxiv.org/html/2612.06793v1), especially Sections 4–5.

This aligns with the need for transfer-operator spectra and exact finite certificates. A YM adaptation would need a regularity/error estimate for the compact SU(2) link kernel that replaces the paper’s fixed additive BV noise, plus bounds uniform in volume, cutoff, and coupling. Any consumed computation would also need an exact certificate checked by the Lean kernel. The paper supplies none of those gauge-theory estimates, so it is an algorithmic template, not a route to the beta-one seed as written.

### 2. Point-to-set correlations and masked diffusions — low confidence

Brice Huang, Rupert Li, and Andrea Montanari. [arXiv:2612.06473](https://arxiv.org/abs/2612.06473).

For finite-spin graphical models on sparse random graphs, the authors identify a point-to-set mutual-information decay condition and prove that its tree limit controls finite-window sampling accuracy. The method gives a quantitative boundary-information criterion tied to local approximation; see the [HTML](https://arxiv.org/html/2612.06473v1), Sections 1–4.

This could help formulate a scale-by-scale clustering or locality criterion for blocked measures. To apply it, one would have to replace the sparse random graph and finite-spin assumptions with the deterministic four-dimensional lattice, continuous SU(2) link variables, gauge invariance, and Wilson interactions, then prove the needed uniform-volume decay and handle vacuum subtraction. It does not bound the cubic seed or produce a KP estimate directly.

### 3. Learning the real-space renormalisation group via the flow-improved Jarzynski equality — low confidence, guide only

Elia Cellini, Gurtej Kanwar, and Satria Widyanto. [arXiv:2612.06428](https://arxiv.org/abs/2612.06428).

Conditional stochastic normalizing flows improve coarse-to-fine proposals; Jarzynski reweighting gives unbiased estimates of coarse densities, and regression learns a coarse action in CP(^{N-1}) examples. See the [HTML](https://arxiv.org/html/2612.06428), Sections 2–4.

The setting is close to the RG problem, and the method may guide an effective-action ansatz or identify influential operators. Its estimates and fitted action are statistical. They cannot discharge a bound under the owner’s computation rule. A useful proof route would still need deterministic two-sided action errors, gauge-covariant blocking, and uniform control in scale and volume.

## Screened, not shortlisted

The new hep-th listing includes Kazuki Ikeda and Yaron Oz, “Quantum Memory and Classicality during Inflation” ([arXiv:2612.06534](https://arxiv.org/abs/2612.06534)). Its comments say mathematical statements are formalized in Lean 4, so it was included in the AI/formalization screen. The paper studies Gaussian quantum channels and inflationary modes; that formalization experience does not supply a YM estimate or transferable proof construction. “Neural Quantum States for Scalar Lattice Field Theories” ([arXiv:2612.07905](https://arxiv.org/abs/2612.07905)) uses variational subspaces and residual-based error bounds, but its spectrum and residuals are estimated with Monte Carlo for a 1+1D scalar model; it cannot certify a YM gap under the current rule. The remaining screened methods did not appear to transfer to the open target closely enough to shortlist.

## Coverage and result

The 11 requested arXiv “new” pages displayed 163 primary new submissions in total: math-ph 7, hep-lat 4, hep-th 40, math.PR 25, math.AP 39, math.FA 15, math.SP 2, math.DG 9, math.OA 5, math.DS 13, and math.CA 4. Cross-lists and replacements were excluded. The explicit Lean-formalization hit above is already in the hep-th count; category-page phrase checks and broader searches for AI assistance, LLMs, GPT, Claude, Gemini, and autoformalization surfaced no additional in-window candidate. The [OpenAI math history](https://github.com/openai/math/blob/main/history.md) records a December 4 addition; the corresponding repository commit is dated December 5, more than 24 hours before this scan. No preprints appeared in the window.

RESULT: 163 papers screened; 3 shortlisted.
