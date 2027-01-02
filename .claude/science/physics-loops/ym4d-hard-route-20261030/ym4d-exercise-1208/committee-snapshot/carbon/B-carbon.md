# Attacking 4D Yang–Mills Existence and Mass Gap (Phase B: Revised With the Research Record)

## 1. Choice of Target and What the 2,197-Row Research Record Changes

Reading the research record (`FINISH.md` rows 1–2197, `parts/gap.md`, `lean/gapchain/`, `library/gap-band-ledger-opus.md`, and `library/gap-crux-skeleton-combined.md`) transforms the strategic map in three fundamental ways. Several core instincts of Phase A—insisting on center-free mechanisms valid for $G_2, F_4, E_8$, keeping reflection positivity strictly on the bare lattice, warning against spectral-tail illusions in bootstrap truncations, and suspecting Griffiths–Pearce frustration in block-averaged actions—have already been independently proved in the repository. **Equally importantly, the record decisively refutes or supersedes three major parts of Phase A**:

1. **Subsequential UV existence and the finite-volume-to-continuum mass-gap consumers are already formalized in Lean 4**:
   - For $G = SU(2)$ in the centered $\mathrm{tr}(F^2)$ sector, the Sussman–Alpoge Lean release (replayed by the team in `row 1455`, faithfulness checked in `rows 1449–1453`, using only `propext`, `Classical.choice`, and `Quot.sound`) already kernel-verifies subsequential continuum existence (`su2_fixed_observable_continuum_limit`) along a calibrated least-root coupling sequence $\beta_K / (K \log L) \to \frac{11}{3\pi^2}$ (where the plaquette weight is $\exp[-\beta(1 - \frac{1}{2}\mathrm{tr}\,U_p)]$, so $\beta = 4/g_{\mathrm{std}}^2$), including Osterwalder–Schrader factorial growth, $O(4)$ Euclidean invariance, reflection positivity, non-vanishing two-point function $S_2 > 0$, positive fourth cumulant (non-Gaussianity), and component decomposition.
   - For arbitrary compact simple Lie algebras, OpenAI's public Lean release (`yang-mills-group/OpenAI-YM-20261028` at commit `3456e5e75`, 100,168 declarations across 9,457 modules; read in `rows 692, 2062, 2093`) constructs Wilson hierarchies for every closed unitary matrix group with simple real Lie algebra (covering all nine compact simple Lie algebra families, including $G_2, F_4, E_6, E_7, E_8$, in faithful unitary representations), yielding component Wightman theories (`W0–W3`), centered-stress-trace OS functions, and a power-bounded separated OPE—*without* a mass gap, without uniqueness of the infinite-volume limit (which remains a phase mixture), and without all-orders perturbative OPE coefficient matching.
   - On the infrared side, the repository's own Lean 4 chain (`lean/gapchain/GapChain/Stage2.lean`, `Final.lean`, `Offset.lean`, and `ym4d-term/GapChain/CubicSeed.lean` in `rows 1679–1691, 1930–1932`) already kernel-proves that a single finite-volume inequality along infinitely many calibrated cutoffs (`CubicSeedAlong` or `ExpClusters`) implies **both** `HasMassGap` and `HasUniqueVacuum` for the $SU(2)$ $\mathrm{tr}(F^2)$ continuum theory.
2. **Phase A's primary crossover route (uniform-in-$V$ conditioned fine-fluctuation contraction) and both Phase A backup tools (Bakry–Émery curvature on $S^3$ and bounded-window loop+RP SDP bootstrap) have already been mathematically killed in the record**:
   - Frustrated coarse configurations create strict pitchfork local maxima (`Theorem WELL` and `CHIMNEY-WELL`, kernel-checked in `rows 1753, 1757, 1763, 1789`) and induce lower-dimensional ordering (`rows 1139–1140`), refuting uniform-in-background block gaps; exterior-uniform walk/polygon contractions fail unconditionally for $\beta \ge 0.931$ (`rows 2133–2134`).
   - Global Bakry–Émery curvature $\inf_U \lambda_{\min}(\mathrm{Ric} - \mathrm{Hess}\,S)$ on $SU(2) \cong S^3$ equals $1 - 8\beta_W$ on an explicit staggered $2^4$ witness (`rows 812, 815, 2114`), turning negative past $\beta_W = 1/8$.
   - Bounded-window loop-equation + reflection-positivity + transfer-positivity SDP hierarchies are satisfied exactly by spatially center-twisted sectors (`Lemma D` of `row 2161`) with distinct analytic plaquette means (`row 2163`) and by gauge-randomized periodic pullbacks (`row 2156`), defeating any bounded local bootstrap template.
3. **Explicit finite-step interval bridging from weak to strong coupling is trapped in a proved double vise ($y_F > 2^{2800}$ vs. $10^{-137}$)**:
   - On the weak end, the Sussman–Alpoge release's floor $y_F$ is non-constructive/existential with proved lower bound $y_F > 2^{2800}$ (`rows 1464, 1467, 1847, 2094, 2124`), the sole explicit one-step Wilson bound requires $\beta \ge 2^{2^{41}}$ without iterating (`rows 1770, 1791–1792`), and fixed-range effective-action return classes are refuted by explicit $2^{-369}$-close two-Wilson phase-coexistence counterexamples (`rows 1953, 1958–1960, 1969, 1972`).
   - On the strong end, even after pushing bare $SU(2)$ Wilson Kotecký–Preiss convergence to $\beta_s = 0.816009490$ (`rows 2116–2187`), extending that KP proof to perturbed effective actions (`rows 2194, 2195, 2197`) tolerates single-cell non-Wilson perturbations of at most $10^{-137}$ at $\beta_0 = 0.7$ ($10^{-10451}$ at $\beta_0 = 0.816$), while weak-coupling RG outputs nonlocal background-field actions at $\beta_{\mathrm{eff}} \gg 2.5$ (`row 2195` Step 0).

### Revised Target Specification

Keep **4D pure $SU(2)$ Yang–Mills** as the primary proving ground for the open non-perturbative crossover theorem, **re-anchored around four explicit target decisions**:

1. **Construct Simply Connected Covers $\widetilde{G}$ First; Descend Locally to Quotients $G = \widetilde{G}/Z_0$ (`Node Q1`)**:
   Every compact connected simple Lie group has the form $G = \widetilde{G}/Z_0$ for $\widetilde{G}$ in the nine simply connected families ($SU(N)$, $\mathrm{Spin}(n)$, $Sp(n)$, $G_2, F_4, E_6, E_7, E_8$) and a finite central subgroup $Z_0 \subset Z(\widetilde{G})$. Because all local gauge-invariant curvature polynomials transform trivially under $Z(\widetilde{G})$, a gapped Wightman theory for $\widetilde{G}$ restricts on the closed span of its local curvature fields to a gapped Wightman theory for $G = \widetilde{G}/Z_0$ with gap $\ge \Delta(\widetilde{G})$ (`Q1a`), and matches the trivial flat $Z_0$-coboundary sector $[B] = 0$ on finite tori at every cutoff (`Q1b`, `rows 2045–2046, 2059 C3`). This avoids applying untwisted periodic partition-function tests directly to bundle-summed $SO(3)$ or $PSU(N)$ theories, where nearly degenerate magnetic 't Hooft twists produce a spurious floor $3(q^4 - 1)\log|Z_0| > \frac{q-1}{81}$ (`Q2`).
