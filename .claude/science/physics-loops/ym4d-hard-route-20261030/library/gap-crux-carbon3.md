# gap-crux-carbon3: Attack on (PUR-io), (CUB-SEED), and Calibrated `ExpClusters` for 4D SU(2) Lattice Yang–Mills

Started: 2026-12-01T02:38Z (`date -u`), synced with `origin/claude/ym4d-hard-route` at commit `ee88345fa` merged onto `agy/ym4d-queue` (`6a06372d8`).
Research-stage working record. Every claim is labeled explicitly:
- **PROVED**: complete mathematical proof written in full here (any finite/rational computation used in a proof step is exact rational or outward-rounded interval arithmetic, deterministically rerunnable from scripts under `carbon3/`; Lean files under `carbon3/` are kept small, simple, `Init`-only without `native_decide` or `sorry`, and are NOT called Lean-checked until an external Lean 4.36.0 receipt confirms compilation).
- **CITED**: exact file, declaration/line, and `FINISH.md` row/check verdict cited.
- **ARGUED**: mathematical reasoning with an explicit unproved or unchecked step named.
- **GUESSED**: heuristic, numerical guide, or conjecture (never load-bearing in any proof).

**Credits.** The continuum-limit construction, calibrated cutoff flow, Peter–Weyl transfer operator, and kernel-checked consumer chain (`lean/gapchain/`) are the work of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), building on Tadeusz Bałaban's ultraviolet renormalization-group method. Prior rows in `FINISH.md` (through row 1989) are cited by row number and file.

---

## 0. Reading Log, Audit Baseline (Row 1981), and Directory Hygiene

### 0.1 Exact sources read from `origin/claude/ym4d-hard-route` (`ee88345fa`)

1. **Target and consumer declarations (CITED):**
   - `library/gap-purity-crux-card.md` L10–L33: `(PUR-io)` asks for one admissible odd $L \ge L_0$, calibrated $(M, g_0)$, and one $\ell > 0$ with $1024 \mid \ell$ such that `passingCutoffs L M g₀ ℓ` is infinite, where at $n = \ell L^k$, $u = n/512$, $\beta_k = \text{betaAt}(L, M, k, g_0)$,
     $$\operatorname{purity}(\Gamma, \beta_k, u) = \frac{\operatorname{Tr}(P_0 T^{2u})}{(\operatorname{Tr}(P_0 T^u))^2} \ge \frac{457}{625},$$
     consumed by `GapChain.Offset.su2_fixed_observable_gap_of_infinite_passing` (`lean/gapchain/GapChain/Offset.lean` L701) and `GapChain.Purity.su2_fixed_observable_gap_of_purity` (`lean/gapchain/GapChain/Purity.lean` L136).
   - `ym4d-term/GapChain/CubicSeed.lean` L144–L227 (row 1930, check row 1932): `(CUB-SEED)` (`CubicSeedAlong L M g₀ n₀ q K`) asks for even $n_0 > 0$ and $q \ge 256$ such that frequently along the witness sequence $K(j)$, with $N = n_0 L^{K(j)}$,
     $$\operatorname{cubicDefect}(\beta_{K(j)}, q, N) := q^4 \log Z_{\beta_{K(j)}}(N^4) - \log Z_{\beta_{K(j)}}((qN)^4) \le \frac{q - 1}{81},$$
     consumed by `GapChain.CubicSeed.massGap_of_cubic` (`CubicSeed.lean` L205) and `su2_fixed_observable_gap_of_cubic` (L214).
   - `lean/gapchain/GapChain/Stage0.lean` L228–L231 and `Stage2.lean` L588–L619: `(EC)` (`ExpClusters L K ν m`) asks for one physical rate $m > 0$ such that for every $Z \in \text{PositiveSpan}$, frequently in $j$, $\exists C \in \mathbb{R}$ with $\operatorname{latticeU}(\nu_j, Z, t) \le C e^{-m t}$ for all $t = (2n+1) L^{-K(j)}$, consumed directly by `GapChain.Stage2.massGap_of_expClusters`.
   - `lean/gapchain/GapChain/PurIo.lean` L172–L183, L348–L465: along any selected infinite set of cutoffs, `su2_fixed_observable_cutoffs_at_fixed_offset` supplies a fixed integer offset $r \in \mathbb{N}$ from first passage $J(j) + r = K(j)$ with asymptotic-freedom scaling $\beta_{K(j)} / (K(j) \log L) \to 11/(3\pi^2)$.

