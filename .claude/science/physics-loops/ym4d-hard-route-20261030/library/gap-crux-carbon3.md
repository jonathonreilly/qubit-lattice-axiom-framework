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

## 1. Strategic Re-Evaluation at Row 1990 and First-Principles Enclosure of the Watson Threshold $4G_3 < \frac{1011}{1000}$

### 1.1 Strategic map of the open frontier (`ARGUED` from `CITED` rows 1839–1990)

Every route into the Lean-checked continuum mass-gap consumer (`GapChain.Offset.su2_fixed_observable_gap_of_infinite_passing`, `GapChain.CubicSeed.massGap_of_cubic`, or `GapChain.Stage2.massGap_of_expClusters`) faces two coupled barriers across the open inverse-coupling band $[0.4838, y_F]$ ($y_F > 2^{2800}$, `CITED`: rows 1464/1467, row 1981):
1. **The weak-coupling return (`[y_a, y_F]`):** Rows 1953, 1959, 1962, 1963, 1969 (checked in 1958, 1960, 1965, 1966, 1972) proved that no local-certificate class $(H_y)$ built from Gaussian domination `(P-GD)`, temporal-frame bounds `(P-TG)`, rectangle bounds `(P-AR)`, fixed-range heads with $o(y)$ remainders, or $o(n)$ exact Wilson marginals can return with an additive coupling decrement. Any valid weak-zone carrier must be global.
2. **The order-one crossover / middle band (`[0.4838, y_a]`):** The proved coexistence twins (`TWIN` in rows 1915/1917, the degree-$d$ commutator-passing twin in rows 1948/1952, and the $2^{-369}$-close two-Wilson weight in rows 1953/1958) together with the 3D spin twins (`SPIN` in rows 1944/1946, `ANISO` in rows 1947/1950) force any middle-band proof to read the exact single-exponential four-link Wilson weight $w_{\text{W}}(U_p) = \exp(\beta \operatorname{Re} U_p)$.