2. **Make Center-Free Untwisted Cubic Pressure Defect (`CubicSeedAlong` $\to$ `ExpClusters`) the Canonical Consumer; Permanently Retire `(PUR-io)` and Low-$\beta$ `EffKP` Landing Pads**:
   Aim all $SU(2)$ crossover work at **Theorem CUB** (`ym4d-term/GapChain/CubicSeed.lean`, `rows 1930–1932`):
   $$\Phi_q(\beta_{K_j}, N_j) := q^4 \log Z(\beta_{K_j}; N_j^4) - \log Z(\beta_{K_j}; (qN_j)^4) \le \frac{q - 1}{81} \qquad (q \ge 256,\ N_j = n_0 L^{K_j},\ n_0 \text{ even}),$$
   amplified by `row 2080`'s unconditionally proved universal sublevel contraction (for *every* compact simple group, *every* $\beta \ge 0$, and *every* $D \ge 3$, $d_q(D) := \Phi_q(\beta, D)/q^4 \le \frac{1}{1600} \implies d_q(2D) \le 1200\, d_q(D)^2 \le \frac{3}{4}d_q(D)$). Unlike `(PUR-io)`—which projects onto $\mathbb{Z}_2^3$ center-neutral states (nonexistent in $G_2, F_4, E_8$), uses aspect ratio $512$ (driving boxes across the 3D thermal deconfinement transition and requiring $m\ell \sim 12,000$ vs. $mN \sim 25\text{--}30$), and breaks fixed-side UV matching—$\Phi_q$ is **center-free, annealed (no boundary pins), isotropic, and controls both charged states and zero-Casimir neutral ($0^{++}$ glueball) states simultaneously**.
3. **Adopt the Wide Jaffe–Witten Target in Two Phased Layers ($SU(2)$ Narrow Gap First, Full All-Group Wide Algebra Second)**:
   Do not dilute the $SU(2)$ crossover effort before the core inequality falls, *and* do not declare victory short of Jaffe–Witten's full specification: (Layer 1) close the $SU(2)$ $\mathrm{tr}(F^2)$ mass gap and unique vacuum via `CubicSeedAlong` + the UV pressure carry; (Layer 2) lift to all nine simply connected $\widetilde{G}$ with renormalized local curvature-polynomial fields (`O1`, explicitly including $C$-odd operators such as $d_{abc}\mathrm{tr}(T^a F_{\mu\nu} T^b F_{\nu\rho} T^c F_{\rho\mu})$ for $SU(N \ge 3)$, $\mathrm{Spin}(4m+2)$, and $E_6$ where $\mathrm{tr}(F^2)$ is $C$-even), a conserved symmetric stress tensor (`O2`, supplying $O(4)$ invariance cleanly once exponential clustering holds via `R2`), and asymptotic-freedom short-distance OPE matching (`O3`).
4. **Keep Bare Wilson for $SU(2)$, With Two Calculated Action-Choice Options**:
   Bare Wilson $SU(2)$ plugs directly into `lean/gapchain/`. Keep two action options in reserve where mathematically advantageous: (i) **character-positive / heat-kernel weights** for $SU(N \ge 5)$ (`E3`), eliminating spurious Wilson cosine bulk transitions while preserving Osterwalder–Seiler positivity; and (ii) **tree/1-loop Symanzik $O(a^2)$-improved actions** if a crossover engine achieves between $\frac{1}{2}$ and $\frac{2}{3}$ of the 1-loop slope (see Section 2.2).

---

## 2. The True Shape of the Problem

With 2,197 rows of constructive deductions, formal verifications, and counterexamples on file, the true architecture of the Clay problem is no longer symmetric between UV and IR, nor is it a step-by-step numerical march from $\beta_K$ down to $\beta_s = 0.816$.

### 2.1 Why Step-by-Step Explicit RG Bridging (`Form B`) Misidentifies the Shape
At bare coupling $\beta$ (with $\beta = 4/g_{\mathrm{std}}^2$), the physical correlation length grows at the 1-loop asymptotic-freedom rate
$$\xi(\beta) \asymp \beta^{-\frac{51}{121}} \exp(\kappa_1 \beta), \qquad \kappa_1 := \frac{3\pi^2}{11} \approx 2.6917.$$
Attempting to run an explicit-constant UV renormalization group down to an explicit coupling $Y$ and then hand off to an effective-action cluster expansion fails at both joints:
- Where small-field analytical perturbation theory closes cleanly, $\beta$ is large ($\beta \ge 10$ physically, and $y_F > 2^{2800}$ in the Sussman–Alpoge Lean release), so $\xi(\beta) \gtrsim 10^{12}$ (or $e^{2^{2801}}$), ruling out finite-box quadrature.
- Where absolute polymer/walk cluster expansions converge ($\beta \le 0.816$ in `rows 2186–2187`, and inherently below the 1-slab 3D $O(4)$ transition $\beta_c \approx 0.936$ and crossover Fisher zeros $\mathrm{Re}\,\beta \approx 2.18$), single-cell non-Wilson terms must be tiny ($\le 10^{-137}$, `row 2197`), whereas any coarse-graining from weak coupling across $\beta \in [1, 3]$ generates $O(1)$ multi-plaquette and higher-character interactions.

### 2.2 The Asymptotic Two-Leaf Reduction (`Form A`: Lossy Bare Crossover + UV Difference Carry)
The decisive structural simplification—established conditionally in `Theorem T` (`rows 1332, 1335`) and sharpened to avoid fixed-side two-cutoff rates in `row 2079` (`route (b)`)—is that **no explicit weak floor $y_F$ and no effective-action KP landing pad are needed at all**.

Suppose UV renormalization flows from fine spacing $a_K = L^{-K}$ at calibrated bare coupling $\beta_K$ ($L^K \asymp e^{\kappa_1 \beta_K}$) down to a fixed, small weak terminal coupling at coarse spacing $L^{-k_T}$ (with $k_T$ fixed *after* the existential weak threshold is exceeded). Because dimension-4 operators are tuned to the same physical reference response and parity-odd $\mathrm{tr}(F\tilde{F})$ is forbidden by axis reflections, two cutoffs $N \ge K \ge k_T$ differ at the terminal weak scale only by dimension-$(4 + c)$ irrelevant remainders of size $O(L^{-(c - \nu)(K - k_T)})$ per unit terminal 4-volume, with $c = 2$ for standard Wilson (dimension-6 hypercubic operators) and $c = 4$ for $O(a^2)$ Symanzik-improved actions. On a physical 4-torus of side $\ell$, the 4-volume comparison error scales as
$$\ell^4 L^{-(c - \nu) K}.$$
Crucially, this error still vanishes as $K_* \to \infty$ **even if $\ell = \ell(K_*)$ grows exponentially with $K_*$**, provided $\ell(K_*) \le L^{\frac{c - \nu}{4} K_*}$—which corresponds on the fine lattice at cutoff $K_*$ to box sides up to
$$N(K_*) = \ell(K_*) L^{K_*} \le L^{\left(1 + \frac{c - \nu}{4}\right) K_*} \asymp \exp(r \kappa_1 \beta_{K_*}), \qquad r < 1 + \frac{c}{4} = \begin{cases} \frac{3}{2} & (c = 2,\ \text{standard Wilson}), \\ 2 & (c = 4,\ O(a^2)\text{-improved}). \end{cases}$$

Once a single reference cutoff $K_*$ achieves $\Phi_q(\beta_{K_*}, N_*) \le \tau$ inside that window ($N_* \le e^{r \kappa_1 \beta_{K_*}}$), `row 2079` freezes the physical box side $n_0 = q^2 n_*$ and uses the weak-coupling common-pressure-interval property `(10)` to propagate $\Phi_q(\beta_K, n_0 L^K) < \frac{q-1}{81}$ to **every** finer cutoff $K \ge K_*$.

