# Middle of the Band for 4D SU(2) Lattice Yang–Mills: Consumer Bridges, `(IR-X)` Purity Exit, and Middle-Band Obstructions

Branch: `agy/ym4d-queue`
Directory: `.claude/science/physics-loops/ym4d-hard-route-20261030/`
Artifacts & Code: `agy-middle/`
Target: `(PUR-io)` in `library/gap-purity-crux-card.md` and the Lean consumers `GapChain.Offset.su2_fixed_observable_gap_of_infinite_passing` (`lean/gapchain/GapChain/Offset.lean` L701) and `GapChain.Stage2.massGap_of_expClusters` (`lean/gapchain/GapChain/Stage2.lean` L588).

Epistemic labels used strictly throughout:
- **PROVED**: Complete mathematical proof given here (by hand and/or exact rational/interval arithmetic recorded in `agy-middle/`, with standalone zero-axiom Lean 4.36 verification where noted).
- **CITED**: Exact theorem/file/line in the repository or published mathematical literature, with scope stated explicitly.
- **ARGUED**: Structured mathematical reasoning where at least one step is not fully proved here.
- **GUESSED**: Heuristic or numerical guide only; never relied upon in any proof.

 Rules enforced (`Row 1907` constraint audit & task instructions):
1. No recalled, numerical, or unproved constraint is relied upon in any proof step; any constraint used is proved first.
2. Comparison models ($4\mathrm{D}\; U(1)$, $5\mathrm{D}\; SU(2)$, K7 mixed action) are recorded only as guides or where an exact theorem is proved here — never as an unproved filter to accept or reject a step.
3. All proof computations use exact `fractions.Fraction` / integer interval arithmetic in `agy-middle/` (`python3 -I -B`) and standalone zero-axiom Lean 4.36 (`agy-middle/MiddleBandAgy.lean`).

---

## 0. Plan (Written First)

1. **Section 1 — Questioning the Framing: Fixed-$\beta$ Consumer Disconnect & Non-Log-Linearity of Blocked Actions.**
   - Prove **Theorem 1.1 (`FIXED-BETA-CONSUMER-DISCONNECT`)** directly from `PurIo.lean` (L392–465), `Offset.lean` (L701), and `Stage2.lean` (L588): any bare-Wilson bound restricted to fixed couplings $\beta \in (0, \beta_{\max}]$ ($\beta_{\max} < \infty$, including `(VIR-band)` on $[1/25600, 11/5]$ and fixed-$\beta$ strong-edge theorems) covers at most finitely many cutoffs (zero release witnesses when $\beta_{\max} \le 2^{2800}$) and cannot enter either Lean consumer without an RG/blocking carry from $\beta_{K(j)} \to \infty$.
   - Prove **Theorem 1.2 (`NON-LOGLINEARITY-OF-EXACT-MARGINAL-BLOCKING`)**: a single exact-marginal polar/heat-kernel block step at $\beta > 0, a > 0$ generates strictly nonzero higher-spin ($j = 1$ adjoint) character cumulants, refuting the premise (`Rows 708, 1867, 1888`) that trajectory purity can cross the middle band inside the bare log-linear Wilson family without closing a class of effective actions and without `(IR-X)`.
2. **Section 2 — Closing `(IR-X)` in Purity Form for Non-Local Effective Actions & Trajectory `ExpClusters` Bridge.**
   - Prove **Lemma 2.1 (`64-PAIR-COCYCLE-PURITY-IDENTITY`)**: combine `Purity.lean` L51, `Stage4.lean` L111, `Stage3.lean` L224, and exact-marginal twist covariance (`X3-QP`) to express `purity Γ β u` as a ratio of 64-pair sums over $\mathbb{Z}_2$ electric-twist pairs $(e_1, e_2) \in (\{0,1\}^3)^2$ whose cut-and-glue temporal seams sit inside twist-free slabs of temporal radius $\lfloor u'/2 \rfloor - 1$.
   - Prove **Theorem 2.2 (`IR-X-PURITY-FROM-EFFECTIVE-BALL`)**: first complete, explicit-constant proof of `(IR-X)` directly outputting `purity Γ β u ≥ 457/625` for non-local polymer effective actions (which lack a transfer matrix and reflection positivity) across both the exponentially weighted single-link Dobrushin ball ($\beta_{\mathrm{IR}} < 2/9$) and the 8-link vertex-star ball ($\beta_{\mathrm{IR}} < \frac{\sqrt{37}-5}{3} \approx 0.36092$, without `Lemma SYM`), with explicit coarse time thresholds $u'_0$.
   - Prove **Theorem 2.3 (`TRAJECTORY-EXPCLUSTERS-MULTISCALE-BRIDGE`)**: explicit-constant $K(j)$-indexed multiscale covariance-clustering bridge along $\beta_{K(j)} \to \infty$ into `GapChain.Stage2.massGap_of_expClusters` (correcting the fixed-$\beta$ and unstated-constant defects noted by `Check 1909` F5).
3. **Section 3 — Exact Obstructions & Bounds on Order-One Middle-Band Mechanisms.**
   - **Theorem 3.1 (`LOCAL-REG-RARE-AND-CURVL-FLOOR`)**: prove the exterior-uniform local non-regularity lower bound for a single $3^4$ ternary cell at order-one/intermediate couplings $\beta \in (0, 20]$ (answering `Row 1907` Audit Item A10), proving unconditionally that small-field / `CURV-L` mark budgets fail throughout the order-one middle band.
   - **Theorem 3.2 (`AVERAGED-BLOCK-BG-SD-OBSTRUCTION`)**: exact harmonic/variational and Schwinger–Dyson analysis of `BG-SD-FLOW` for the calibrated exact-marginal polar cell-averaged block (`Row 1851` §d / `Row 1907` Audit Item A17), proving exact dispersion and positivity-width obstructions without invoking numerical twin assumptions.
   - **Theorem 3.3 (`SINGLE-STEP-STIFF-SOFT-PINCH`)**: quantify the exact tension between fine-fiber vacuum extensivity (`(G-k)` / `WELL` barrier) and coarse `(IR-X)` ball entry (`SMALL-ALPHA`) for single-step exact-marginal bridges across the middle band.
4. **Section 4 — Standalone Zero-Axiom Lean 4.36 Verification (`agy-middle/MiddleBandAgy.lean`) & Re-Run Suite.**
5. **Section 5 — Summary of Proved Statements vs. Open Middle-Band Crux & `RESULT:` Line.**

Status: Plan recorded; proceeding to Section 1.