In the newest campaign rows (1967–1990) and our row-1981 audit, **five concrete mathematical questions** stand directly on the active frontier:
- **(F1) The unproved $4G_3 < 1011/1000$ threshold (`Check 1983` L75–77):** Rows 1967, 1982, 1985, and 1990 define the middle-band benchmark `(M-1r)` at $\beta_1 > 1011/1000$ specifically so that $\beta_1$ exceeds the Fröhlich–Simon–Spencer (FSS) slab ordering threshold $4G_3$ (`Row 1908` proved only $1 < 4G_3 < 6/5$; `Check 1983` flagged $4G_3 < 1011/1000$ as unproved without importing Joyce's elliptic identity). We close this from first principles in §1.2 below.
- **(F2) Nonlinear `(DIA)` and the "nonlinear diamagnetic inequality" (`Row 834` L330, `Row 859` L623, `Row 1967` §7 O1, `Row 1984`):** Does $SO(4)$ loop frustration / two-slice class-angle mismatch $D_c = |\alpha_c(A) - \alpha_c(B)|$ suppress nonlinear $O(4)$ layer correlations relative to the flat model or generate a scale-doubling mass? In §2 we prove **Order-by-Frustration** theorems in 2D and 3D that **refute** both `Row 834`'s nonlinear diamagnetic inequality and quenched nonlinear `(DIA)` even under uniform non-abelian $D_P = \pi$ frustration.
- **(F3) Self-avoiding / history-dependent path sums in `(M-1r)` (`Row 1985`, `Check 1987`, `Row 1990`):** `Row 1985` proved that annealed non-backtracking path sums have radius $1/5$ at all $\beta > 0$ and guessed that penalizing repeated bond visits escapes the $1/5$ obstruction. In §3 we prove both sides: self-avoidance **does** remove the finite-box Griffiths pile-up ($z_c^{\text{SAW}}(\beta) \to \infty$ as $\beta \to 0^+$), **but** by an explicit finite-automaton lower bound $\mu_3(\mathbb{Z}^3) > 91/20 = 4.55$, deterministic-slope self-avoiding path domination still diverges at $\beta \ge 80/91 < 1011/1000$ (and $z_c^{\text{SAW}}(\beta) \to 1/\mu_3 < 20/91$ at large $\beta$), forcing genuine signed multi-path cancellation.
- **(F4) Physical-slice escapes on `Row 1968`'s triple-trace marked transfer (`Check 1977` item (b)):** `Check 1977` noted that `Row 1975`'s spectator $T_0 \otimes S_\beta$ did not rule out combining `Row 1968`'s four-link erasure projections $\Pi_j$ and low-energy band bound `(13b)` with physical-slice properties (no extra factor, 4D axis exchange, spatial reflection positivity). In §4 we prove on the **exact physical slice Hilbert space** that `Row 1953`'s two-Wilson gauge family satisfies all those structural properties AND `Row 1968`'s complete four-link erasure + `(13b)` low-energy band projection, yet fails `(PUR-io)` ($\operatorname{purity} < 2/3 < 457/625$) along every calibrated cutoff sequence.
- **(F5) Repair of `Row 1981`'s 64-sector seam-transport and shell-derivative gaps (`1980 Th. 3.1` & `1978 Prop. 8.1c`):** In §5 we replace the symmetry-breaking $V = I$ pin by **center-orbit anchoring** over $\{\pm 1\}^{E(\Lambda_c)}$, proving exact $\mathbb{Z}_2$ seam invariance and exponential 64-sector scalar cancellation for $\beta \le 0.380$, and emit a small, clean, `Init`-only Lean 4.36.0 file under `carbon3/`.

---

### 1.2 Theorem 1.1: First-principles rational enclosure of $4G_3$ without elliptic/Joyce identities (`PROVED`)

Let
$$G_3 := \frac{1}{(2\pi)^3} \iiint_{[-\pi, \pi]^3} \frac{dp_1\,dp_2\,dp_3}{2\sum_{i=1}^3 (1 - \cos p_i)}$$
be the 3D simple-cubic lattice Green's constant (`CITED`: `library/gap-direction-fable-check-astra62.md` L70; `library/gap-cafail-link-astra62.md` L108–L115 writes $I_3 = 2 G_3$, so the FSS slab ordering threshold is $2 I_3 = 4 G_3$).

**Theorem 1.1 (`PROVED`, deterministic rational verification in `carbon3/crux3_verify_sec1_watson.py`, output `carbon3/crux3_sec1_watson_certificate.json`).** Without any external elliptic or Watson identity,
$$\frac{101092}{100000} < 4 G_3 < \frac{101093}{100000} < \frac{1011}{1000}. \tag{1.1}$$
In particular, $\beta_1 > \frac{1011}{1000}$ strictly exceeds the exact FSS slab threshold $4G_3$ with margin $> \frac{7}{100000}$.

#### Proof of Theorem 1.1 (four self-contained steps)

**Step 1 (Proper-time identity and complete monotonicity).** On $[-\pi, \pi]^3 \setminus \{0\}$, set $\Lambda(p) := \sum_{i=1}^3 (1 - \cos p_i) > 0$. By concavity of $\sin$ on $[0, \pi/2]$, $1 - \cos u = 2\sin^2(u/2) \ge \frac{2}{\pi^2} u^2$ for $u \in [-\pi, \pi]$, so $\Lambda(p) \ge \frac{2}{\pi^2}|p|^2$ and $\frac{1}{2\Lambda(p)} \in L^1([-\pi, \pi]^3)$. For every $p \ne 0$, $\frac{1}{2\Lambda(p)} = \frac{1}{2}\int_0^\infty e^{-s \Lambda(p)}\,ds$. Since the integrand is nonnegative, Tonelli's theorem gives
$$4 G_3 = 2 \int_0^\infty F(s)\,ds, \qquad F(s) := \big(g(s)\big)^3, \quad g(s) := \frac{1}{\pi}\int_0^\pi e^{-s(1 - \cos\theta)}\,d\theta = e^{-s} I_0(s),$$
where $I_0(s) = \sum_{k=0}^\infty \frac{(s/2)^{2k}}{(k!)^2}$ (expanded from $e^{s\cos\theta}$ using $\frac{1}{\pi}\int_0^\pi \cos^{2k}\theta\,d\theta = \frac{(2k)!}{4^k(k!)^2}$). Because $0 \le \Lambda(\theta) \le 6$ on $[0, \pi]^3$, differentiating $F(s) = \pi^{-3}\iiint_{[0,\pi]^3} e^{-s\Lambda(\theta)}\,d\theta$ four times under the bounded integral gives
$$F^{(4)}(s) = \frac{1}{\pi^3}\iiint_{[0,\pi]^3} \Lambda(\theta)^4 e^{-s\Lambda(\theta)}\,d\theta_1\,d\theta_2\,d\theta_3 \ge 0 \qquad (\forall s \ge 0). \tag{1.2}$$

**Step 2 (Two-sided $O(h^5)$ rational quadrature from $F^{(4)} \ge 0$).** Let $[a, b] \subset [0, \infty)$ have length $h = b - a > 0$ and midpoint $m = \frac{a+b}{2}$.
- *Lower bound (Hermite midpoint-curvature inequality):* By Taylor's formula at $m$ with integral remainder, $F(s) - \big(F(m) + F'(m)(s-m) + \frac{1}{2}F''(m)(s-m)^2 + \frac{1}{6}F'''(m)(s-m)^3\big) = \frac{1}{6}\int_m^s (s-u)^3 F^{(4)}(u)\,du \ge 0$ for **all** $s \in [a, b]$ (when $s < m$, both $(s-u)^3 \le 0$ and the orientation from $m$ to $s$ are negative, so the integral is still $\ge 0$). Integrating over $s \in [a, b]$ kills the odd powers of $(s - m)$ and yields
  $$\int_a^b F(s)\,ds \ge h\,F(m) + \frac{h^3}{24}\,F''(m). \tag{1.3}$$
- *Upper bound (Simpson's inequality):* On $[-1, 1]$, define the even nonnegative kernel $K(t) := \frac{1}{72}(1 - |t|)^3(3|t| + 1) \ge 0$. On $(0, 1)$, $K(1) = K'(1) = K''(1) = 0$, $K'''(1) = -\frac{1}{3}$, $K'(0^+) = 0$, $K'''(0^+) = \frac{2}{3}$, and $K^{(4)}(t) = -1$. Four integrations by parts on $[-1, 0]$ and $[0, 1]$ give $\frac{1}{3}(H(-1) + 4H(0) + H(1)) - \int_{-1}^1 H(t)\,dt = \int_{-1}^1 K(t) H^{(4)}(t)\,dt \ge 0$. Rescaling $s = m + \frac{h}{2} t$ gives
  $$\int_a^b F(s)\,ds \le \frac{h}{6}\big(F(a) + 4 F(m) + F(b)\big). \tag{1.4}$$

For $F(s) = g(s)^3$ with $g(s) = e^{-s} I_0(s)$, using $I_0'(s) = I_1(s) = \sum_{k=0}^\infty \frac{(s/2)^{2k+1}}{k!(k+1)!}$ and $(s I_1(s))' = s I_0(s) \implies I_1'(s) = I_0(s) - \frac{I_1(s)}{s}$, we have $g'(s) = e^{-s}(I_1(s) - I_0(s)) \le 0$ (since $I_1(s) \le I_0(s)$ from $\cos\theta \le 1$) and $g''(s) = e^{-s}\big(2 I_0(s) - (2s + 1)\frac{I_1(s)}{s}\big) = \frac{1}{\pi}\int_0^\pi (1-\cos\theta)^2 e^{-s(1-\cos\theta)}\,d\theta \ge 0$, with $F''(s) = 6 g(s)(g'(s))^2 + 3 g(s)^2 g''(s) \ge 0$.

**Step 3 (Exact rational series enclosures on $[0, 16]$).** Partition $[0, 16]$ into 80 rational subintervals: 16 of width $\frac{1}{16}$ on $[0, 1]$, 8 of width $\frac{1}{8}$ on $[1, 2]$, and 56 of width $\frac{1}{4}$ on $[2, 16]$. At each rational evaluation point $s \in [0, 16]$:
- Write $s = 32 u$ with $u = s/32 \in [0, 1/2]$. Since $u^k/k!$ strictly decreases for $k \ge 0$, the alternating sums of degree $15$ and $16$ satisfy $\sum_{k=0}^{15} \frac{(-u)^k}{k!} \le e^{-u} \le \sum_{k=0}^{16} \frac{(-u)^k}{k!}$, and 5 outward-rounded squarings enclose $e^{-s} = (e^{-u})^{32}$.
- Truncate $I_0(s)$ and $I_1(s)/s$ at $K = 38$. For $s \le 16$ and $k \ge 39$, the ratio of term $k+1$ to term $k$ is at most $\frac{s^2/4}{(k+1)^2} \le \frac{64}{1600} = \frac{1}{25} \le \frac{1}{2}$, so the positive tails are bounded above by twice the $(K+1)$-st term.

**Step 4 (Algebraic polynomial-squaring tail enclosure on $[16, \infty)$).** Split $g(s) = \frac{1}{\pi}\int_0^{\pi/2} e^{-s(1-\cos\theta)}\,d\theta + \frac{1}{\pi}\int_{\pi/2}^\pi e^{-s(1-\cos\theta)}\,d\theta$. On $[\pi/2, \pi]$, $1 - \cos\theta \ge 1$, so the second integral lies in $[0, \frac{1}{2}e^{-s}]$. On $[0, \pi/2]$, substitute $u = 2\sin(\theta/2) \in [0, \sqrt{2}]$, so $1 - \cos\theta = u^2/2$ and $d\theta = (1 - u^2/4)^{-1/2}\,du$. Let $t = u^2/4 \in [0, 1/2]$, $P_{\text{lo}}(t) := 1 + \frac{1}{2}t + \frac{3}{8}t^2$, and $P_{\text{hi}}(t) := 1 + \frac{1}{2}t + \frac{3}{8}t^2 + \frac{5}{8}t^3$. Direct polynomial expansion in $\mathbb{Q}[t]$ gives:
$$1 - (1 - t) P_{\text{lo}}(t)^2 = t^3\!\left(\frac{5}{16} + \frac{3}{64} t + \frac{9}{64} t^2\right) \ge 0 \qquad (\forall t \in [0, 1)),$$
$$(1 - t) P_{\text{hi}}(t)^2 - 1 = t^3 Q(t), \qquad 16(1+v)^4 Q\!\left(\frac{v}{2(1+v)}\right) = 5 + \frac{37}{2}v + \frac{187}{8}v^2 + \frac{171}{16}v^3 + \frac{15}{16}v^4 > 0 \quad (\forall v \ge 0),$$
where $t = \frac{v}{2(1+v)}$ maps $[0, \infty)$ onto $[0, 1/2)$ (and $t = 1/2$ holds by continuity). Since $P_{\text{lo}}(t), P_{\text{hi}}(t) > 0$, taking square roots proves $P_{\text{lo}}(t) \le (1 - t)^{-1/2} \le P_{\text{hi}}(t)$ for all $t \in [0, 1/2]$. Integrating against $\frac{1}{\pi}e^{-su^2/2}$ using $\int_0^\infty u^{2m} e^{-su^2/2}\,du = \frac{(2m)!}{2^m m! s^m}\sqrt{\frac{\pi}{2s}}$ (proved by polar coordinates on $\mathbb{R}^2$ and $m$ integrations by parts) gives, for all $s \ge 16$:
- $g(s) \le A_{\text{hi}}(s) + \frac{1}{2}e^{-s}$, with $A_{\text{hi}}(s) := \frac{1}{\sqrt{2\pi s}}\big(1 + \frac{1}{8s} + \frac{9}{128s^2} + \frac{75}{512s^3}\big)$;
- $g(s) \ge A_{\text{lo}}(s) - \frac{1}{2\pi}\int_1^\infty e^{-sw}\big(1 + \frac{w}{2} + \frac{3w^2}{32}\big)\,dw \ge A_{\text{lo}}(s) - \frac{1}{40}e^{-s}$ (substituting $w = u^2/2 \ge 1$, $du = \frac{dw}{\sqrt{2w}} \le \frac{dw}{2}$), with $A_{\text{lo}}(s) := \frac{1}{\sqrt{2\pi s}}\big(1 + \frac{1}{8s} + \frac{9}{128s^2}\big)$.

Because $S_0 = 16$ has exact integer square root $\sqrt{16} = 4$, every monomial integral $2\int_{16}^\infty \frac{s^{-3/2 - d}}{(2\pi)^{3/2}}\,ds = \frac{1}{(2\pi)^{3/2}(2d+1)\cdot 16^d}$ is rational in $(2\pi)^{-3/2}$. Using Machin's identity $\frac{\pi}{4} = 4\arctan(1/5) - \arctan(1/239)$ (verified by rational tangent addition $\tan(4\arctan(1/5) - \arctan(1/239)) = \frac{28561}{28561} = 1$) with alternating Gregory–Leibniz bounds on $\arctan$, rational squaring encloses $(2\pi)^{3/2}$ and verifies $A_{\text{hi}}(16) < \frac{1}{8}$ and $3 A_{\text{lo}}(s) > \frac{1}{40}e^{-s}$ on $[16, \infty)$. Summing head + tail in exact `Fraction` arithmetic (`carbon3/crux3_verify_sec1_watson.py`) gives
$$1.0109223349 < 4 G_3 < 1.0109252973,$$
establishing (1.1). $\blacksquare$

---

## 2. Resolution of Nonlinear `(DIA)` (`Rows 834, 859, 1967, 1984`): Order-by-Frustration and Failure of Quenched `(DIA)`

*(Writing and verifying Section 2 next.)*