```
                     WHOLE CLAY PROBLEM ARCHITECTURE (REVISED)
                     =========================================

  [Leaf 1: Bare-Lattice Lossy Crossover (M3-A, THE OPEN CRUX)]
     Prove on exact bare Wilson SU(2) tori (no RG polymers, no y_F):
     For beta >= beta_0, exists even N <= exp(r * kappa_1 * beta) with r < 3/2
     such that d_q(beta, N) = Phi_q(beta, N)/q^4 <= 1/1600.
                           │
                           ▼  (Row 2080: PROVED quadratic sublevel contraction, all G)
     6 doublings give Phi_q(beta_{K*}, 64 N*) << (q - 1)/81 at one late cutoff K*.
                           │
                           ├────◄── [Leaf 2: Weak-Coupling UV Pressure Carry (M2b / Row 2079 (10))]
                           │           Growing sides m >= h_K^5 d_K: PROVED (Rows 2070, 2075, 2193).
                           │           Remaining small terminal sides 1 <= m < h_K^5 d_K:
                           ▼           weak-coupling Balaban two-cutoff vacuum/seam match (OPEN, known kind).
     CubicSeedAlong holds at frozen physical side n_0 for ALL K >= K*.
                           │
                           ▼  (Theorem CUB + GapChain.Final: KERNEL-CHECKED in Lean 4)
     SU(2) Continuum Limit (Sussman-Alpoge Release, KERNEL Row 1455)
     acquires HasMassGap (Delta > 0) + HasUniqueVacuum (collapses phase mixture).
                           │
                           ▼  [Leaf 3: All-Group & Wide-Algebra Lift]
     Simply-connected covers G~ (OpenAI-YM-20261028 replay/bridge + CUB-UNIV(G~))
     + Composite/C-odd fields & Stress Tensor (O1-O3, R2) + Quotient Descent (Q1)
                           │
                           ▼
             Full Clay Millennium Target for All Compact Simple G
```

**True shape in one sentence**: For $SU(2)$, the entire Millennium Problem reduces to (1) **one bare-lattice statistical mechanics theorem** (`Leaf 1`) showing that the untwisted cubic free-energy defect $\Phi_q(\beta, N)$ becomes small before $N = \exp(\frac{3}{2}\kappa_1 \beta)$—equivalent to capturing strictly more than **two-thirds of the 1-loop asymptotic-freedom running rate** across the order-one crossover—paired with (2) **one weak-coupling UV counterterm/seam comparison** (`Leaf 2`) on small terminal boxes where every scale is already perturbative, followed by (3) lifting across the nine simply connected Lie families and descending to quotients (`Leaf 3`).

---

## 3. Where the Essential Difficulty Lies: Five Proved Mathematical Obstructions

The 2,197-row record replaces vague folklore about "strong coupling" with five sharp, mathematically proved obstructions. Every standard constructive toolkit—perturbative RG alone, cluster expansions alone, the 2026 2D $O(N)$ pinned-cell stiffness proofs, Bakry–Émery curvature, random-surface majorants, and loop-equation SDP bootstraps—collides with at least one of these five walls.

### 3.1 Wall 1: Absence of Non-Gauge Soft Twists and Rough-Pin Blowup
In two dimensions, the posted proofs of the $O(N \ge 3)$ mass gap (`OpenAI 2026-10`, `Ding–Huang–Yang arXiv:2611.04908`; read in `rows 1006–1010`) cross the crossover in a single bare-lattice theorem: global $SO(N)$ is a physical rigid symmetry, so rotating boundary spins smoothly across a cell of side $L$ costs at most classical Dirichlet energy $O(\beta)$ **uniformly over every boundary configuration**, while non-commutativity of $SO(N)$ generators produces a strictly positive logarithmic score-variance gain.

In 4D Yang–Mills, local gauge transformations cost zero action and move zero gauge-invariant observables (`Lemma TWIST`, `row 1013`), while pure Yang–Mills for $G_2, F_4, E_8$ has **no internal global symmetry whatsoever** (trivial center, no outer automorphisms). Direct ports of the 2D pinned-cell method fail by proved theorems:
- Every undressed non-gauge deformation on conditioned rough boundaries loses color alignment across the cell, paying a mass-like or area-growing start $\Theta(\beta N_t^2)$ instead of $\beta + O(1)$ (`Propositions B, B'`, `Theorem BH`, `Lemma CEN+` in `rows 1011, 1016, 1381`; `rows 2068/2074, 2077 (7), 2078 Theorem 2.2`).
- Unanchored symmetric two-wall Schrödinger-functional twists suffer Weyl-conjugate wall alignment, losing half their classical curvature even at $\beta \to \infty$ (`row 2068`, checked in `row 2074`).

### 3.2 Wall 2: Zero-Casimir Neutral ($0^{++}$ Glueball) Blindness (`Wall S2`)
This is the deepest surprise in the December record and was absent from Phase A. Moving a single spatial wall against an identity wall on a periodic box defines an anchor-free one-wall Schrödinger-functional stiffness $H_{1w}(N_t, T_n^3; \beta)$ that *does* achieve a clean bare start $H_{1w}(1, T_n^3; \beta) \le \beta$, exact $L$-slab sewing, and the full 1-loop Gaussian slope $g_1 \log L = \frac{11}{3\pi^2}\log L$ (`row 2078`, checked `HOLDS` in `row 2082`).

However, differentiating with respect to a boundary wall holonomy tests only **non-singlet electric boundary representations** ($1 - p_{00} \le \frac{2 b^2}{V} H_{1w}$, `row 2072 / check 2076`). **Excited wall singlets—the neutral $0^{++}$ glueball excitations—carry identically zero wall Casimir.** Physically and logically, chromoelectric flux confinement ($H_{1w}(R) \to 0$) does not by itself imply a mass gap: pure $SU(2)$ Yang–Mills coupled gauge-invariantly to a massless neutral scalar via $\mathrm{tr}(F^2)(\partial \phi)^2$ still drives $H_{1w}(R) \to 0$ exponentially while having power-law neutral $\mathrm{tr}(F^2)$ correlators and $\Delta = 0$. In the record, this exact neutral-sector blind spot (`Wall S2`) stopped six independent lines: pure stiffness exits (`rows 2072, 2076, 2082`), composite neutral-augmented monotones (`rows 2083, 2091`, shown circular/`R2`), electric-cut component bounds at $\beta = 4/5$ (`rows 2096–2102`, stopped by empty-cut vacuum subtraction), direct neutral decompositions at $\beta = 1$ (`row 2103`), subdomain polymer-density bounds (`row 2127`), and the $\beta = 9/10$ annealed integration-by-parts walk consumer (`rows 2135–2139`, stopped by the neutral shell staple-ratio covariance in `row 2139` eq. `(9)`).

