# Strategy Consult — YM4D Hard Route (FINISH Row 2085, Neon)

*Independent assessment (2026-12-02). Paths are relative to `.claude/science/physics-loops/ym4d-hard-route-20261030`. Labels: `PROVED` (here, author-only), `CITED` (verified in primary files), `ARGUED`, `GUESSED`.*

*Credits: Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text) for the 4D $\mathrm{SU}(2)$ account and Lean release; Tadeusz Bałaban for his RG papers; the OpenAI and `yang-mills-group` authors for their public Lean claim (`OpenAI-YM-20261028`, commit `3456e5e75`); and the cited lane rows.*

---

## Verified Baseline (`CITED`)

Primary files checked (`FINISH.md` rows 1455, 1679–1691, 1930–1932, 1984–2083; `origin/claude/ym4d-hard-route` rows 2080, 2082; `library/gap-crux-skeleton-combined.md` §§0–0b, 4–8; `library/gap-band-ledger-opus.md`; `library/gap-e2-read-luna.md`; `lean/gapchain/GapChain/{Stage0,Stage2,Offset}.lean`; `ym4d-term/GapChain/CubicSeed.lean`):

- **Assets:** Replayed $\mathrm{SU}(2)$ OS existence for $\operatorname{tr} F^2$ (row 1455); three kernel-checked $\mathrm{SU}(2)$ consumers (`Stage2.massGap_of_expClusters` L588 / `uniqueVacuum_of_expClusters` L615 via `Stage0.ExpClusters` L228; `CubicSeed.massGap_of_cubic` L205; `Offset.su2_fixed_observable_gap_of_infinite_passing` L701); OpenAI's `JointExistence` (row 2062: component Wightman theories and OPE for simple Lie algebras, phase-mixture limit with **no uniqueness, no perturbative matching, no mass gap**; not replayed locally).
- **Yardstick:** Strong endpoint `123/250 = 0.492` (`1/2` for planar periods $\ge 14$, rows 2016/2017, replayed) and effective-action ball `11/25 = 0.44` (radius $1/64$, rows 1912/1916)—no trajectory consumer (check 2017; ledger L33). Weak endpoint: existential $y_F > 2^{2800}$ (rows 1464/1467), **unchanged** (sole explicit step: one non-iterating bare step at $y \ge 2^{2^{41}}$, rows 1770/1791/1792). Order-one band ($\beta \in [1/2, \sim 4\text{--}10]$ or $g_{\mathrm{eff}}^2 \sim O(1)$): **zero** decay, seed, or scale-step lemmas proved (`ISO-SD`, `ORD-S`, `SHEET`, rows 1787/1801/1811/1815, are local bounds).
- **This week (rows 1984–2083):** Strong work on *consumers, obstructions, and UV plumbing* (`CUB`, `G-BN`, `MET`/`Drift`, `H_1w` checked row 2082, `M_1w` row 2083, row 2079 `(10)`), but **zero** movement inside the band (row 2080's $\Phi$-engine acts only at $d_q \le 1/1600$ or anisotropic $v \le 2^{-30}$).

---

## 1. Continue, Change Course, Scale Down, or Stop?

**Verdict (`ARGUED`):** **Scale down and change course.** Stop open-ended max-effort "prove P4 / solve the crux" loops (~100 rows/week). Run either **one strictly gated $\le 20$-run sprint** with hard kill criteria (Section 2), or pivot directly to **publishable intermediate theorems** (Section 4) and put the Clay gap on a low-cost watch (one run per major model generation).

**Honest estimate (`ARGUED` / `GUESSED`):**
- Reaching the Clay target—or narrow $\mathrm{SU}(2)$, $\operatorname{tr} F^2$—by continuing the current loop has **very low probability ($< 5\%$ over the next few hundred runs, `GUESSED`)**.
- *Why (`ARGUED` from `CITED` record):* Across 2,083 rows, the lane polished wrappers without shrinking the non-perturbative wall. Four Form A rounds (rows 2067, 2068, 2071, 2077, 2078, 2080, 2083) hit four walls:
  1. **No global soft symmetry:** Unlike 2D $O(N)$ (row 2048 §8), 4D undressed/pinned moves cost $\Omega(\beta N^2)$ on rough fields (row 2077 (7); check 2074), and unanchored moving internal cuts cancel identically upon marginalization (row 2083 Thm 3.1).
  2. **No order-one fluctuation lower bound:** Active Form A targets reduce to volume-uniform lower bounds on interior score variance $v_d(z)$ (or conditional plaquette differences, row 2080 (9)) on non-convex 4D fields at $g_{\mathrm{eff}}^2 \sim O(1)$, where Bakry–Émery, Brascamp–Lieb, and Doob minorization fail.
  3. **Neutral-sector wall:** Check 2076 (S2) proved flat-wall stiffness controls only nonsinglet states; covering neutral singlets (row 2083 `PIN-1W-WILSON`, row 2072 (11)) reintroduces physical-scale spatial mixing.
  4. **Scope beyond $\mathrm{SU}(2)$:** Full Jaffe–Witten still requires phase-mixture-free all-$G$ existence (`E2`/`E3`), composite fields/stress tensor (`O1`–`O3`), and UV carry (`M2b`).

**Realistic best outcomes (`ARGUED`):**
- *High probability (10–25 runs):* Publishable, Lean-checked intermediate theorems—the conditional $\mathrm{SU}(2)$/all-$G$ mass-gap reduction, or a formalized strong-coupling + `ISO-SD` paper (Section 4).
- *Moderate-low probability ($\le 20$ runs):* A **first group-reading, non-perturbative lemma inside the order-one band** (Section 2) that either opens a foothold for `H_1w` or cleanly kills Form A stiffness engines.

---

## 2. If It Continues: Single Best Direction for $\le 20$ Runs

**Direction (`ARGUED`):** **Annealed Gauge-Covariant Variational (Stein–Dirichlet) Bounds on the Checked One-Wall Stiffness $H_{\mathrm{1w}}$ (`row 2078`, checked `row 2082`) to prove a first group-reading lemma inside $\beta \in [1, 8]$—and decisively test or kill Form A's multiscale scaling.**

### Why this direction and not the others (`ARGUED` from `CITED` facts)

1. **Not 2D planar tiles (`0.492 \to 0.51`):** Already `1/2` on `Q_{12\times 12}` (rows 2016/2017), capped near `0.52` (check 1865), with **no trajectory consumer** (check 2017; row 2048 D9). Squeezing `+0.01` games the yardstick.
2. **Not `Theorem G-BN` (`(a)`) at $\beta = 51/50$:** Standard tools hit proved obstructions (rows 2009, 2014, 2020, 2040); lifted joint-Poincaré dies near $\beta \approx 2$ via 3D $O(4)$ Goldstone modes (row 2019); fixed-$\beta$ proofs lack an effective-action consumer (row 2005 §2.2).
3. **Not an explicit weak floor $< 2^{2800}$:** Fixed-range heads fail (rows 1953/1959/1960), `CURV-L` failed its price test (rows 1922/1926), and a full $L=2$ Dimock/Bałaban nonlocal RG with large-field histories is a 100+ run build—unlikely in 20 runs (and unneeded by Form A, row 2048 D5).
4. **Not Form L or more open-ended P4/$\Phi$ rounds:** Form L (rows 2066/2069/2073) stays perturbative; rows 2067–2083 already completed Form A's bridge algebra.
5. **Why annealed variational trial flows on $H_{\mathrm{1w}}$ (`PROVED` identity + `ARGUED`):**
   On the one-wall slab $[0, d]_t \times \Sigma$ ($W_d(\theta) = -\log Z_d(\theta)$, $\mu(d\omega) \propto e^{A(0,\omega)} d\omega$, with $\mathbb{E}[\partial_\theta A] = 0$ by wall-0 $\operatorname{Ad}$-averaging, row 2078 Thm 3.2(1), checked row 2082), let $V$ be any smooth vector field on interior links $\omega$, with $\operatorname{div}_\mu V = \operatorname{div}_{\mathrm{Haar}} V + V(A)$ ($\int V(f)\,d\mu = -\int f\,(\operatorname{div}_\mu V)\,d\mu$). From $\operatorname{Var}_\mu(\partial_\theta A + \operatorname{div}_\mu V) \ge 0$ and $\mathbb{E}[\operatorname{div}_\mu V] = 0$, integration by parts gives unconditionally at every $\beta > 0$, compact simple $G$, and $(d, \Sigma)$ (`PROVED`):
   $$H_{\mathrm{1w}}(d a, \Sigma; \beta) = \frac{d}{|\Sigma|} W_d''(0) \le \frac{d}{|\Sigma|}\Bigl(\mathbb{E}[-\partial_\theta^2 A] - 2\mathbb{E}[V(\partial_\theta A)] + \mathbb{E}\bigl[(\operatorname{div}_\mu V)^2\bigr]\Bigr). \tag{V}$$
   - **No convexity, no Poincaré gap, no worst-case pins.** For finite-range $V$, `(V)` uses only *annealed local Wilson expectations*—already bounded inside $\beta \in [1, 8]$ by `Theorem GD` (rows 1949/1954), `ISO-SD` (rows 1787/1815), and `SHEET` (rows 1801/1806).
   - **Direct non-abelian test:** A flat ramp pays $O(\beta d^2 \mathbb{E}[|\omega^\perp|^2])$ (`ARGUED`, annealed mirror of row 2077 (7)). At $d = 2$ (one interior slice), there is no $d^2$ blowup, and a covariant commutator shift $V_{\mathrm{comm}} \sim [H_{\mathrm{loc}}, \text{staple}]$ (**zero in 4D $\mathrm{U}(1)$**) isolates an $O(\beta^0)$ paramagnetic screening term. Testing `(V)` at $d = 2$ then $d = 2^m$ either proves a **first group-reading order-one band lemma** or **kills Form A stiffness engines** in Run 2.

### First Three Runs (Deliverable and Kill Criterion)

1. **Run 1 — $d = 2$ Non-Abelian Bound Inside $\beta \in [1, 8]$:**
   Apply `(V)` on $[0, 2] \times \mathbb{T}_n^3$ ($n \ge 4$) with explicit finite-range covariant $V = V_{\mathrm{ramp}}^{\mathrm{cov}} + V_{\mathrm{comm}}$ ($V_{\mathrm{comm}} \equiv 0$ for $\mathrm{U}(1)$), bounded via `GD`, `ISO-SD`, and `SHEET` (exact Python `fractions.Fraction`; no exploratory Lean). *Deliverable:* Proved, volume-uniform, group-reading upper bound on $H_{\mathrm{1w}}(2a, \mathbb{T}_n^3; \beta)$ isolating a positive $O(\beta^0)$ $\mathrm{SU}(2)$-only screening term at $\beta \in [1, 8]$ (and $\beta \ge 1$), vs. $(2/3)g_1\log 2 \approx 0.1717$. *Kill criterion:* If no finite-range covariant $V$ keeps spatial-plaquette + Jacobian costs below $\beta$ uniformly in $n$ at $\beta = 2$, or fails to isolate a positive $\mathrm{SU}(2)$-only $O(\beta^0)$ term, **kill local variational bounds on $H_{\mathrm{1w}}$** and jump to Run 3 Branch B.
2. **Run 2 — Multiscale Dyadic-Shell Test ($d = 2^m$) on Rough Fields:**
   Test block-covariant shell flows $V = \sum_{k=0}^{m-1} V^{(k)}$ on $[0, 2^m] \times \mathbb{T}_n^3$ ($m \ge 2$) in `(V)`, bounding rough-field dressing costs, per-shell gain vs. $(2/3)g_1\log 2$, and cross-shell score interference (controls: 4D $\mathrm{U}(1) \to 0$ past lattice tadpole; 5D $\mathrm{SU}(2) \to O(2^{-k})$). *Deliverable:* Either a proved multi-scale ($d = 2 \to 4 \to 8$ or $d \le d_0(\beta)$) order-one band lemma separating 4D $\mathrm{SU}(2)$ from 4D $\mathrm{U}(1)$ and 5D $\mathrm{SU}(2)$, or an obstruction proving rough-field dressing destroys logarithmic gain in `(V)`. *Kill criterion:* If dressing costs outgrow $\log d$ at $\beta \in [1, 4]$, or shell gains sum to $O(1)$ instead of $> (2/3)g_1\log d$, **permanently retire Form A stiffness engines**.
3. **Run 3 — Cross-Provider Check + Hard Fork:**
   - *Branch A (if Runs 1–2 pass):* Cross-check Runs 1–2 (plus row 2083 Thms 1.1–1.3 and row 2081), then test whether `(V)` bounds the neutral slice-pinning excess $\mathbb{E}_{\mu_d^{\mathrm{diag}}}[\mathcal{E}_d(U, \mathbf{1})]$ of row 2083 Thm 1.2 (check 2076 S2). *Kill:* if this reduces to full spatial mixing (R2, row 2083 §5.2(3)), stop scaling P4 and publish the order-one stiffness lemma.
   - *Branch B (if Run 2 kills Form A — prior $> 70\%$, `GUESSED`):* Retire Form A, cross-check rows 2079, 2081, and 2083 Thms 1.1–1.3, then pivot either to **Artifact A** (Section 4) or **one 5-run $\mathrm{SU}(2)$-only $\mathrm{SO}(3)\times\mathbb{Z}_2$ center-vortex probe** (testing Tomboulis's large-$\beta$ step, row 1904; kill if no new order-one inequality emerges in 5 runs).

---

## 3. Process and Method Failures (`ARGUED` from `CITED` record)

1. **Mistaking wrapper invention for progress:** Rows 1992–2083 built ~10 conditional bridges (`G-BN`, `MET`, `Drift`, `(F)`, `(P)\Rightarrow(A)\Rightarrow(S)\Rightarrow(6)`, `H_1w`, `M_1w`, row 2079 `(10)`, row 2080 `(1)`). Check 2057 showed the weak chain made the open input *strictly stronger*, while the order-one wall stayed intact. *Fix:* Ban new bridge rows unless a producer meets the interface or the row packages a publication.
2. **Open-ended crux prompts without kill gates:** Briefs like Q7–Q9 ("prove P4... build the tool you need") elicit free identities, 1D/2D/Gaussian/small-seed cases, ~10 arithmetic Lean lemmas, and a renamed "Open Lemma"—high activity, zero yardstick movement. *Fix:* Require one concrete inequality at a concrete coupling/scale and a binding kill criterion per brief.
3. **Parallel half-checked sprawl:** Rows 2060–2083 ran two stiffness lines, a $\Phi$-engine, Form L, M2a, M2b, and E2 at once, piling up unchecked notes (rows 2065, 2070, 2075, 2077, 2079–2081, 2083). *Fix:* Cap at **one** active crux hypothesis and **one** check slot.
4. **Premature all-group ($G_2, F_4, E_8$) purity:** Decision D2/C8 (row 2048 §§0a, 6) fits a *universal* proof, yet all Lean consumers and Sussman–Alpoge existence are $\mathrm{SU}(2)$-only. Ruling out $\mathrm{SO}(3)\times\mathbb{Z}_2$ vortex tools before *any* 4D group has a gap discards real physics early. *Fix:* Decouple $\mathrm{SU}(2)$ from all-$G$ generality.
5. **Exploratory Lean overhead:** Writing `Init`-only arithmetic files (`NetScreen`, `SlabP4`, `IterP4`, `Band`, `BandP4`, `PhiBounds`, `OneWallExitP4`) for unresolved rounds burns replay cycles without formalizing hard analysis. *Fix:* Use exact Python during exploration; reserve Lean for endpoint moves, closed leaves, and publications.
6. **Bare fixed-$\beta$ yardstick loophole:** Pushing 2D tiles past `0.492` toward `0.52` moves the strong endpoint with no trajectory value (check 2017; row 2048 D9). *Fix:* Count strong moves only past `0.52`, on a larger effective-action ball, or on the trajectory.

---

## 4. Better Uses of These Resources (`ARGUED`)

1. **Artifact A — Kernel-Checked Conditional Mass-Gap Reduction for 4D $\mathrm{SU}(2)$ (and General-$G$ Consumer):**
   Cross-check and Lean-formalize the single-exit reduction (`CubicSeed.lean`, row 2079 `(10)` if row 2081 closes it, `M2a` row 2061, general-$G$ `OS-UNIV(G)`/`CUB-UNIV(G)` check 2059 C1, `G-DESCENT` C3, row 2083 Thms 1.1–1.3). *Value:* High, realistic (~15–20 runs); reduces the 4D gap on Sussman–Alpoge's release to one center-free cubic pressure inequality—publishable in `math-ph` / formal-verification venues.
2. **Artifact B — End-to-End Lean-Certified Strong-Coupling Mass Gap ($\beta \le 1/2$) and `ISO-SD` Bounds:**
   Package replayed certificates (`123/250`, `1/2`, rows 2016/2017; polymer ball `11/25`, rows 1912/1916; `ISO-SD` at $\beta \in \{2, 4, 8\}$, rows 1787/1815) and formalize the Bessel-to-Haar bridge in Lean (row 2063). *Value:* Near-certain (~10–15 runs); unconditional machine-checked lattice theorems.
3. **Infinite-Volume Uniqueness (`E4`) and Perturbative Matching:**
   Both Sussman–Alpoge (CA-III §9.5, E2–E4; row 2075) and OpenAI's `JointExistence` (row 2062) leave infinite-volume uniqueness and perturbative matching open. Closing `M2b`/`E4` for $\mathrm{SU}(2)$ is constructive QFT of *known kind*, publishable and advancing Jaffe–Witten existence.
4. **3D $\mathrm{SU}(2)$ Continuum Mass Gap:**
   Super-renormalizable (linear coupling growth, no 4D marginal knife-edge), yet open. Testing `(V)` on `H_1w` or $\mathrm{SO}(3)\times\mathbb{Z}_2$ vortices in 3D first is a cleaner proving ground and a major standalone target.

---

RESULT: Scale down the open-ended Clay mass-gap loop, ban further bridge rows, run one tightly gated 3-run test of annealed gauge-covariant variational bounds on the checked one-wall stiffness $H_{\mathrm{1w}}$ (to prove a first group-reading order-one band lemma at $\beta \in [1, 8]$ or cleanly kill Form A stiffness engines), and then redirect resources to publishable Lean-checked intermediate theorems (the conditional single-exit cubic mass-gap reduction, the $\beta \le 1/2$ plus `ISO-SD` certificate package, or UV infinite-volume uniqueness `E4`).