2. **Ledger and newest rows through 1989 (CITED):**
   - `FINISH.md` rows 1846–1990 (in full) and `library/gap-band-ledger-opus.md` L1–L260.
   - Cross-provider audit of our 2026-11-30 sessions (rows 1978–1980): `library/gap-agy1130-check-astra62.md` (row 1981).
   - Newest positive/obstruction rows 1967–1989: `library/gap-direction-fable.md` (row 1967) and check `library/gap-direction-fable-check-astra62.md` (row 1983); `library/gap-direction-astra62.md` (row 1968, check 1971); `library/gap-conj-astra62.md` (row 1969, check 1972); `library/gap-purity-mark-astra62.md` (row 1975, check 1977); `library/gap-m1-astra62.md` (row 1982); `library/gap-m1r-astra62.md` (row 1985, check 1987: all 40 claims HOLD); literature sweeps `library/gap-return-lit-luna.md` (1970), `gap-mark-lit-luna.md` (1976), `gap-dia-lit-luna.md` (1986), `gap-wide-lit-luna.md` (1988), `gap-oaimath-screen-luna.md` (1989).

### 0.2 Honest accounting of Row 1981 (`library/gap-agy1130-check-astra62.md`) and current proved baseline

Row 1981 audited every claim of rows 1978–1980 (`gap-crux-exercise-agy.md`, `gap-crux-ladder-agy.md`, `gap-crux-brainstorm-attack-agy.md`):
- **What HELD (CITED, row 1981):**
  - Terminal effective-action exits (`Theorem 8.1` of 1978, `Theorem 1.1` of 1979, `Theorem 2.1` of 1980) HOLD (with scale fix in `CruxLadderAgy.lean`, $v = 43/25$ at $0.478$–$0.4838$, and $N = 2^{40}$ period condition at $0.5065$). Moreover, row 1981's 346-file Lean suite (`ym4d-agy1130-check/q8_kernel.py`) kernel-verified the full recursive $8 \times 8$ finite-square Wilson margin $q_{\max} < 999/1000$ at $\beta = 2419/5000 = 0.4838$. Thus the wide-scope effective-action exit stands at $\beta_{\text{eff}} = 0.4838$ (planar periods $\ge 10$, others $\ge 6$, polymer radius $1/25600000$ in row-1912 norm (1) with common short terms/exempt bulk scalar) and height exit at $0.5065$ (planar periods $\ge 2^{40}+2$).
  - Conditioned-cap Term I (`1980 Th. 4.1`: $18/25$ single-buffer influence, all $\beta$), two-point island gluing (`1980 Th. 4.2`, with shell-2 count corrected to $5^4 - 3^4 = 544$ and $64k^3 + 16k$), and the 49-lasso action floor (`1980 Th. 4.3`) HOLD.
  - One-step cell-tree $L_c = 2$ blocking identity, 31-link conditioned fibre contraction to $\beta = 0.380$, and mixed-oscillation bound $0.100 \to 0.210$ (`1979 Th. 1.2`, `1980 Th. 3.2`) HOLD as strong-coupling one-step estimates.
  - Negative charged-gluon Hessian Rayleigh quotient $<-yf/2$ on BUMP (`1980 Th. 5.2`) HOLDS as a local curvature calculation on $1/(2\ell^2) \le f \le 1/9$ (using $\pi^2 < 10$; BUMP itself is not stationary on the interface).
- **What FAILED in rows 1978–1980 (CITED, row 1981 — will NOT be repeated):**
  1. *Term I / Term II cap reduction (`1980 §4`) FAILS:* conditioning on binary cap-exit indicators leaves continuous within-pattern island correlations (`Cov(E[F|H], E[G|H])`), lacks coarse localization (`1978 Th. 8.2` FAILS; `1978 Prop. 8.2b` FAILS for non-local triggers), has no transport from the bridge-pinned law to bare Wilson, and at $1 \le \beta \le 2$ bad links percolate across arbitrarily large squares with probability $> 1/2$ (`1981 §1` L47–L49).
  2. *64-sector pinned-scalar seam transport (`1980 Th. 3.1`) FAILS:* moving an electric seam transforms retained bridges away from $V = I$, so the pinned scalar cannot be equated across twisted sectors.
  3. *BUMP saddle purity implication (`1980 Th. 5.2`) FAILS:* local negative curvature at one background persists in 5D $SU(2)$ and supplies neither Wilson probability nor neutral joining control.
  4. *Lean bugs in 1979/1980:* `CruxLadderAgy.lean` hit recursion depth on a 769-element list literal and omitted a factor $D = 10000$ on two strip checks; `CruxAttackAgy.lean` had an unindented `match` arm at line 1143 and heavy `decide` calls. Any Lean file written here will use small modular definitions, flat arithmetic predicates, and zero large nested literals.

### 0.3 Directory hygiene note

`carbon3/` already contains 10 tracked files from `gap-step1-carbon` / check row 1875 (`Step1Foundations.lean`, `RECEIPT-Step1Foundations.md`, `verify_part{1,2,3}_*.py`, `verify_step4_lean_mirror.py`, `part{1,2,3}_results.json`, `step4_lean_mirror_results.json`). Every file created in this session under `carbon3/` uses the prefix `crux3_` (scripts/data) or `CruxCarbon3` (Lean) so that all prior files and earlier `agy-*` directories remain 100% untouched.

---

## 1. First-Principles Strategic Re-Evaluation at Row 1990

*(In progress — analyzing the exact mathematical bottleneck and formulating the attack steps before deriving.)*