### 3.3 Wall 3: Lower-Dimensional Ordering Under Conditioning Near $\beta \approx 0.77\text{--}1.01$
Every technique that freezes, conditions on, or takes a worst-case supremum over background fields, boundary pins, complementary link colors, or individual surface/walk moduli hits a **provable mathematical wall at or below $\beta \approx 1$**:
- **Bakry–Émery curvature on $SU(2) \cong S^3$**: An explicit staggered witness on $(\mathbb{Z}/2)^4$ gives $\inf_U \lambda_{\min}(\mathrm{Ric} - \mathrm{Hess}\,S) = 1 - 8\beta_W < 0$ for all $\beta_W > 1/8$ (`rows 812, 815, 2114`); block Bochner/curvature bounds fail past $\beta = 17/9$ (`rows 1812, 1819`).
- **Conditioned coarse blocks**: Frustrated coarse plaquettes create strict pitchfork local maxima (`Theorem WELL` and `CHIMNEY-WELL`, kernel-checked in `rows 1753, 1763, 1789`), and period-4 quaternion-conjugation backgrounds induce 2D $O(4)$ Peierls ordering (`rows 1139–1140`), refuting Phase A's uniform-in-$V$ block contraction.
- **Unsigned surface and exterior-uniform walk majorants**: Individual Cao–Park–Sheffield surface map moduli diverge as $(26/25)^V$ for all $\beta \ge 0.70$ (`rows 2160, 2162`); positive immersed strand-sheets without Haar vertex projectors diverge at $\beta = 0.55$ (`row 2111`); pointwise link/plaquette Walsh updates fail at $\beta_* \in \{0.7734, 0.8446, 0.8610\}$ (`rows 2108, 2110, 2112`); relaxed two-color walks diverge at $\beta_* \approx 0.8222$ (`rows 2120, 2128–2129`); rough-exterior splits fail on constant-flux $t = \pi/6$ Bloch fields at $\beta = 1$ (`rows 2130, 2132`); and **every exterior-uniform bound—even keeping exact compact vertex weights $2^s/(s+1)!$—diverges for all $\beta \ge 0.931$** because self-avoiding polygons in a flat exterior pay no revisit penalty and grow at certified bridge rate $\ge 4.4522 > 1/r(1) = 4.1633$ (`rows 2133–2134`).
- **Single-slice 3D $O(4)$ ordering**: On a unit-thickness slab $N_t = 1$ with flat walls, temporal links form the 3D $O(4)$ rotor model, which undergoes continuous symmetry breaking at $\beta_c^{\mathrm{3D\,O(4)}} \approx 0.936$ (`check 2074`, `row 2086`), explaining why single-slice raw-link mixing fails unconditionally above $4G_3 \approx 1.0109$ (`rows 1908, 1914`).

Crucially, the configurations that blow up exterior-uniform bounds (such as odd-center-parity winding polygons in `row 2133`) have **identically zero** Haar- and Gibbs-integrated weight. Crossing $\beta \ge 1$ requires **annealed 4D integration before taking norms**.

### 3.4 Wall 4: Blindness of Positivity/Bootstrap Tools and the Counterexample Twin Zoo
Standard non-perturbative inequalities—Osterwalder–Seiler reflection positivity, 4D chessboard estimates, Fröhlich–Simon–Spencer Gaussian domination (`row 1949/1954`), pressure-derivative identities (`row 1941/1943`), and bounded loop-equation + RP Gram hierarchies—cannot prove the gap alone because they hold verbatim for rigorous counterexample twins built in the repository:
1. **4D compact $U(1)$ at weak coupling**: massless Coulomb phase; shares RP, chessboard, and Gaussian domination.
2. **3D $O(4)$ spin model (`Theorem SPIN`, `rows 1944, 1946`)**: shares the $S^3$ target, 1-link staple identity, and fold inequalities, yet has $\Phi_q$ bounded away from zero for $\beta \ge 13$.
3. **$2^{-369}$-close two-Wilson 4D $SU(2)$ gauge weight (`rows 1953, 1958`; also `TWIN` in `rows 1948, 1952`)**: an exact gauge-invariant, reflection-positive single-plaquette $SU(2)$ action matching Wilson's Lie bracket, head slope, and tail decay within uniform distance $2^{-369}$ that undergoes **first-order phase coexistence** at large $\beta$ and fails `CubicSeed`.
4. **Center-twisted bootstrap mixtures (`rows 2156, 2161, 2163`)**: spatially center-twisted sectors solve every bounded local loop + RP + transfer-positivity SDP template (`Lemma D`, `row 2161`) with distinct analytic plaquette expectation (`row 2163`), so convex mixtures exhibit non-decaying connected correlations while satisfying every local bootstrap constraint.
5. **Conformal-window gauge theories (`Fable R5`)**: share $G = SU(2)$, 4D gauge invariance, and the exact 1-loop asymptotic-freedom sign, yet flow to a massless IR fixed point because fermion determinants break positive real measure weights at $O(1)$ coupling.

### 3.5 Wall 5: Two Quantitative Traps in Analytic Continuation and Free-Reference Shells
Combining theorems proved late in the record exposes two subtle quantitative traps that rule out appealing shortcuts:

1. **Why bare Fisher-zero analytic continuation from $\beta = 0$ fails `IR-LOSSY`**:
   By `Lemma A` (`row 2142`, checked `HOLDS` in `rows 2152, 2154`), $\Phi_q(z; N) = O(z^N)$ at $z = 0$, so zero-freeness of $Z(z; N^4)$ and $Z(z; (qN)^4)$ on a variable-width domain $\{x + iy : |y| < \delta(x)\}$ around $[0, \beta]$ certifies `CubicSeed` above box size
   $$N(\beta) \gtrsim H_\rho \asymp \exp\!\left(\frac{\pi}{2}\int_0^\beta \frac{dx}{\delta(x)}\right).$$
   Under asymptotic freedom, each coarse-graining doubling shifts complex $\beta$ horizontally by $\Delta\beta = \frac{11\log 2}{3\pi^2} \approx 0.2575$, translating the crossover Fisher zeros near $z_{\mathrm{cross}} \approx 2.18 \pm 0.19i$ (`row 2153`, Denbleyker–Meurice) horizontally along $|\mathrm{Im}\,z| \approx 0.19$ for all $\mathrm{Re}\,z \ge 2.2$ on large tori. Because
   $$\frac{\pi}{2 \cdot 0.19} \approx 8.27 > \frac{3}{2}\kappa_1 = \frac{9\pi^2}{22} \approx 4.04 \quad (\text{and } > 2\kappa_1 \approx 5.38),$$
   **even an oracle proof of maximal zero-freeness on $[0, \beta]$ yields $N(\beta) \sim e^{8.3\beta}$, missing `IR-LOSSY`'s $e^{4.04\beta}$ carry window by more than a factor of two in the exponent.**
2. **Why coupling-independent shell references in `Form L` secretly force $r_0 \gtrsim 10^{10}$ shells**:
   In `row 2045` eqs. `(6)–(7)`, open-cube Schatten-$S_{16}$ residuals square-sum via Ricard–Xu martingale smoothness: $\|B - \tau_{\le J}^{1/16}\|_{16}^2 \le \|B_0 - \tau_0^{1/16}\|_{16}^2 + 15 \sum_{s > r_0} \|D_s\|_{16}^2$. However, if $\tau_s$ is a free/Haar reference, the 1-loop interaction leaves a harmonic term $\|D_s\|_{16} \sim A_0 / s$, so $15 \sum_{s > r_0} \|D_s\|_{16}^2 < \epsilon_*^2/4 \approx 2 \times 10^{-9}$ forces **$r_0 \gtrsim 10^{10}$ dyadic shells** ($2^{10^{10}}$ scale ratio!), making direct finite-matrix enclosure of `M3-L3` from $r_0$ impossible unless $\tau_s$ absorbs the dimension-4 running action to restore geometric shell decay $O(2^{-\eta s})$.

---

## 4. Which Routes to Take and Why

To solve the full Clay problem—not publish partial strong-coupling records—we should adopt the **Form A (`IR-LOSSY` + UV Carry) macro-architecture** of Section 2.2 and concentrate 100% of effort on **one constructive UV/all-group spine** (`Track I`, ~25% capacity) and **two orthogonal non-perturbative crux routes** (`Track IIA` at ~40% capacity and `Track IIB` at ~35% capacity), each engineered specifically to bypass `Wall S2` and the $\beta \approx 1$ conditioning barrier.

### 4.1 Track I (~25% Capacity): Close the Constructive UV Carry (`Leaf 2`) and All-Group Spine (`Leaf 3`)
This track uses known constructive RG and formalization methods to ensure that the moment a bare-lattice `IR-LOSSY` bound is proved, the full theorem closes without remaining gaps:
1. **Close the small-terminal-side two-cutoff comparison (`row 2075` `(J)` $\implies$ `row 2079` `(10)`)**:
   `Rows 2070, 2075, 2079, 2193` already proved `route (b)` (freezing $n_0 = q^2 n_*$ from a single reference exit) and closed the growing-side range $m \ge h_K^5 d_K$. On the remaining range $1 \le m < h_K^5 d_K$, every scale from $L^{-K}$ to $L^{-k_T}$ stays inside the weak-coupling regime. Prove `(J)` there by establishing two-cutoff difference contraction $O(L^{-(2-\nu)(K-k_T)})$ for the field-independent vacuum counterterms (`CA-III §9.5` / `Opus M2.b`) together with topological-sector-preserving seam refilling + chessboard bounds on rough seam cells (`Opus M2.c`). First check `OpenAI-YM-20261028`'s internal weak-coupling reset and normalization modules beyond the top-level interfaces read in `row 2093` so nothing already formalized is reinvented.
2. **Evaluate the $O(a^2)$ Symanzik Window Widener (`r < 3/2` $\to$ `r < 2`)**:
   Determine cleanly whether a 2-step reflection/transfer-positive $O(a^2)$-improved action (`c = 4`, cancelling dimension-6 tree/1-loop lattice artifacts) integrates cleanly with `Theorem CUB` and `M2b`. Widening the `IR-LOSSY` exponent window from $f > \frac{2}{3}$ of 1-loop running to **$f > \frac{1}{2}$ of 1-loop running** provides massive insurance if a non-perturbative crux step captures e.g. $0.55\text{--}0.65$ of the 1-loop slope (as happened in 2D $O(3)$, which captured $1/2$).
3. **Background Replay of `OpenAI-YM-20261028` + Lean Formalization of `CUB-UNIV(G~)` and `Q1`**:
   Run the multi-day Lean 4.32.0 replay of `OpenAI-YM-20261028` (`9,457` modules, deferred in `row 2062`) as a background process on Machine 1, while formalizing `CUB-UNIV(G~)` (general-$G$ `Theorem CUB` + `row 2080`'s general-$G$ quadratic contraction) and simply-connected-to-quotient local vacuum descent `Q1` (`rows 2045–2046, 2059 C1/C3`).

### 4.2 Track IIA (~40% Capacity, Primary Crux Route 1): Action-Dressed Open-Cell Schatten-$S_{16}$ Renormalization (`Upgraded Form L`)
Among all crossover proposals in the record, the open-cell Schatten-$S_{16}$ tensor route (`rows 2045, 2066, 2069, 2073`), once upgraded to eliminate the harmonic $(1+r)^{-1}$ trap of Section 3.5(2), has the strongest structural properties:

- **Why it evades every proved obstruction**:
  1. *Zero `Wall S2` blind spot*: The open-cube operator $T_x = W_x^-(\sigma_x^{1/16} + E_x)W_x^+$ carries **all** boundary channels—both non-singlet electric fluxes and $0^{++}$ scalar glueball singlets—and $\|E_x\|_{S_{16}} \le \frac{1}{100(D+1)}$ implies exponential decay of *all* connected local correlations (`ExpClusters`) directly via 16-color Schatten Hölder + rooted Kotecký–Preiss (`row 2045` eqs. `(1)–(5)`).
  2. *No $-\log Z(V)$ Griffiths–Pearce singularity (`Theorem WELL`) and no worst-case pin ceiling (`K1`)*: Because `Form L` operates **linearly on the density tensor $T_x$** in $\sigma_x$-weighted $L^{16} / S_{16}$ norm rather than taking $-\log \int K(V,U)e^{-S(U)}dU$ at each scale, frustrated boundary configurations where $T_x$ is exponentially small contribute negligibly to $\|E_x\|_{S_{16}}$ instead of blowing up an effective-action logarithm.
  3. *Exact boundary gauge-mode elimination already proved (`row 2073`)*: `Row 2073` constructed an exact Haar-preserving multiscale shared vertex-frame tree disintegration $(K_v, \widehat{L}_e, \widehat{C}_{vw})$ on shared cube boundaries for which free, linear, and nonlinear vertex-gauge residuals vanish **identically** at every coupling, leaving only small gauge-covariant boundary loops $\widehat{L}_e$ (length $\le 11$) and coarse edges $\widehat{C}_{vw}$.
  4. *Center-free and action-selective*: Works identically on every compact simple $\widetilde{G}$, and distinguishes Wilson $SU(2)$ from `row 1953`'s $2^{-369}$-close two-Wilson coexistence model because coexisting phases produce a rank-2 retained operator $B_0$ (failing $\|B_0 - \tau_0^{1/16}\|_{16} \le \epsilon_*/2$).

- **How we upgrade `Form L` to beat the $r_0 \sim 10^{10}$ trap**:
  Instead of using a free/coupling-independent shell reference $\tau_s$ (which leaves $O(g_s^2) = O(1/s)$ in $D_s$), dress the conditional shell map $\Pi_s$ in `row 2073`'s loop coordinates $(\widehat{L}_e, \widehat{C}_{vw})$ with the **local dimension-4 perturbative coarse Wilson/heat-kernel density at running coupling $g_s^2$**. Because the dimension-4 marginal action matches across $s \to s-1$, the inter-shell martingale difference $D_s$ comes strictly from **dimension-6 irrelevant lattice remainders** of size $O(2^{-2s} g_s^2)$, restoring **geometric decay $\|D_s\|_{S_{16}} \le A_0 2^{-\eta s}$** ($\eta \ge 1$). That collapses the UV square-sum cutoff from $10^{10}$ shells to **$r_0 \approx 15\text{--}20$ shells** ($\beta_{\mathrm{eff}}(r_0) \approx 4\text{--}6$), from which a tractable number ($\sim 5\text{--}8$) of coarse open-cell tensor-network compressions (`M3-L2, M3-L3`) reaches the physical scale $b \approx 2\xi$, where finite-rank rational matrix bounds $\operatorname{Tr}[(C^*C)^8] \le (\epsilon_*/2)^{16}$ can be proved and kernel-checked in Lean 4.

### 4.3 Track IIB (~35% Capacity, Primary Crux Route 2): Multi-Octave Moving-Coulomb-Frame Step Scaling of $H_{1w}$ With a Gate-First Neutral Bridge
Track IIA compresses open-cell operators; Track IIB is an orthogonal, purely analytical **Lie-bracket step-scaling attack** on `IR-LOSSY`, redesigned around the two exact failure points uncovered in `rows 2060–2091`:

1. **Gate-First Attack on the Neutral Exit (`Wall S2`, `check 2076` Option (ii))**:
   Before spending further effort on stiffness step-scaling, attack `Wall S2` directly at the exit scale $R$: in **pure isotropic Wilson $SU(2)$** (with *no* uncoupled spectator factor), if the one-wall stiffness $H_{1w}(R, T_R^3; \beta) \le h_{\mathrm{exit}} \ll 1$ holds across all six coordinate-plane orientations of an $R^4$ block, coarse non-singlet Wilson holonomies on scale $R$ are near-Haar disordered. Test and prove whether combining six-orientation $H_{1w}(R) \le h_{\mathrm{exit}}$ with pure-Wilson Schwinger–Dyson / Bianchi identities implies two-replica central-plaquette mixing (`row 2072` eq. `(11)` / `row 2080` eq. `(9)`), which `check 2076` confirmed suffices for `CubicSeed` across **all** neutral and charged sectors.
2. **Multi-Octave ($L = 16$ or $32$) Moving-Coulomb-Frame Variational Step for $H_{1w}$**:
   `Row 2090` killed *only* the $L = 2$ ($a = 1 \to 2$) 1-slice constant-ramp + local-commutator trial velocity, because a 1-slice spatially rigid rotation conjugates spatial plaquettes $X_p \mapsto e^{th} X_p e^{-th}$ at an $O(1)$ lattice UV cost $M/2 \approx 1.36$ (`row 2090` eq. `(2)`), overwhelming the single-octave logarithm $g_1 \log 2 \approx 0.2575$—even while Monte Carlo on $4^3$ confirmed the true Wilson decrement is strictly positive ($D = +0.30, +0.44, +0.35, +0.32$ at $\beta = 1, 2, 4, 8$).
   In Track IIB, step across **large aspect ratios $N_t \to L N_t$ ($L \in \{16, 32\}$)** using a **multi-slice moving-block-Coulomb harmonic velocity field** (`row 2060` Design II, whose exact Gaussian screen captured **$\frac{8}{11} g_1 \log L \approx 0.727\, g_1 \log L > \frac{2}{3} g_1 \log L$**, while giving $0$ for 4D $U(1)$, no $\log L$ in 5D, and the exact 2D $O(4)$ gain $1/\pi$ on thin slabs) decomposed across Fejér frequency shells (`row 2045` eq. `(8)`), pricing rare rough plaquettes in expectation via proved Gaussian domination (`row 1949/1954`). Because boundary/UV contact penalties remain $O(1)$ while the paramagnetic bracket variance grows as $\frac{8}{11} g_1 \log L$, large $L$ clears the net threshold $\frac{8}{11} g_1 - \frac{C}{\log L} > \frac{2}{3} g_1$ (`check 2059` C15).

### 4.4 Reformed Resource Deployment (Correcting the Campaign's Failure Modes)
The owner's diagnosis in `row 2196`—that tightly scripted micro-briefs over-constrained the models and chased proxies—is borne out across `rows 1984–2195`. Deploy your multi-provider AI roster, two machines, and Lean 4 under four strict operating rules:

1. **Goal-Anchored Autonomous Campaigns Instead of Micro-Prescribed 6-Hour Ansätze**:
   Give an authoring model the **target theorem** (e.g., geometric shell decay $\|D_s\|_{16} \le A_0 2^{-\eta s}$ in Track IIA, or the neutral-exit implication in Track IIB), the **checked `Must-Avoid` list** with exact quantifiers (`rule 12(g)`), and **Machine 2 numerical access** to test its own intermediate ansätze in 5 minutes—never locking a brief onto a single unscreened local formula like `row 2090`'s $a=1 \to 2$ ramp.
2. **True Cross-Provider Adversarial Separation (Constructor vs. Breaker vs. Formalizer)**:
   - *Constructor (Provider A)*: Develops the proof + exact symbolic/rational scripts.
   - *Adversarial Breaker (Strictly Provider B)*: Paid to break the proof using (a) the Twin Suite ($4D\ U(1)$, $3D\ O(4)$ `SPIN`, `row 1953`'s two-Wilson coexistence weight, uncoupled neutral spectators, twisted sectors), (b) independent scratch code (never importing the author's scripts, which caught `row 2092`'s $2^d$ $S^3$ Wick bug and missing Class W polymer in `rows 2107, 2115`), and (c) Riemannian counterexample optimization on $(S^3)^{|E|}$.
   - *Shared-context hygiene*: Periodically run one "clean-room" check with *only* the self-contained mathematical note in standard terminology (zero repository jargon), preventing correlated multi-model blind spots (`row 2088` §3.5).
3. **Two-Machine Division of Labor**:
   - *Machine 1 (Mac mini — Lean 4 Kernel & Certified Rational Arithmetic)*: Dedicated to `GapChain` / `CubicSeed` / `Q1` / `CUB-UNIV` formal proofs, background replay of `OpenAI-YM-20261028`, and memory-capped (`-M 5000`) kernel replays of exact rational enclosures.
   - *Machine 2 (Laptop / GPU Lab — Fast Falsifiers & SVD/Variational Guides)*: Runs 10-minute pre-proof gates: open-cell tensor SVD/$S_{16}$ spectrum measurements (`Track IIA`), multi-slice $H_{1w}$ variational Gram optimizations on $4^3 \times 16$ (`Track IIB`), and adversarial counterexample searches on $SU(2)$ vs. $U(1)$.
4. **Honest Lean 4 Accounting**:
   Distinguish sharply between **structural Lean theorems** (`GapChain`, `Theorem CUB`, `row 2073`'s tree-frame measure invariance, `row 2045`'s Ricard–Xu $S_{16}$ bound) and **arithmetic-only `decide` receipts**. Never build an arithmetic certificate in Lean until a second provider has verified the hand reduction that generates the polynomial/rational inequality (`lesson of rows 2092/2107`).

---

## 5. First Concrete Steps

Execute these five concrete, falsifier-gated steps across Machine 1, Machine 2, and cross-provider Constructor/Breaker pairs. They are ordered so that hidden mathematical obstructions in Track IIA and Track IIB surface immediately—before heavy proof or Lean engineering begins.

### Step 1 (Track IIA Gate — Machine 2 + Constructor/Breaker Pair, Runs 1–3): Test Geometric Shell Decay and Open-Cell $S_{16}$ Compression in `Row 2073`'s Loop Coordinates
Test whether `Upgraded Form L` clears the $r_0 \sim 10^{10}$ harmonic-sum trap of Section 3.5(2) and achieves tractable finite-rank crossover compression:
1. **Symbolic 1-loop / cubic-vertex martingale calculation**: In `row 2073`'s exact shared vertex-frame loop coordinates $(\widehat{L}_e, \widehat{C}_{vw})$—where gauge-flip residuals already vanish identically—replace the free reference density $\tau_s$ with the local running-coupling coarse Wilson/heat-kernel density $\tau_s(g_s)$ and compute the conditional shell difference $D_s = B_s - B_{s-1}\otimes \tau_s^{1/16}$. Verify whether matching the dimension-4 marginal action cancels both the $O(g_s)$ cubic-gluon term and the $O(g_s^2) = O(1/s)$ 1-loop harmonic term, leaving **geometric dimension-6 decay $\|D_s\|_{S_{16}} \le A_0 2^{-\eta s}$** ($\eta \ge 1$, dropping $r_0$ to $\le 20$ shells).
2. **Numerical open-cell $S_{16}$ singular-spectrum diagnostic on Machine 2**: On $2^4$ and $4^4$ open cells, measure the retained operator singular values and Schatten-$S_{16}$ residual $\|B_0 - \tau_0^{1/16}\|_{S_{16}}$ as a function of retained boundary rank $N$ for **4D $SU(2)$ across $\beta \in [1.2, 2.8]$** versus **4D compact $U(1)$ at $\beta = 1.5 > \beta_c^{U(1)}$** (where massless photons must prevent contraction).
- **Deliverable**: Exact symbolic verdict on $O(2^{-\eta s})$ shell decay plus quantitative rank-vs.-residual curves separating 4D $SU(2)$ from 4D $U(1)$.

### Step 2 (Track IIB Gate 1 — Machine 2 + Cross-Provider Pair, Runs 1–2): The Pure-Wilson Neutral-Exit Decision (`Wall S2` Gate)
Do **not** launch another $H_{1w}$ step-scaling proof until `Wall S2` (`check 2076` Option (ii)) is tested directly on pure isotropic 4D Wilson $SU(2)$:
- On Machine 2, run adversarial Riemannian optimization over boundary link configurations $\xi, \xi'$ on $4^4$ and $6^4$ pure $SU(2)$ Wilson cubes across $\beta \in [0.8, 2.4]$ to test whether six-orientation small one-wall stiffness $H_{1w}(R, T_R^3; \beta) \le h_{\mathrm{exit}}$ forces contraction of the central plaquette expectation difference $|\mathbb{E}_\xi[X_P] - \mathbb{E}_{\xi'}[X_P]|$ (`row 2072` eq. `(11)` / `row 2080` eq. `(9)`), where no uncoupled $\mathbb{Z}_2$ spectator exists.
- In parallel, attack the exact pure-Wilson analytical link from six-orientation $H_{1w}(R) \le h_{\mathrm{exit}}$ + Bianchi/Schwinger–Dyson equations to coarse neutral mixing.
- **Deliverable**: Either a verified pure-Wilson neutral-exit theorem (unlocking Step 3), or an explicit pure-Wilson counterexample/obstruction that closes boundary-stiffness routes permanently in Week 1.

### Step 3 (Track IIB Gate 2 — Machine 2 + Constructor, Runs 3–4, Conditional on Step 2): Multi-Octave ($L = 16$) Moving-Coulomb-Frame Variational Bound for $H_{1w}$
If Step 2 clears `Wall S2`, fix `row 2090`'s $L=2$ lattice-contact failure by moving to multi-octave aspect steps $N_t \to L N_t$ ($L = 16$, $N_t \ge 2$, spatial $n \ge 4$):
- Evaluate on Machine 2 ($4^3 \times 16$ at $\beta \in \{1, 2, 4, 8\}$) the exact variational Gram matrix $Q_{XY}$ and score vector $b_X$ (`row 2090` framework) for `row 2060` Design II's **multi-slice moving-block-Coulomb harmonic velocity** + Fejér-shell commutator currents $C^{(k)}$.
- Confirm numerically that spreading the covariant ramp across $16 N_t$ slices keeps spatial-plaquette and Haar-divergence costs $O(1)$ while growing the score saving as $\frac{8}{11} g_1 \log 16 \approx 0.749 > \frac{2}{3} g_1 \log 16 \approx 0.687$ (and far above the $O(a^2)$-improved threshold $\frac{1}{2} g_1 \log 16 \approx 0.515$, which widens the per-step slope margin nearly fourfold from $\frac{2}{33} g_1$ to $\frac{5}{22} g_1$), then prove the analytical bound uniformly in $n \ge 4$.

### Step 4 (Track I — UV Carry Closure, Runs 1–4): Deep-Read `OpenAI-YM-20261028` UV Modules and Prove Small-Side `(J)` (`Rows 2075, 2079, 2193`)
Close `Leaf 2` so that `Form A` (`IR-LOSSY` $\implies$ `SU(2)` mass gap & unique vacuum) becomes completely unconditional:
1. Start the background Lean 4.32.0 kernel replay of `OpenAI-YM-20261028` (`9,457` modules, `row 2062`) in an isolated scratch directory on Machine 1, while doing a targeted deep read of its internal `YM/UVNext/` and `YM/SectorNext/` modules (beyond `row 2093`'s top-level scan) for reusable two-cutoff counterterm lemmas.
2. Prove the remaining small-terminal-side two-cutoff comparison $1 \le m < h_K^5 d_K$ (`(J)` of `rows 2075, 2193`, where all scales are weak), completing `row 2079`'s common-pressure-interval property `(10)`.
3. Check whether a 2-step transfer-positive $O(a^2)$ Symanzik bare action (`c = 4`) integrates cleanly with `Theorem CUB` + `(10)` to widen the `IR-LOSSY` window from $r < \frac{3}{2}$ ($f > \frac{2}{3}$) to $r < 2$ ($f > \frac{1}{2}$).

### Step 5 (Track I — Machine 1 Lean 4 Spine, Runs 2–5): Kernel-Verify `CUB-UNIV(G~)`, `Row 2080` `(1)`, and Quotient Descent `Q1`
Generalize `CubicSeed.lean`, `row 2080`'s general-$G$ quadratic sublevel contraction $d_q(D) \le \frac{1}{1600} \implies d_q(2D) \le 1200\, d_q(D)^2$, and simply-connected-to-quotient local vacuum descent `Q1` (`rows 2045–2046, 2059 C1/C3`) in Lean 4 on Machine 1, locking in the center-free infrared consumer spine for all nine compact simple Lie families.

---

## 6. How We Would Know Early That a Route Is Wrong

Enforce seven objective, pre-registered kill criteria—each designed to fire in 1–3 runs rather than after 50 wrapper iterations:

1. **Persistent $O(1/s)$ Harmonic Shell Residual in `Upgraded Form L` (Kills Finite-Step Crossover Enclosure in Track IIA)**:
   If Step 1a shows that even after dressing $\tau_s$ with the local dimension-4 running action in `row 2073`'s shared vertex-frame coordinates, open-boundary two-loop terms leave $\|D_s\|_{S_{16}} \ge c / s$ ($c > 0$), then $r_0 \gtrsim \epsilon_*^{-2} \sim 10^{9}$ shells is forced (`Section 3.5(2)`). Kill finite-step matrix discharge of `M3-L3` immediately; only an all-scale analytical RG contraction could remain.
2. **Intractable Retained Rank $N \gg 10^4$ in Open-Cell $S_{16}$ Spectrum (Kills CAP Matrix Squaring in Track IIA)**:
   If Step 1b shows on $4^4$ open $SU(2)$ cells at $\beta \in [1.8, 2.5]$ that $\|B_0 - \tau_0^{1/16}\|_{S_{16}} < \frac{1}{100(D+1)}$ requires retained rank $N \gg 10^4$ (where exact rational $\operatorname{Tr}[(C^*C)^8]$ requires $O(N^3) > 10^{12}$ operations), halt computer-assisted matrix certificates in Track IIA immediately.
3. **Failure of Pure-Wilson Neutral Mixing at Small Six-Orientation $H_{1w}$ (Kills Track IIB and All Stiffness Routes Permanently)**:
   If Step 2 finds pure-Wilson boundary laws with small six-orientation $H_{1w}(R)$ whose central plaquette expectation stays sensitive to boundary conditions (`row 2072` `(11)` fails), or fails to prove the pure-Wilson neutral exit within two rounds (plus one cross-provider repair under `rule 13(g)`), **close all Schrödinger-functional and boundary-stiffness routes permanently**.
4. **Multi-Octave Variational Overshoot at $L \in \{16, 32\}$ (Kills Stein–Dirichlet / Variational Trial Bounds in Track IIB)**:
   If Step 3's Machine 2 Gram optimization on $4^3 \times 16$ at $\beta \in \{2, 4\}$ still gives $\inf_w U(w) > H_{1w}(N_t) - \frac{2}{3} g_1 \log 16$ with moving-block-Coulomb harmonic velocity + Fejér commutator shells, then variational trial upper bounds lose too much to spatial-plaquette cross-terms at intermediate coupling; kill the variational upper-bound style immediately.
5. **The Five-Twin Acid Test (Instant Kill on Any Proposed Proof)**:
   Any candidate proof of `IR-LOSSY` or `ExpClusters` whose hypotheses also hold for **any** of the five repository counterexample twins—(i) weak 4D compact $U(1)$, (ii) 3D $O(4)$ `SPIN` (`row 1944`), (iii) `row 1953`'s $2^{-369}$-close two-Wilson first-order coexistence weight, (iv) center-twisted sector mixtures (`rows 2161, 2163`), or (v) an uncoupled neutral spectator (`check 2076`)—is guaranteed false and killed immediately.
6. **Pointwise / Frozen-Subensemble Conditioning at $\beta \ge 0.93$ (Instant Design Kill)**:
   Any intermediate-coupling argument at $\beta \ge 1$ that takes a supremum over boundary pins, coarse block saddles, or complementary link colors is rejected before launch (`Theorem WELL` `row 1763`; polygon bridge rate $\ge 4.4522$ killing exterior-uniform bounds for $\beta \ge 0.931$ in `rows 2133–2134`; 1-slice 3D $O(4)$ transition `check 2074`).
7. **Zero-Credit for `R2` Restatements + Strict Two-Round Kill Rule**:
   Reducing open target $X$ to open hypothesis $Y$ counts as zero progress unless $Y$ is proved at an in-band coupling or checked by a second provider to be *strictly weaker* and free of `Wall S2`. Two rounds without a proved non-trivial estimate at $\beta \ge 1$ or on the trajectory close the line (`rule 13(c),(g)`).

---

## 7. What a Team Like Ours Should NOT Spend Effort On

Combining Phase A's structural exclusions with the hard-won empirical evidence of `rows 1–2197`, a team focused exclusively on solving the Clay Millennium Problem should spend **zero** effort on these ten dead ends:

1. **Grinding Bare or Perturbed Kotecký–Preiss Endpoints Around $\beta \approx 0.816\text{--}0.85$ (`Walk85` / Low-$\beta$ `EffKP`)**:
   `Rows 2157–2187` already pushed bare $SU(2)$ KP to $\beta_s = 0.816009490$, and `rows 2194–2197` proved that `EffKP` at $|\beta| \le 0.816$ requires single-cell non-Wilson perturbations below $10^{-137}$ (at $0.7$) to $10^{-10451}$ (at $0.816$), while weak-coupling RG stops above $\beta_{\mathrm{eff}} \gg 2.5$. Furthermore, *every* expansion around $\beta = 0$ hits a true analytic barrier at the crossover Fisher zeros $\mathrm{Re}\,\beta \approx 2.18$. Fourth-decimal KP gains below $0.85$ are pure proxy-chasing.
2. **Lowering the $y_F > 2^{2800}$ Explicit Weak Floor or Hunting Fixed-Range Weak Return Ansätze (`FLOOR` / `Y <= 100`)**:
   The release's step form requires $x > 2^{2881}$ (`row 1847`) and `IsLargeRange` requires $x > 2^{3074}$ (`row 2124`), while fixed-range weak-coupling returning classes are refuted by $2^{-369}$-close phase-coexistence counterexamples (`rows 1953, 1959, 1969`). Under **Form A (`IR-LOSSY` + UV Carry)**, an explicit value for $y_F$ is **never needed**.
3. **Conditional Wrapper Treadmills (`(P) -> (A) -> (S)`), Private-Jargon Taxonomies, and `(PUR-io)`**:
   Spending 6-hour max-effort slots chaining conditional reductions around an unproved order-one estimate (`rows 2032–2083`) produces stronger unproved hypotheses (`check 2057`), not proofs. Keep `(PUR-io)` retired (center-dependent, aspect $512$, $m\ell \sim 12,000$).
4. **Bounded-Window Loop-Equation + Reflection-Positivity SDP Bootstraps (`BOOT` / `KL-WALL`)**:
   Refuted as a standalone gap mechanism (`rows 1787/1811, 2156, 2161, 2163`): spatially center-twisted sectors and gauge-randomized periodic pullbacks satisfy every bounded local loop + RP + transfer-positivity hierarchy while exhibiting non-decaying connected correlations in convex mixtures.
5. **Bakry–Émery Curvature, Undressed Log-Sobolev, or Unsigned Surface / Exterior-Uniform Walk Majorants at $\beta \ge 1$**:
   Refuted by explicit witnesses: global Bakry–Émery fails past $\beta_W = 1/8$ (`rows 812, 2114`), individual CPS map moduli diverge past $0.70$ (`rows 2160, 2162`), positive immersed strand-sheets without vertex projectors diverge at $0.55$ (`row 2111`), and exterior-uniform walk/polygon bounds diverge for all $\beta \ge 0.931$ (`rows 2133–2134`).
6. **Bare Fisher-Zero Stadium Continuation From $z = 0$ Across $[0, \beta_K]$**:
   As shown in Section 3.5(1), horizontal RG translation of the crossover Fisher zeros near $2.18 \pm 0.19i$ caps the zero-free half-width at $\delta \approx 0.19$, forcing conformal modulus $H_\rho \sim e^{8.3\beta} \gg e^{4.04\beta}$ and missing `IR-LOSSY`'s exponent window by more than a factor of two even if proved.
7. **Center-Vortex / Area-Law Mechanisms and Bundle-Summed Quotient Torus Tests**:
   Centerless simple groups ($G_2, F_4, E_8$) have perimeter law *with* a mass gap, thin $\mathbb{Z}_2$ vortices deconfine near $\beta \approx 0.88$, and bundle-summed $SO(3)/PSU(N)$ torus partition functions fail `CubicSeed` via the $3(q^4-1)\log|Z_0|$ magnetic-twist floor (`Q2`). Construct simply connected $\widetilde{G}$ and descend via `Q1`.
8. **"Lean Arithmetic Theater" Before Verified Hand Reductions**:
   Do not burn Mac mini memory and worker hours encoding giant integer `decide` scripts over unverified prose reductions (`rows 2090, 2092/2107`). Formalize **structural bridges and subtle algebraic/measure identities** in Lean 4; check exact rationals in Python `Fraction` during discovery, and generate Lean arithmetic receipts only after a rival provider confirms the reduction.
9. **4D Stochastic Quantization / Critical SPDEs, Direct Continuum Hamiltonians, and Uncontrolled Truncations (FRG, Truncated Dyson–Schwinger, Unproved Resurgence)**:
   $d=4$ Yang–Mills sits on the parabolic criticality barrier while DeTurck gauge-fixing drift destroys reversibility and bare reflection positivity; direct continuum Hamiltonians forfeit manifest $O(4)$ and Osterwalder–Seiler positivity; and uncontrolled truncations cannot supply rigorous Banach-space error bounds.
10. **Re-Proving Settled Small-Field UV Existence From Scratch Instead of Replaying and Bridging Existing Formalizations**:
    With `su2_fixed_observable_continuum_limit` already replayed (`row 1455`) and `OpenAI-YM-20261028` (`100,168` declarations) available for replay and internal inspection, only write new UV RG proofs where strictly needed to close the small-side two-cutoff pressure comparison `(J)` (`Step 4`) and wide-field/stress-tensor matching (`Layer 2`).
