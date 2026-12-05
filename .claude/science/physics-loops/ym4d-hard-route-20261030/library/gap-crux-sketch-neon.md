# Proof Skeleton for 4D Yang–Mills Existence and Mass Gap (Independent Draft — Neon)

- **Queue item:** Q6 (`briefs/agy/QUEUE.md`), FINISH row 2047 (`gap-crux-sketch-neon`)
- **Session:** Neon (max effort / xhigh)
- **Date:** 2026-12-01
- **Code / verification script:** `ym4d-crux-sketch-neon/verify_skeleton_neon.py` (exact rational checks; no floats in any assertion; no Lean run claimed)
- **Independence notice:** Developed independently from first principles. No other `library/gap-crux-sketch-*.md` file was opened or read.

**Credit.** The ultraviolet renormalization-group machinery builds on Tadeusz Bałaban's series (CMP 89, 95, 96, 98, 99, 102, 109, 116, 119, 122a/b) and the complete account and outline of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text: `YM4_sketch_500.tex`, `theorem_0_complete_account_raw_{I,II,III}.tex`, `YM4_1400.tex`, and the Lean release). Lattice reflection positivity is Osterwalder–Seiler (1978) and Fröhlich–Israel–Lieb–Simon (1978); Euclidean reconstruction is Osterwalder–Schrader (OS I/II, 1973/1975); the background-field / Schrödinger-functional stiffness framework draws on Lüscher–Narayanan–Weisz–Wolff (1992) and the Savvidy / Nielsen–Olesen paramagnetic instability (1977/1978). Prior lane results, checks, and scoped obstructions are credited by FINISH row number throughout.

**Epistemic labels.** Every substantive claim carries one of four labels:
- **PROVED**: proved in full in this document (author status until independently checked), or proved in a cited checked repository file.
- **CITED**: established or stated in the published literature, the Sussman–Alpoge account, or a prior lane row (exact check/standing status stated).
- **ARGUED**: structural critique, architectural inference, or diagnosis of what is required/missing.
- **GUESSED**: heuristic expectation or conjecture (never load-bearing).

Monte Carlo runs are marked **GUIDE** and never carry proof weight. Whenever an intermediate statement merely **restates** the target or another open input, this is flagged explicitly.

---

## 1. The Full Millennium Target and Structural Critique of Current Framings

### 1.1 Exact Clay Millennium Target `YM4(G)` (CITED: Jaffe–Witten 2000)

Let $G$ be **any compact simple Lie group**—spanning all classical families ($\mathrm{SU}(N)$ for $N \ge 2$, $\mathrm{SO}(N)$ for $N \ge 5$, $\mathrm{Sp}(N)$ for $N \ge 1$), all five exceptional groups ($G_2, F_4, E_6, E_7, E_8$), and all non-simply-connected quotients $G/Z_0$ by subgroups $Z_0 \subseteq Z(G)$ (such as $\mathrm{SO}(3) = \mathrm{SU}(2)/\mathbb{Z}_2$ and $\mathrm{PSU}(N)$).

**Target Theorem `YM4(G)` (OPEN).** For every compact simple Lie group $G$, there exists a non-trivial four-dimensional quantum Yang–Mills theory on $\mathbb{R}^{1,3}$ (equivalently, via Osterwalder–Schrader reconstruction, a Euclidean field theory on $\mathbb{R}^4$ for a generating algebra $\mathfrak{A}_G$ of local gauge-invariant composite fields containing the action density $\operatorname{tr}(F^2)$ and all local finite-spin curvature/Wilson-loop polynomials) satisfying:
1. **(OS0–OS4 / Wightman Axioms):** Temperedness with factorial growth on diagonal-flat Schwartz tests (`E0'`), full $\mathbb{R}^4 \rtimes O(4)$ Euclidean invariance (`E1`), reflection positivity (`E2`), symmetry and reality (`E3`), and exponential clustering (`E4`), reconstructing a Wightman QFT $(\mathcal{H}, \Omega, U(a, \Lambda), \{\phi_\alpha\}_{\alpha \in \mathfrak{A}_G})$ on Minkowski space $\mathbb{R}^{1,3}$ with unique Poincaré-invariant vacuum $\Omega$.
2. **(Non-Triviality & Yang–Mills Identification):** The theory is non-Gaussian and interacting ($H \neq 0$ on $\Omega^\perp$), and its short-distance connected correlations match perturbative 4D $G$-Yang–Mills with the exact universal one-loop asymptotic-freedom coefficient
   $$b_0(G) = \frac{11 h^\vee(G)}{48\pi^2} > 0$$
   (where $h^\vee(G) \ge 2$ is the dual Coxeter number of $\mathfrak{g} = \operatorname{Lie}(G)$) and non-vanishing three-gluon interaction proportional to the structure constants $f^{abc}$.
3. **(Mass Gap):** The physical Hamiltonian $H = P^0 \ge 0$ has a unique vacuum ($\ker H = \mathbb{C}\Omega$) and a strictly positive mass gap:
   $$\operatorname{spec}(H) \;\subset\; \{0\} \cup [\Delta(G), \infty), \qquad \Delta(G) > 0.$$

### 1.2 Four Structural Reasons to Restructure Beyond the Current Lane Framing (ARGUED)

Reviewing `GOAL.md`, `library/t0-skeleton.md`, `library/t0-tree.md`, `library/gap-purity-crux-card.md`, `library/gap-band-ledger-opus.md`, and FINISH rows 1984–2058 reveals four structural flaws in treating the lane's current $\mathrm{SU}(2)$ purity-band route as a blueprint for the full Millennium problem:

1. **Center symmetry $Z(G)$ CANNOT be load-bearing for general compact simple $G$ (PROVED Lie-theoretic obstruction to center-only routes).** The lane's primary consumer `(PUR-io)` (`neutralProj`, crux card §1) projects onto zero $\mathbb{Z}_2$ electric center flux. However, three of the five exceptional simple Lie groups—**$G_2, F_4, E_8$**—and every adjoint simple group **$G_{\mathrm{ad}} = G/Z(G)$** (including $\mathrm{SO}(3)$) have **trivial center $Z(G) = \{1\}$**! For $G_2, F_4, E_8$, gluons screen fundamental color charges at asymptotic distance (giving a perimeter law for large fundamental Wilson loops), yet the glueball mass gap $\Delta(G) > 0$ is still required by Jaffe–Witten. Therefore, any mass-gap consumer or mechanism that relies on $Z(G) \neq \{1\}$ or an asymptotic Wilson area law **cannot solve the full Millennium problem**. Our skeleton eliminates center symmetry completely at both the consumer level (`Theorem CUB-UNIV(G)` and `Theorem MET(G)` / `Drift(G)`) and the mechanism level.
2. **Gapless existence (`T0`) pays enormous unnecessary IR complexity that collapses once uniform lattice clustering is proved first (ARGUED).** In `library/t0-tree.md`, half of the continuum reconstruction (`PL3` uniform plateau laws, `PH1` canonical phase decomposition $\sigma_\xi$, `PV4` $\ker H \cong L^2(X, \lambda)$, component-uniform `TU10`, and algebraic $|v|^{-2}$ clustering) exists *solely* because Sussman–Alpoge construct the continuum limit without a mass gap. Coupling existence and mass gap—proving uniform physical-scale exponential clustering on the lattice along $\beta_K(G)$ *before* taking the continuum limit—immediately gives unique infinite-volume limits (on any growing-cube sequence with uniform gap), a unique vacuum $\ker H = \mathbb{C}\Omega$, and exponential OS4 clustering, bypassing `PL3` and `PH1` entirely. (We still retain the gapless `T0(G)` branch as an explicit modular fallback for Existence alone.)
3. **The scalar $\operatorname{tr}(F^2)$ sector is narrower than Jaffe–Witten's full theory (CITED: `library/t0-tree.md` L13; SA L74–82, 4416–4425).** A complete Millennium proof must construct a multi-field generating algebra $\mathfrak{A}_G$ of local gauge-invariant composite operators (all spins / glueball sectors, e.g. $\operatorname{tr}(F_{\mu\nu} F_{\rho\sigma})$, $\operatorname{tr}(F^3)$, $\operatorname{tr}(F D F)$, smeared spatial Wilson loops) with matrix multiplicative renormalization $Z_{\alpha\beta}(a_K, r_0)$ and tensorial $O(4)$ covariance + OS II reconstruction.
4. **The bare-$\beta$ "floor-raising + ceiling-lowering" band picture is structurally broken (ARGUED; detailed in Q4, `library/gap-approach-eval-neon.md`).**
   - Bare-Wilson fixed-$\beta$ strong endpoints ($\beta_s = 123/250$, row 2016/2017; or $N=1$ `G-BN` at $51/50$) have **no trajectory consumer** because exact blocking outputs nonlocal order-$y$ effective actions + large-field histories (row 1959/1960, row 1934/1939), and $N=1$ `G-BN` hits an intrinsic weak-coupling wall $\ge 1/2$ even in the neutral sector (`Proposition NEUTRAL-CEIL` in Q4) while lifted joint-Poincaré tools hit a 3D $O(4)$ Goldstone ceiling near $\beta \approx 2$ (`Proposition LIFT-GOLDSTONE` in Q4).
   - Weak-side perturbative RG (lowering $y_F > 2^{2800}$ to $y_a \sim 10^4\text{--}10^2$) cannot cross the non-perturbative order-one core, and finitizing reduction chains like `(P) => (A) => (S) => (6)` strictly strengthen the open contrast without solving it (check 2057).

---

## 2. Diagnosis: What Is the Real Difficulty? (ARGUED)

Strip away all lattice bookkeeping, port artifacts, and $\mathrm{SU}(2)$ coordinates. The Clay Millennium problem has **one colossal mathematical core** surrounded by **three hard-but-classical analytic builds**:

### 2.1 The Three Hard Analytic Builds (No New Physics Required)
1. **UV Stability & Renormalization for General Compact Simple $G$ (`Module B`):** Closing the remaining open analytic leaves of the Balaban / Sussman–Alpoge RG (`(D4)` hereditary complex domain admission, `WF7`, `2.10`/`2.13`, `C4` constant ordering, `CA-I Prop. 4.32` positivity, one-loop running + $O(1)$ scale lock), generalizing from $\mathrm{SU}(2) \cong S^3$ to arbitrary compact simple $G$ (Killing metric, injectivity radius $r_{\mathrm{inj}}(G)$, dual Coxeter number $h^\vee(G)$), and extending from scalar $\operatorname{tr}(F^2)$ to the full composite algebra $\mathfrak{A}_G$.
2. **Full $O(4)$ Restoration & Tensorial OS Reconstruction (`Module D`):** Extending Sussman–Alpoge's reflection-positivity rotation engine (`LG1` + `UI` $\to$ `PD` $\to$ `AK` $\to$ `TU` $\to$ `AC`, which avoids the failed Gaussian hypothesis of `RPM1`, `Lemma N` in `library/t0-skeleton.md`) and `OS II` reconstruction to the tensorial algebra $\mathfrak{A}_G$.
3. **Why Non-Lattice UV Approaches Currently Lose to Lattice + Balaban RG (ARGUED):**
   - *Stochastic quantization / regularity structures / paracontrolled calculus* (Chandra–Chevyrev–Hairer–Shen 2022–2024): succeeds in subcritical $d = 2, 3$, but **4D Yang–Mills is scaling-critical (marginal)**, where regularity structures lose subcriticality (infinitely many trees share scaling dimension 0) and exact reflection positivity is lost at finite UV cutoff.
   - *Continuum Polchinski / exact RG flow*: preserves $O(4)$ manifestly, but breaks exact reflection positivity at finite cutoff and collides with Gribov copies / gauge-fixing singularities at large fields.
   - *Lattice Wilson regularization on $a\mathbb{Z}^4$*: the **only** known 4D regularization preserving BOTH exact non-perturbative gauge invariance AND exact Osterwalder–Seiler reflection positivity for every compact simple $G$ simultaneously (`Theorem OS-UNIV(G)` below).

### 2.2 The Single True Difficulty: The Order-One Non-Abelian Scale Chasm (`Module C`)

Between the UV perturbative regime ($r \le r_0 \ll \Lambda_{\mathrm{YM}}^{-1}$, where $g(r)^2 \ll 1$ and Balaban's RG controls the measure) and the IR massive regime ($r \ge r_* \gg \Lambda_{\mathrm{YM}}^{-1}$, where exponential clustering fires), there is a **$K$-independent window of $4\text{--}6$ dyadic scale doublings** where the running coupling passes through **$g_{\mathrm{eff}}^2(r) \sim O(1)$**.

Why has every existing mathematical tool stalled here? Because an inequality capable of crossing $g_{\mathrm{eff}}^2 \sim O(1)$ **must simultaneously pass all six structural filters** (the first four are physical/mathematical guides per check 2022 G1; proved counterexamples reject only the exact implications they violate):

| Filter | Model | Behavior | What it exposes in an invalid proof |
|---|---|---|---|
| **F1 (Abelian)** | 4D compact $U(1)$ | Massless photon at weak coupling (Guth 1980; Fröhlich–Spencer 1982 for Villain; GUIDE for Wilson) | Rejects any group-blind inequality using only RP, transfer positivity, Gaussian domination, or abelian correlation inequalities |
| **F2 (Dimension)** | 5D compact simple $G$ | Infrared-free ($g^2$ has dimension length); massless gluons at weak coupling (GUIDE) | Rejects any dimension-blind group-geometry / fibre-curvature inequality (e.g. $S^3$ vs $S^1$ Laplacian ratio) |
| **F3 (Trivial Center)** | 4D $G_2, F_4, E_8$ and $\mathrm{SO}(3)$ | $Z(G) = \{1\}$; perimeter law for fundamental Wilson loops; **still has mass gap $\Delta > 0$** | Rejects any mechanism or consumer requiring $Z(G) \neq \{1\}$ or center vortices alone |
| **F4 (IR Fixed Point)** | 4D $G$ + $N_f$ massless fermions (Banks–Zaks) | Same UV asymptotic-freedom sign $b_0 > 0$, yet stalls at a conformal IR fixed point (perturbative/GUIDE) | Rejects any soft argument extrapolating the UV one-loop sign alone to an IR mass gap (row 2033 A5) |
| **F5 (First-Order Twins)** | 4D two-Wilson `TWIN` (rows 1948, 1953) & 3D $O(4)$ `SPIN` (row 1944) | Match local moments/identities of Wilson yet exhibit phase coexistence or defect floors (PROVED) | Rejects finite-order local moment tests and local marginal-matching certificates (`W10`) |
| **F6 (Sharp Scaling)** | Calibrated trajectory $\beta_K(G) \sim 4 b_0(G) K \log L$ | Requires lattice gap $m_{\mathrm{lat}}(\beta_K) \ge c_G L^{-K} = c_G \exp\bigl(-\frac{1}{2 b_0(G) g_K^2}\bigr) (\text{2-loop})$ | Rejects bare-axis transport bounds with any constant-factor loss in the exponent |

**Core Thesis of This Skeleton (ARGUED).** The **ONLY** mathematical mechanism shared by **every** compact simple Lie group $G$ (including $G_2, F_4, E_8$) in $d = 4$ that distinguishes pure Yang–Mills from all five failure models F1–F5 is **non-abelian chromomagnetic paramagnetism coupled to the compactness and curvature of the gauge-orbit space $\mathcal{A}/\mathcal{G}$ in the absence of screening matter**:
- In **every** compact simple Lie algebra $\mathfrak{g}$ (root system $\Phi(G) \neq \emptyset$, dual Coxeter number $h^\vee(G) \ge 2$), the background-field covariant vector-gluon Hessian $-D_B^2 \delta_{\mu\nu} + 2 i \operatorname{ad}(F_{\mu\nu})$ in a constant Cartan magnetic field $B = b H$ has an **explicit negative Landau eigenvalue** $\lambda_{0,-}(\alpha) = -|\alpha(H)| b < 0$ for every root $\alpha \in \Phi(G)$ with $\alpha(H) \neq 0$ (`Proposition PARAMAG(G)` proved in §4.3 below).
- In the one-loop proper-time trace $\frac{\cosh(2x)}{\sinh x} = \frac{1}{x} + \bigl(2 - \frac{1}{6}\bigr) x + O(x^3)$, this spin-magnetic term contributes $+2 = +\frac{12}{6}$ against orbital diamagnetism $-\frac{1}{6}$, yielding **both** asymptotic freedom $b_0(G) = \frac{11 h^\vee(G)}{48\pi^2} > 0$ **and** the physical anti-screening force that lowers the free-energy stiffness of macroscopic magnetic flux across scales!
- **The real mathematical difficulty of the Millennium problem** is converting this **exact, group-universal, non-abelian paramagnetic instability** (which is effortless to prove at quadratic / perturbative order, `Proposition PARAMAG(G)`) into a **rigorous, scale-uniform, non-perturbative free-energy / transport contraction inequality at order-one coupling $g_{\mathrm{eff}}^2 \sim O(1)$**, where the quartic $[A, A]^2$ stabilization, the Faddeev–Popov / Singer–Gribov orbit-volume measure, and non-perturbative large fields all act at equal strength!

---

## 3. Master Dependency Tree for `YM4(G)` (Exact Statements Down to Leaves)

```text
YM4(G) — FULL JAFFE–WITTEN MILLENNIUM THEOREM (every compact simple Lie group G)  [OPEN]
│
├── MODULE A: LATTICE FOUNDATION & GROUP-UNIVERSAL IR CONSUMERS (LAT(G))
│   ├── A1  Faithful unitary rep rho: G -> U(d_G), normalized Killing metric, Wilson action S_G   [PROVED/CITED]
│   ├── A2  Theorem OS-UNIV(G): positive trace-class transfer T_B, simple lambda_0, (TM)(X)(A)(E') [PROVED §4.1]
│   ├── A3  LG1(G): all coordinate & diagonal mirror RP for periodic DLR states of G              [PROVED for SU(2) in lg1.md; EXTEND-G routine]
│   └── A4  GROUP-UNIVERSAL MASS-GAP CONSUMERS (ZERO dependence on center Z(G)!):
│       ├── A4-I  Theorem CUB-UNIV(G): untwisted cubic defect Phi_G(N,q) <= (q-1)/(27*5042)
│       │         => Theorem S/SH volume-uniform gap >= 0.04/(qN) & exponential clustering        [PROVED §4.2 + TheoremS.lean]
│       └── A4-II Theorem MET(G) / Drift(G): slab bridge a_G(b_K) < 1/2 (or local flux (F))
│                 => unique Gibbs state on rectangular limits, gap >= arccosh(1/(2a))/b_0,
│                 & exponential clustering in all 4 directions                                    [CITED rows 2005/2009/2033/2039/2055; EXTEND-G routine]
│
├── MODULE B: ULTRAVIOLET STABILITY & MULTISCALE RG FOR GENERAL G (UV(G))
│   ├── B1  Flat propagator package & lattice Uhlenbeck gauge on compact G (Balaban CMP 89–102)   [CITED Balaban; checked SU(2) F0–F5, LU, A1–A3]
│   ├── B2  OPEN LEAF [UV-L1]: Hereditary complex domain admission (D4), WF7, healed
│   │       factorization (2.10/2.13), constant ordering (C4), label positivity (CA-I Prop 4.32)
│   │       for general compact simple G (using r_inj(G) and Killing norm)                        [OPEN — analytic build]
│   ├── B3  OPEN LEAF [UV-L2]: Individual-step one-loop running b_0(G) = 11 h^vee(G)/(48 pi^2)
│   │       + uniform O(1) scale-lock tying beta_K(G) to physical box coupling u_t                [OPEN — analytic build; fixes check 2057 §1.5]
│   └── B4  OPEN LEAF [UV-L3]: Multi-field local source bounds D1(G) & operator renormalization
│           Z_{ab}(a_K, r_0) for full local gauge-invariant polynomial algebra A_G (all spins)    [OPEN — extends SA scalar tr(F^2) to A_G]
│
├── MODULE C: THE MILLENNIUM CORE — CROSSING g_eff^2 ~ O(1) FOR ALL SIMPLE G (CORE(G))
│   ├── [C0 Foundation] Proposition PARAMAG(G): exact negative Landau mode -|alpha(H)| b < 0
│   │   and exact paramagnetic/diamagnetic split (2 - 1/6 = 11/6) for ALL compact simple G        [PROVED §4.3]
│   │
│   ├── ROUTE C-I (PRIMARY): RENORMALIZED MAGNETIC STIFFNESS FLOW  K_SF(r) -> A4-I / A4-II
│   │   ├── C-I.1  UV Initialization: K_SF(r_0; beta_K) = g_bar(r_0)^(-2) + O(1)                  [CONDITIONAL on B2–B3; OPEN verification]
│   │   ├── C-I.2  OPEN LEAF [CORE-L1] (PERTURBATIVE SHELF): Explicit small-stride (L=2,3)
│   │   │          exponentially decaying RG / step-scaling decrement K_SF(Lr) <= K_SF(r) - c_1
│   │   │          for K_SF(r) >= y_pert(G), uniform in K                                       [OPEN — hard quantitative perturbation theory]
│   │   ├── C-I.3  OPEN LEAF [CORE-L2] (THE TRUE MILLENNIUM CRUX — ORDER-ONE INSTABILITY):
│   │   │          Strict scale decrement K_SF(Lr) <= K_SF(r) - delta_G(K_SF(r)) with
│   │   │          inf_{[K_crit, y_pert]} delta_G > 0, uniform in K, driven by non-abelian
│   │   │          paramagnetism (C0) + orbit-space curvature without IR fixed point              [OPEN — DEEPEST LEAF; passes F1–F6]
│   │   └── C-I.4  OPEN LEAF [CORE-L3] (IR TRIGGER): K_SF(r_*; beta_K) <= K_crit(G)
│   │              (over finite Cartan boundary family) => A4-I (CUB-UNIV) or A4-II (MET/Drift)   [OPEN — non-trivial trigger; rules out hidden neutral modes]
│   │
│   └── ROUTE C-II (ALTERNATIVE): DIRECT CALIBRATED SLAB-FLUX CONTRACTION -> A4-II
│       ├── C-II.1 OPEN LEAF [CORE-L4]: Exact U(1) failure anatomy of minimal slab flux F_{ji,v}
│       │          (zero-momentum transverse magnetic channel) & non-abelian commutator term      [OPEN — concrete diagnostic leaf]
│       └── C-II.2 OPEN LEAF [CORE-L5]: Hierarchical slab-doubling flux contraction F^{(b)} ->
│                  F^{(2b)} damping transverse magnetic modes via gauge-orbit mixing to <= 1/16   [OPEN — alternative form of Millennium crux]
│
└── MODULE D: CONTINUUM LIMIT, O(4) INVARIANCE, NON-TRIVIALITY & RECONSTRUCTION (RECON(G))
    ├── D1  Subsequential continuum Schwinger hierarchy S_n on A_G with E0' (factorial growth),
    │       E2 (all-mirror RP via A3), E3 (symmetry/reality)                                      [CONDITIONAL on B4 + A3; ported-checked SU(2) scalar]
    ├── D2  Mass Gap, Unique Vacuum & Exponential OS4 Clustering: uniform lattice clustering
    │       from Module C + A4 => ker H = C Omega, spec(H) in {0} U [Delta(G), inf),
    │       exponential OS4 (BYPASSES PL3 plateau & PH1 phase decomposition!)                     [PROVED implication from A4 + B4; Stage2.lean SU(2)]
    ├── D3  OPEN LEAF [RECON-L1]: Full R^4 x O(4) Euclidean invariance (E1) for tensorial A_G
    │       via SA's UI -> PD -> AK -> TU -> AC (extended from scalar tr(F^2) to finite-spin A_G) [OPEN — analytic extension of checked scalar RO1]
    ├── D4  OPEN LEAF [RECON-L2]: Multi-field tensorial Osterwalder–Schrader II reconstruction
    │       on the diagonal-flat domain (E0'–E4 => Minkowski Wightman theory for A_G)             [OPEN — extension of OS II / scalar WR1]
    └── D5  OPEN LEAF [RECON-L3]: Non-triviality & YM identification (NT1 + NT2(G)): short-
            distance 2-pt & 3-pt matching to perturbative G-YM with b_0(G) and f^{abc} != 0       [OPEN — extends SA F2/F3 to 3-gluon vertex & G]
```

*(Modular fallback note: If Module C is deferred, Module A (`A3`) + Module B + Sussman–Alpoge's `PL3`/`PH1` canonical phase decomposition + `D1, D3, D4, D5` yield **Existence without Mass Gap** `T0(G)` with algebraic $|v|^{-2}$ clustering per component; Module C upgrades this to the full Clay Millennium theorem `YM4(G)` while eliminating `PL3` and `PH1`!)*

---

## 4. Exact Statements and Proofs of the Anchoring Universal Theorems (PROVED)

To make Module A and the foundation of Module C concrete and independent of $\mathrm{SU}(2)$ coordinates, we prove three universal results for **arbitrary compact simple Lie groups $G$** directly here. All exact rational/Lie-algebraic identities are verified in `ym4d-crux-sketch-neon/verify_skeleton_neon.py`.

### 4.1 `Theorem OS-UNIV(G)`: Exact Positive Trace-Class Transfer Matrix for Every Compact Lie Group (PROVED)

**Statement.** Let $G$ be any compact Lie group equipped with normalized Haar measure, and let $\rho: G \hookrightarrow U(d)$ be any faithful finite-dimensional unitary representation ($d \ge 2$). Fix $\beta > 0$ and a periodic 3D spatial torus $B = (\mathbb{Z}/n_1\mathbb{Z}) \times (\mathbb{Z}/n_2\mathbb{Z}) \times (\mathbb{Z}/n_3\mathbb{Z})$ with $n_i \ge 3$, vertex set $V = V(B)$, and positively oriented spatial edge set $E = E(B)$. On the periodic 4D lattice $T_{a, B} = (\mathbb{Z}/a\mathbb{Z}) \times B$ ($a \ge 1$), define the unshifted Wilson partition function
$$Z_G(\beta; a, B) := \int_{G^{E(T_{a,B})}} \exp\Bigl(\frac{\beta}{d}\sum_{P \subset T_{a,B}} \operatorname{Re}\operatorname{Tr}\rho(U_P)\Bigr)\,dU.$$
Then there exists a self-adjoint, positive semidefinite, trace-class integral operator $T_B$ on $L^2(G^E, \sigma)$ (product Haar $\sigma$) such that:
1. $Z_G(\beta; a, B) = \operatorname{Tr}(T_B^a)$ for every integer $a \ge 1$;
2. $T_B$ has a strictly positive smooth kernel, simple top eigenvalue $\lambda_0(B) > 0$ with strictly positive continuous $G^V$-invariant eigenfunction $\Omega_B > 0$, and eigenvalues $\lambda_0(B) > \lambda_1(B) \ge \lambda_2(B) \ge \cdots \ge 0$ summing to $\operatorname{Tr}(T_B) \le e^{\beta(3|B| + d|E|)} < \infty$;
3. Setting $W(a, b) := Z_G(\beta; a, (b, n_2, n_3))$ for any fixed $n_2, n_3 \ge 3$ satisfies all five axioms of `PairWeight` (`lean/gapchain/GapChain/TheoremS.lean` L25–31): positivity (`pos`), symmetry (`swap`), submultiplicativity $W(a+c, b) \le W(a, b) W(c, b)$ (`submul`), log-convexity $W(a+1, b)^2 \le W(a, b) W(a+2, b)$ (`logConvex`), and linear bulk lower bound $\log W(a, b) \ge (-6\beta n_2 n_3)\, a b$ (`lower`).

**Proof.** Set $\kappa := \beta/d > 0$ and $\psi(x) := \exp\bigl(\frac{\kappa}{2}\sum_{P \subset B}\operatorname{Re}\operatorname{Tr}\rho(x_P)\bigr) > 0$ for $x \in G^E$. Between adjacent time slices $x_t, x_{t+1} \in G^E$ with temporal links $g_t \in G^V$, each temporal plaquette at spatial edge $e = (u, v)$ has holonomy $x_{t, e} g_{t, v} x_{t+1, e}^{-1} g_{t, u}^{-1} = x_{t, e} ((x_{t+1})^{g_t}_e)^{-1}$, where $(y^g)_{(u,v)} := g_u y_{(u,v)} g_v^{-1}$. With Hilbert–Schmidt inner product $\langle A, C\rangle_{\mathrm{HS}} := \operatorname{Tr}(A^* C)$ on $M_d(\mathbb{C})$, cyclicity of the trace gives
$$\operatorname{Re}\operatorname{Tr}\rho\bigl(x_{t, e} ((x_{t+1})^{g_t}_e)^{-1}\bigr) = \operatorname{Re}\langle \rho((x_{t+1})^{g_t}_e),\, \rho(x_{t, e})\rangle_{\mathrm{HS}} = \operatorname{Re}\langle \rho(x_{t, e}),\, \rho((x_{t+1})^{g_t}_e)\rangle_{\mathrm{HS}}.$$
Define the single-link kernel $K(A, C) := \exp\bigl(\kappa\operatorname{Re}\langle A, C\rangle_{\mathrm{HS}}\bigr)$ for $A, C \in U(d)$. Expanding the exponential,
$$K(A, C) = \sum_{m=0}^\infty \sum_{n=0}^\infty \frac{(\kappa/2)^{m+n}}{m!\,n!} \langle A, C\rangle_{\mathrm{HS}}^m \langle \bar{A}, \bar{C}\rangle_{\mathrm{HS}}^n = \sum_{m,n\ge 0} \frac{(\kappa/2)^{m+n}}{m!\,n!} \sum_{\mathbf{i}, \mathbf{j}} \overline{\Phi_{m,n,\mathbf{i},\mathbf{j}}(A)}\,\Phi_{m,n,\mathbf{i},\mathbf{j}}(C),$$
where $\mathbf{i} \in (\{1,\dots,d\}^2)^m$, $\mathbf{j} \in (\{1,\dots,d\}^2)^n$, and $\Phi_{m,n,\mathbf{i},\mathbf{j}}(C) := \prod_{r=1}^m C_{i_r} \prod_{s=1}^n \bar{C}_{j_s}$. Since $C \in U(d)$ implies $|C_{ab}| \le 1$, each monomial satisfies $\|\Phi_{m,n,\mathbf{i},\mathbf{j}}\|_{L^2} \le \|\Phi_{m,n,\mathbf{i},\mathbf{j}}\|_\infty \le 1$, and there are $(d^2)^{m+n}$ index tuples at degree $(m, n)$. Hence the integral operator $K_{\mathrm{op}}$ on $L^2(G)$ with kernel $K(\rho(u), \rho(v))$ is an absolutely trace-norm-convergent sum of positive rank-one operators, with
$$K_{\mathrm{op}} \ge 0, \qquad \operatorname{Tr}(K_{\mathrm{op}}) \le \sum_{m,n \ge 0} \frac{(\kappa/2)^{m+n}}{m!\,n!} (d^2)^{m+n} = \sum_{N=0}^\infty \frac{(\kappa d^2)^N}{N!} = e^{\kappa d^2} = e^{\beta d}.$$
Taking the $|E|$-fold tensor product over $e \in E$ and conjugating by the bounded positive multiplication operator $M_\psi$ ($\|\psi\|_\infty \le e^{\beta\cdot 3|B|/2}$ since $B$ has $3|B|$ spatial plaquettes) yields a self-adjoint, positive semidefinite, trace-class operator $T_B^{(0)} := M_\psi (K_{\mathrm{op}}^{\otimes |E|}) M_\psi$ with smooth strictly positive kernel $T_B^{(0)}(x, y) = \psi(x)\prod_{e\in E} K(\rho(x_e), \rho(y_e))\psi(y)$ and $\operatorname{Tr}(T_B^{(0)}) \le e^{\beta(3|B| + d|E|)}$.

Let $(J_G f)(x) := \int_{G^V} f(x^g)\,dg$ be the orthogonal gauge projection on $L^2(G^E, \sigma)$. Since $S(x^h) = S(x)$ and $\langle \rho(x_e^h), \rho(y_e^h)\rangle_{\mathrm{HS}} = \langle \rho(x_e), \rho(y_e)\rangle_{\mathrm{HS}}$, we have $T_B^{(0)} J_G = J_G T_B^{(0)}$. Put $T_B := J_G T_B^{(0)} J_G$. Then $T_B$ is self-adjoint, positive semidefinite, and trace-class with $\operatorname{Tr}(T_B) \le \operatorname{Tr}(T_B^{(0)})$, smooth strictly positive kernel $T_B(x, y) = \int_{G^V} T_B^{(0)}(x, y^g)\,dg > 0$, and integrating out the temporal links $g_0, \dots, g_{a-1}$ gives $Z_G(\beta; a, B) = \int_{(G^E)^a} \prod_{t=0}^{a-1} T_B(x_t, x_{t+1})\,d\sigma = \operatorname{Tr}(T_B^a)$ for all $a \ge 1$ (since $T_B$ is trace-class with continuous kernel, Mercer's theorem identifies the diagonal integral of $T_B^a$ with $\operatorname{Tr}(T_B^a)$).

*Simplicity of $\lambda_0(B)$:* Since $T_B \ge 0$ is compact and nonzero ($\operatorname{Tr}(T_B) > 0$), $\lambda_0 := \|T_B\| > 0$ is an eigenvalue. For any real eigenfunction $f$ with $T_B f = \lambda_0 f$, strict positivity of $T_B(x, y) > 0$ gives $\langle |f|, T_B |f|\rangle \ge \langle f, T_B f\rangle = \lambda_0 \|f\|_2^2$, forcing $|f(x)||f(y)| = f(x) f(y)$ a.e. (so $f$ does not change sign a.e.); then $\Omega_B := \lambda_0^{-1} T_B |f|$ is strictly positive, continuous, and $G^V$-invariant (since $J_G T_B = T_B$). No second orthogonal top eigenfunction can exist because it would have to change sign.

*`PairWeight` axioms:* Positivity and axis-permutation symmetry (`pos`, `swap`) are immediate from the definition of $Z_G$. Writing $W(a, b) = \sum_{j \ge 0} \lambda_j^a$ with $\lambda_j \ge 0$: submultiplicativity $\sum \lambda_j^{a+c} \le (\sum \lambda_j^a)(\sum \lambda_j^c)$ is elementary for nonnegative reals, and log-convexity $(\sum \lambda_j^{a+1})^2 \le (\sum \lambda_j^a)(\sum \lambda_j^{a+2})$ is Cauchy–Schwarz applied to $\lambda_j^{a/2}\cdot \lambda_j^{(a+2)/2}$. Finally, $\frac{1}{d}\operatorname{Re}\operatorname{Tr}\rho(U_P) \ge -1$ on all $6 a b n_2 n_3$ plaquettes gives $\log W(a, b) \ge -6\beta n_2 n_3 a b$. $\square$

### 4.2 `Theorem CUB-UNIV(G)`: Center-Free Untwisted Cubic-Defect Consumer for Every Compact Simple $G$ (PROVED modulo CITED abstract `Theorem S`)

**Statement.** Let $G$ be any compact simple Lie group with faithful unitary representation $\rho: G \hookrightarrow U(d)$ and Wilson partition functions $Z_G(\beta; N^4)$ as in `Theorem OS-UNIV(G)`. Define the untwisted cubic pressure defect
$$\Phi_G(\beta; N, q) := q^4 \log Z_G(\beta; N^4) - \log Z_G(\beta; (qN)^4) \;\ge\; 0.$$
Suppose that at coupling $\beta > 0$ and integers $N \ge 3$, $q \ge 3$,
$$\Phi_G(\beta; N, q) \;\le\; \frac{q - 1}{27 \cdot 5042}. \tag{C-UNIV}$$
Then:
1. *(Exact untwisted `Theorem S` seed, PROVED):* On the periodic spatial cube of side $2 n'$ with $n' := q N$, the full untwisted thermal sum $\theta_{(2n')^3}(n') := \sum_{j \ge 1} (\lambda_j / \lambda_0)^{n'}$ satisfies
   $$\theta_{(2n')^3}(n') \;<\; \frac{1}{5041}. \tag{SEED-G}$$
2. *(Volume-uniform mass gap on all dyadic cubes, CITED abstract `Theorem S`, rows 697–699, Lean-checked for arbitrary `TorusData` in `lean/gapchain/GapChain/TheoremS.lean`):* For every integer $k \ge 0$, the transfer operator $T_{(2^{k+1} q N)^3}$ of $G$-Wilson Yang–Mills at coupling $\beta$ satisfies
   $$\log\frac{\lambda_0\bigl((2^{k+1} q N)^3\bigr)}{\lambda_1\bigl((2^{k+1} q N)^3\bigr)} \;\ge\; \frac{0.04}{q N} \;>\; 0.$$
   In particular, along any cutoff sequence $a_K = L^{-K}$ with bare couplings $\beta_K$, if (C-UNIV) holds at fixed physical $n_0, q \ge 3$ ($N_K = n_0 L^K$) along an infinite subsequence of cutoffs $K$, then the lattice theory has a **cutoff-uniform physical mass gap** $\Delta_G \ge \frac{0.04}{q n_0} > 0$ and exponential time/space clustering of all local gauge-invariant observables on every infinite-volume limit of the dyadic cubes $(2^{k+1} q N_K)^3$—**with zero use of center symmetry $Z(G)$** (covering $G_2, F_4, E_8$, and $\mathrm{SO}(3)$ identically!).

**Proof of (1).** By `Theorem OS-UNIV(G)`, every two-period slice of $Z_G(\beta; \cdot)$ satisfies all axioms of `PairWeight` and `TorusData` (`TheoremS.lean` L25–31, `CubicDefect.lean` row 1930). Write $F(a; B) := \log Z_G(\beta; a, B) = a \log\lambda_0(B) + g_B(a)$ where $g_B(a) = \log(1 + \theta_B(a)) \ge 0$ is non-increasing in $a$.
1. By `Theorem CP` (row 1930 §2.2, using only `submul` and `swap` three times in space and monotonicity $g_{(qN)^3}(qN) \le g_{(qN)^3}(N)$ in time):
   $$(q - 1)\, g_{(qN)^3}(N) \;\le\; q F(N; (qN)^3) - F(qN; (qN)^3) \;\le\; q^4 F(N; N^3) - F(qN; (qN)^3) = \Phi_G(\beta; N, q).$$
   Hence $g_{(qN)^3}(N) \le \frac{1}{27\cdot 5042}$.
2. Applying `PairWeight.lemmaE'` (side enlargement $g_{R[i := h]}(a) \le \frac{h}{b - a} g_{R[i := b]}(a)$ for $3 \le a < b \le h$, Lean-checked abstractly in `TheoremS.lean` and `CubicDefect.lean`) once along each of the three spatial axes with $a = N$, $b = qN$, $h = 2qN$ multiplies $g$ by $\bigl(\frac{2qN}{qN - N}\bigr)^3 = \bigl(\frac{2q}{q-1}\bigr)^3 \le 27$ (since $q \ge 3$; verified in `verify_skeleton_neon.py`):
   $$g_{(2qN)^3}(N) \;\le\; 27\, g_{(qN)^3}(N) \;\le\; \frac{1}{5042}.$$
3. Since $e^x = \sum_{m=0}^\infty x^m/m! < \sum_{m=0}^\infty x^m = (1 - x)^{-1}$ for $x \in (0, 1)$, we obtain
   $$\theta_{(2qN)^3}(N) = e^{g_{(2qN)^3}(N)} - 1 \;\le\; e^{1/5042} - 1 \;<\; \frac{1/5042}{1 - 1/5042} = \frac{1}{5041}.$$
4. Finally, setting $n' := qN > N$ and using monotonicity of $t \mapsto \theta_B(t)$ yields $\theta_{(2n')^3}(n') = \theta_{(2qN)^3}(qN) \le \theta_{(2qN)^3}(N) < 1/5041$. Part (2) follows immediately from `Theorem S` (rows 697–699, `TheoremS.lean`). $\square$

*(Remark: Replacing `Theorem S` by `Theorem SH` of row 705/707 at aspect $r = 2q \ge 24$ relaxes the constant $1/(27\cdot 5042)$ in (C-UNIV) to $1/100$ with the same center-free proof.)*

### 4.3 `Proposition PARAMAG(G)`: Universal Non-Abelian Paramagnetic Instability Across All Compact Simple Lie Groups (PROVED)

To ground **Module C (`C0`)** explicitly for every compact simple $G$, let $\mathfrak{g}$ be the compact simple Lie algebra of $G$ with Hermitian generators $T^a$ ($[T^a, T^b] = i f^{abc} T^c$, Killing normalization $\sum_{\alpha \in \Phi(G)} \alpha(H)^2 = h^\vee(G) \|H\|^2$ for every Cartan element $H \in \mathfrak{t}$, where $\Phi(G)$ is the root system of $\mathfrak{g}_{\mathbb{C}}$ and $h^\vee(G) \ge 2$ is the dual Coxeter number: $h^\vee = N$ for $\mathrm{SU}(N)$, $N-2$ for $\mathrm{SO}(N)$, $N+1$ for $\mathrm{Sp}(N)$, and $4, 9, 12, 18, 30$ for $G_2, F_4, E_6, E_7, E_8$).

**Proposition PARAMAG(G) (PROVED; rational/root checks in `verify_skeleton_neon.py`).** Consider the constant Cartan chromomagnetic background $A_2(x) = b x_1 H$ ($A_1 = A_3 = A_4 = 0$, $H \in \mathfrak{t}$, $\|H\| = 1$, $b > 0$), with field strength $F_{12} = -F_{21} = b H$, in 4D background Feynman gauge ($D_\mu a_\mu = 0$). Then:
1. The quadratic Yang–Mills fluctuation operator on $\mathfrak{g}_{\mathbb{C}}$-valued 1-forms is $\mathcal{O}_{\mu\nu} = -D_B^2 \delta_{\mu\nu} + 2 i \operatorname{ad}(F_{\mu\nu})$.
2. For every root $\alpha \in \Phi(G)$ with $q_\alpha := \alpha(H) b \neq 0$, the spectrum of $\mathcal{O}$ on the $(1, 2)$-polarized root sector $E_\alpha \otimes \mathbb{C}^2_{(1,2)}$ at longitudinal momentum $(k_3, k_4) \in \mathbb{R}^2$ is
   $$\lambda_{n, \pm}(\alpha, k_3, k_4) = k_3^2 + k_4^2 + (2n + 1)|q_\alpha| \pm 2|q_\alpha| \qquad (n = 0, 1, 2, \dots).$$
   In particular, **every non-zero root $\alpha$ produces a strictly negative Landau mode** $\lambda_{0,-}(\alpha, 0, 0) = -|q_\alpha| < 0$ (absent for $U(1)$, where $\Phi(U(1)) = \emptyset$).
3. In the UV Schwinger proper-time window $s \in [\Lambda_{\mathrm{UV}}^{-2}, \mu^{-2}]$ with $\mu^2 \gg |q_\alpha|$ (so $s|q_\alpha| \ll 1$, after exact cancellation of the two $(3, 4)$-longitudinal polarizations against the two Faddeev–Popov scalar ghosts), each root contributes $\frac{\cosh(2 s |q_\alpha|)}{\sinh(s |q_\alpha|)} = \frac{1}{s|q_\alpha|} + \bigl(2 - \frac{1}{6}\bigr) s|q_\alpha| + O(s^3)$, splitting the universal asymptotic-freedom coefficient $b_0(G) = \frac{11 h^\vee(G)}{48\pi^2}$ into orbital diamagnetism ($-\frac{1}{6}$) and non-abelian spin paramagnetism ($+2 = +\frac{12}{6}$); at $s \to \infty$ the negative mode $e^{+s|q_\alpha|}$ drives the infrared instability that must be stabilized non-perturbatively by the quartic $[a, a]^2$ self-interaction.

**Proof.** Expanding $\frac{1}{4}\operatorname{tr}(F_{\mu\nu}(A+a)^2)$ to quadratic order in $a$ and adding the background Feynman gauge-fixing term $\frac{1}{2}\operatorname{tr}((D_\mu a_\mu)^2)$ gives, after integrating $-\frac{1}{2}\operatorname{tr}((D_\mu a_\nu)(D_\nu a_\mu))$ by parts and using $[D_\mu, D_\nu] = -i\operatorname{ad}(F_{\mu\nu})$,
$$\frac{1}{2}\int \operatorname{tr}\Bigl(a_\mu (-D_B^2 \delta_{\mu\nu}) a_\nu + 2 i\, a_\mu [F_{\mu\nu}, a_\nu]\Bigr)\,d^4x.$$
On a root eigenvector $E_\alpha$ ($[H, E_\alpha] = \alpha(H) E_\alpha$), $-D_1^2 - D_2^2 = -\partial_1^2 + (p_2 - q_\alpha x_1)^2$ is a 1D harmonic oscillator with eigenvalues $(2n + 1)|q_\alpha|$ ($n \ge 0$), while the spin-magnetic matrix $M_{\mu\nu} = 2 i \operatorname{ad}(F_{\mu\nu})$ on $\{1, 2\}$ is $\begin{pmatrix} 0 & 2 i q_\alpha \\ -2 i q_\alpha & 0 \end{pmatrix}$ with eigenvalues $\pm 2|q_\alpha|$. Summing over Landau levels $n \ge 0$ gives $\sum_{n=0}^\infty (e^{-s(2n+3)|q_\alpha|} + e^{-s(2n-1)|q_\alpha|}) = \frac{e^{-3s|q_\alpha|} + e^{s|q_\alpha|}}{1 - e^{-2s|q_\alpha|}} = \frac{\cosh(2 s |q_\alpha|)}{\sinh(s |q_\alpha|)}$. Multiplying by the 2D Landau degeneracy $\frac{|q_\alpha|}{2\pi}$, the 2D longitudinal integral $\frac{1}{4\pi s}$, the real-determinant factor $-\frac{1}{2}$, and summing over $\alpha \in \Phi(G)$ yields the logarithmic counterterm $-\frac{11}{96\pi^2}(\sum_{\alpha \in \Phi}\alpha(H)^2) b^2 \cdot 2\log(\Lambda_{\mathrm{UV}}/\mu) = -\frac{11 h^\vee(G)}{48\pi^2} b^2 \log(\Lambda_{\mathrm{UV}}/\mu)$ against the classical density $\frac{1}{2g^2} b^2$, giving $\Delta(g^{-2}) = -2 b_0(G)\log(\Lambda_{\mathrm{UV}}/\mu)$ with $b_0(G) = \frac{11 h^\vee(G)}{48\pi^2}$. $\square$

---

## 5. Complete Leaf Ledger: Standing, Independence, and Non-Circularity Check

Every leaf of the master tree in §3 is tabulated below with its exact standing (`PROVED`, `CITED`, or `OPEN`), whether it is **hard analysis** vs. **new non-perturbative mathematics**, and its explicit non-restatement check.

| Leaf ID | Exact Mathematical Statement | Standing | Nature of Gap | Non-Restatement / Filter Check |
|---|---|---|---|---|
| **A1–A2** | Faithful unitary rep $\rho$, Wilson action, `Theorem OS-UNIV(G)` (positive trace-class $T_B$, simple $\lambda_0$, `PairWeight` axioms for ALL compact simple $G$) | **PROVED** (§4.1; `verify_skeleton_neon.py`) | Closed (author only; pending cross-check & Lean) | Works for all $G$, incl. $G_2, F_4, E_8$ (passes F3) |
| **A3** | `LG1(G)`: all coordinate & diagonal mirror RP for periodic DLR states of $G$-Wilson | **CITED / PROVED for SU(2)** (`library/lg1.md`; `t0-tree.md` B01) | Routine Lie-group extension of `lg1.md` (zero RG imports) | Uses `Theorem OS-UNIV(G)` on adapted split tori |
| **A4-I** | `Theorem CUB-UNIV(G)`: $\Phi_G(\beta; N, q) \le \frac{q-1}{27\cdot 5042} \implies$ `Theorem S` seed $< 1/5041 \implies$ gap $\ge 0.04/(qN)$ on all dyadic cubes | **PROVED** (§4.2) modulo **CITED** abstract `Theorem S` (`TheoremS.lean`) | Closed modulo porting `TheoremS` $\to$ `ExpClusters` to general $G$ | Center-free consumer (passes F3); no `neutralProj` |
| **A4-II** | `Theorem MET(G)` + `Drift(G)` + orbit-pin extension (rows 2005, 2009 §2, 2033, 2039, 2055; checks 2007, 2013, 2052, 2053) | **CITED** (checked for SU(2) except row 2055) | Routine generalization from $S^3$ to compact $G$ with bi-invariant Killing metric + check of row 2055 | Kernel-general, no floor in $\beta$ (`MARGIN`), center-free |
| **B1** | Balaban flat propagators, lattice Uhlenbeck gauge, constrained backgrounds & propagators (`F0–F5, LU, A1–A3`) for compact $G$ | **CITED** (Balaban CMP 89–102; checked SU(2) ports `library/t0-tree.md` §3) | Porting/rebuilding Killing-norm constants for general $G$ | Established UV backbone |
| **UV-L1** | Hereditary complex domain admission `(D4)`, `WF7`, healed deletion/restriction (`2.10`/`2.13`), non-circular constant ordering (`C4`), real label positivity (`CA-I Prop. 4.32`) for general $G$ | **OPEN** (`library/t0-skeleton.md` §5; `t0-tree.md` §3) | **Hard UV analysis** (no new physics; same core open leaves as Sussman–Alpoge's `T0`) | Independent of mass gap; required for existence |
| **UV-L2** | Individual-step one-loop running $b_0(G) = \frac{11 h^\vee(G)}{48\pi^2}$ + **uniform $O(1)$ scale-lock** tying $\beta_K(G)$ to physical box coupling $u_t$ (eliminating $o(K)$ drift of check 2057 §1.5) | **OPEN** (partial: `YM4_1400.tex` L90976 for homogeneous germ; scale-lock open) | **Hard UV analysis** | Strictly weaker than mass gap; fixes a universal calibration gap |
| **UV-L3** | Multi-field local source bounds `D1(G)` and multiplicative operator renormalization $Z_{\alpha\beta}(a_K, r_0)$ for full finite-spin local gauge-invariant polynomial algebra $\mathfrak{A}_G$ | **OPEN** (scalar $\operatorname{tr}(F^2)$ is SA's `D1` / `J2`) | **Hard UV analysis** (composite operator mixing) | Required for full Jaffe–Witten observable algebra |
| **C0** | `Proposition PARAMAG(G)`: exact negative Landau eigenvalue $-|\alpha(H)|b < 0$ and $(2 - 1/6 = 11/6)$ split for ALL compact simple $G$ | **PROVED** (§4.3; `verify_skeleton_neon.py`) | Closed (continuum/quadratic level; lattice Cartan-background counterpart routine) | Strictly separates all compact simple $G$ from $U(1)$ (F1) and handles $G_2, F_4, E_8$ (F3) |
| **CORE-L1** | *(Route C-I, Shelf)* Explicit small-stride ($L = 2, 3$) Balaban/Dimock exponentially decaying RG decrement $\mathcal{K}_{\mathrm{SF}}(Lr) \le \mathcal{K}_{\mathrm{SF}}(r) - c_1(G)$ for $\mathcal{K}_{\mathrm{SF}}(r) \ge y_{\mathrm{pert}}(G)$, uniform in $K$ | **OPEN** (evades row 1959/1960 by keeping order-$y$ exponentially decaying quadratic kernel) | **Hard quantitative perturbation theory** | Explicitly NOT the Millennium crux; reduces non-perturbative problem to compact interval $[\mathcal{K}_{\mathrm{crit}}, y_{\mathrm{pert}}]$ |
| **CORE-L2** | *(Route C-I, CRUX)* **All-coupling order-one instability:** $\mathcal{K}_{\mathrm{SF}}(Lr; \beta_K) \le \mathcal{K}_{\mathrm{SF}}(r; \beta_K) - \delta_G(\mathcal{K}_{\mathrm{SF}}(r))$ with $\inf_{[\mathcal{K}_{\mathrm{crit}}, y_{\mathrm{pert}}]} \delta_G > 0$, uniform in $K$ | **OPEN — THE MILLENNIUM CRUX** | **NEW NON-PERTURBATIVE MATHEMATICS REQUIRED** | **Not a restatement** (one scale step on a finite box of side $r$, NOT an infinite-volume gap); directly engages **all six filters F1–F6** |
| **CORE-L3** | *(Route C-I, IR Trigger)* Small cross-boundary stiffness $\mathcal{K}_{\mathrm{SF}}(r_*; \beta_K) \le \mathcal{K}_{\mathrm{crit}}(G)$ (over a finite family of Cartan/twisted boundary fields) implies `A4-I` (`CUB-UNIV`) or `A4-II` (`MET`/`Drift`) | **OPEN** | **Hard non-perturbative bridge** | Non-trivial: must rule out hidden massless modes decoupled from Cartan flux (uses exact locality of pure Yang–Mills) |
| **CORE-L4** | *(Route C-II, Diagnostic)* Exact $U(1)$ failure channel of minimal calibrated slab flux $F_{ji,v}$ (row 2055 (8)) and identification of the non-abelian commutator term in that channel | **OPEN** | **Concrete analytical computation** | Immediate viability test for Route C-II |
| **CORE-L5** | *(Route C-II, CRUX)* Hierarchical slab-doubling flux contraction $F^{(b)} \to F^{(2b)}$ driving row/col sums $\le 1/16$ and entries $\le 1/(16 b_K^3)$ at fixed physical $b_0$, uniformly in $K$ | **OPEN — ALTERNATIVE MILLENNIUM CRUX** | **NEW NON-PERTURBATIVE MATHEMATICS REQUIRED** | Bypasses `CORE-L1`, `WRAP-H`, and $y_F > 2^{2800}$ completely; feeds `A4-II` directly (note: monolithic `(F)` at one $b_0$ is nearly as strong as the gap itself, so the hierarchical doubling step is the essential non-restatement content!) |
| **RECON-L1** | Tensorial $O(4)$ invariance (`E1`) for finite-spin local operators in $\mathfrak{A}_G$ via Sussman–Alpoge's `UI` $\to$ `PD` $\to$ `AK` $\to$ `TU` $\to$ `AC` (plus `TU10(G)`) | **OPEN** (scalar $\mathrm{SU}(2)$ `RO1` proved/refereed conditionally in `library/ro1.md`) | **Hard harmonic/OS analysis** | Independent of mass gap; simplified by unique vacuum from `D2` |
| **RECON-L2** | Multi-field tensorial Osterwalder–Schrader II reconstruction on the diagonal-flat Schwartz domain (`E0'–E4` $\implies$ Minkowski Wightman axioms for $\mathfrak{A}_G$) | **OPEN** (scalar `WR1` proved conditionally in `library/wr1.md`; OS II cited) | **Standard-to-hard reconstruction** | Purely axiomatic once `D1–D3` hold |
| **RECON-L3** | Non-triviality `NT1 + NT2(G)`: short-distance 2-point and 3-point ($\operatorname{tr} F^2$, $\operatorname{tr} F^3$) asymptotic-freedom matching with $b_0(G)$ and $f^{abc} \neq 0$ | **OPEN** (`F2`/`F3` partial in SA; 3-gluon vertex & general $G$ open) | **Hard UV comparison** (conditional on `UV-L1`–`UV-L3`) | Separates continuum theory from free/Gaussian and non-YM limits |

---

## 6. How Each Part of `YM4(G)` Assembles (Proof of the Top-Level Implication)

**Theorem ASSEMBLY (PROVED as a conditional implication from the leaves of §5).** Assume all open leaves of Modules B, C (either Route C-I or Route C-II), and D hold for a compact simple Lie group $G$. Then `YM4(G)` holds for $G$.

**Assembly check (step by step):**
1. **Lattice measure and RG trajectory (`A1` + `A2` + `UV-L1` + `UV-L2`):** For the faithful representation $\rho: G \hookrightarrow U(d_G)$, `Theorem OS-UNIV(G)` gives exact reflection-positive trace-class transfer matrices $T_B$ at every spacing $a_K = L^{-K}$ and bare coupling $\beta_K(G)$. `UV-L1` and `UV-L2` produce the asymptotically free trajectory $\beta_K(G) \sim 4 b_0(G) K \log L$ with $O(1)$ physical scale-lock at $r_0$ and uniform UV stability.
2. **Uniform physical mass gap on the lattice (`CORE(G)` + `A4`):**
   - *Under Route C-I:* `C-I.1` initializes $\mathcal{K}_{\mathrm{SF}}(r_0; \beta_K) \le y_0 < \infty$ uniformly in $K$. Iterating `CORE-L1` finitely many times brings $\mathcal{K}_{\mathrm{SF}}$ below $y_{\mathrm{pert}}(G)$; iterating `CORE-L2` at most $\lceil (y_{\mathrm{pert}} - \mathcal{K}_{\mathrm{crit}})/\delta_{\min}\rceil$ times reaches a $K$-independent physical scale $r_* = L^M r_0$ with $\mathcal{K}_{\mathrm{SF}}(r_*; \beta_K) \le \mathcal{K}_{\mathrm{crit}}(G)$ for all late $K$. `CORE-L3` then discharges `A4-I` (`Theorem CUB-UNIV(G)`) or `A4-II` (`Theorem MET(G)` / `Drift(G)`), yielding a cutoff-uniform, volume-uniform physical mass gap $\Delta(G) > 0$ and exponential clustering on all large periodic cubes.
   - *Under Route C-II:* Iterating `CORE-L5` across finitely many slab doublings discharges `A4-II` directly on the bare Wilson transfer $T_G^{b_K}$ at fixed physical slab thickness $b_0$ for all late $K$, yielding the same uniform physical mass gap $\Delta(G) > 0$ and exponential clustering without ever touching `CORE-L1`, `WRAP-H`, or $y_F > 2^{2800}$.
3. **Continuum limit, unique vacuum, and exponential OS4 (`A3` + `UV-L3` + Step 2 $\implies$ `D1` + `D2`):** By `UV-L3`, the renormalized connected Schwinger functions of $\mathfrak{A}_G$ satisfy cutoff-uniform local source bounds and factorial growth on separated tuples (`D1`). Diagonal extraction along a subsequence of cutoffs yields a continuum Schwinger hierarchy $S_n$ with diagonal-flat extension `E0'`, symmetry/reality `E3`, and all-mirror reflection positivity `E2` (from `A3` = `LG1(G)`). Because exponential clustering holds uniformly in cutoff and volume at rate $\Delta(G) > 0$ (Step 2), it passes verbatim to the continuum limit `S_n`, forcing $\ker H = \mathbb{C}\Omega$ (unique vacuum), $\operatorname{spec}(H) \subset \{0\} \cup [\Delta(G), \infty)$ (`D2`), and exponential OS4 clustering—bypassing `PL3` and `PH1` completely.
4. **$O(4)$ invariance, Wightman reconstruction, and non-triviality (`RECON-L1` + `RECON-L2` + `RECON-L3`):** `RECON-L1` upgrades hypercubic invariance + all-mirror RP + `TU10(G)` to full $\mathbb{R}^4 \rtimes O(4)$ Euclidean covariance (`E1`). `RECON-L2` (multi-field OS II reconstruction) produces the Minkowski Wightman QFT $(\mathcal{H}, \Omega, U(a, \Lambda), \{\phi_\alpha\}_{\alpha \in \mathfrak{A}_G})$ inheriting the unique vacuum and mass gap $\operatorname{spec}(H) \subset \{0\} \cup [\Delta(G), \infty)$. Finally, `RECON-L3` establishes non-triviality and perturbative asymptotic-freedom identification with 4D $G$-Yang–Mills. $\square$

---

## 7. Concrete Mathematical Strategy for Attacking the Core (`CORE-L2` vs. `CORE-L5`) (ARGUED)

If one asks *how* a mathematician could actually attack the single deepest open leaf (`CORE-L2`, or alternatively `CORE-L5`), our analysis isolates three concrete, non-circular lines of attack—ordered by technical plausibility:

1. **Line 1 — Variational Paramagnetic Flux-Lowering Inequality for `CORE-L2` (Most Direct Engagement with Non-Abelian Physics):**
   - Because $\mathcal{K}_{\mathrm{SF}}(Lr)$ is proportional to the free-energy difference $F(Lr; \eta) - F(Lr; 0) = -\log Z(Lr; \eta) + \log Z(Lr; 0)$, bounding $\mathcal{K}_{\mathrm{SF}}(Lr)$ from **above** requires a **lower bound on $Z(Lr; \eta)$** (Gibbs/Bogoliubov–Peierls variational principle: $-\log Z \le \mathbb{E}_\nu[S] - H(\nu)$) matched against the $\eta = 0$ background!
   - **Key idea:** In a block of side $Lr$ carrying coarse Cartan magnetic flux $B$, construct a **non-abelian trial fluctuation measure $\nu_B$** built by exciting the exact negative-eigenvalue paramagnetic Landau modes of `Proposition PARAMAG(G)` ($\lambda_{0,-}(\alpha) = -|\alpha(H)|b < 0$) stabilized at finite amplitude by the quartic $[A, A]^2$ term (a rigorous finite-volume realization of the Nielsen–Olesen / Ambjørn–Olesen magnetic vortex-liquid state, which works for **every** compact simple $G$, including $G_2, F_4, E_8$, because it uses root-space charged gluons rather than center vortices!).
   - **Exact technical obstacle to overcome:** Controlling the exact entropy-minus-action gain of $\nu_B$ relative to the *interacting* $\eta = 0$ measure at $g_{\mathrm{eff}}^2 \sim O(1)$ (not merely relative to a classical flat saddle!), while respecting gauge invariance and lattice reflection positivity.
2. **Line 2 — Hierarchical Quotient Optimal-Transport / Slab-Flux Renormalization (`CORE-L4` $\to$ `CORE-L5`):**
   - Start immediately with `CORE-L4` (computing the exact failing transverse magnetic mode of row 2055's `(F)` in 4D $U(1)$).
   - Attempt to prove a **two-step slab composition inequality** showing how the non-abelian gauge-orbit projection $J_G$ on the middle slice of a $2b$-slab couples the transverse zero-momentum magnetic mode into higher-frequency non-abelian modes (via the commutator $[A_i, A_j]$ in the orbit-space Laplacian / Singer–Gribov metric), strictly contracting the minimal $W_2$-flux norm across each slab doubling.
   - Advantage: completely eliminates effective-action handoffs, `CORE-L1`, `WRAP-H`, and $y_F > 2^{2800}$.
3. **Line 3 — Rigorous Multiscale Gauge-Covariant Log-Sobolev / Polchinski Flow on the Orbit Space $\mathcal{A}/\mathcal{G}$:**
   - Replace flat Gaussian Polchinski flow (Bauerschmidt–Bodineau) with a **gauge-covariant Yang–Mills heat-flow / Ricci-flow disintegration** on the compact orbit space $\mathcal{C}_K = G^{E_K}/G^{V_K}$, exploiting the **positive curvature of the orbit space $\mathcal{A}/\mathcal{G}$** (Feynman 1981; Singer 1978; Babelon–Viallet 1981) to supply a positive drift term absent in flat abelian $U(1)$!
   - Exact technical obstacle: the orbit space $\mathcal{A}/\mathcal{G}$ has stratified singularities (reducible connections) and its non-local Riemannian metric involves $(-\Delta_A)^{-1}$, whose behavior near the Gribov horizon is currently uncontrolled in 4D.

---

## 8. Exact Verification Record

Ran `python3 -I -B ym4d-crux-sketch-neon/verify_skeleton_neon.py` (exact `fractions.Fraction` arithmetic, no floats in assertions):
- `PASS: Killing-Cartan dual Coxeter and 1-loop/2-loop beta-function identities (incl. SU(2), SU(3), G_2)` (including exact $\mathrm{SU}(2)$ slope $4 \cdot 2 b_0(\mathrm{SU}(2)) = 11/(3\pi^2)$ and explicit root sums for $\mathrm{SU}(2)$, $\mathrm{SU}(3)$, $G_2$);
- `PASS: cosh(2x)/sinh(x) = 1/x + (2 - 1/6) x + O(x^3) = 1/x + 11/6 x + 127/360 x^3 + ...`;
- `PASS: Theorem CUB-UNIV(G) exact rationals (exp(1/5042)-1 <= 1.9835366393e-04 < 1/5041)`;
- `PASS: Gram expansion trace-class binomial identity for U(d)`.

Nothing in this file is Lean-checked.

RESULT: Independent full-Millennium proof skeleton YM4(G) written for EVERY compact simple Lie group G (including center-trivial G_2, F_4, E_8 and SO(3)), restructured into four coupled modules (LAT(G), UV(G), CORE(G), RECON(G)) with zero reliance on center symmetry Z(G). PROVED by hand (author only; exact algebraic checks in ym4d-crux-sketch-neon/verify_skeleton_neon.py): (1) Theorem OS-UNIV(G), proving positive trace-class transfer operators, simple top eigenvalue, and all five PairWeight/TorusData axioms for arbitrary compact Lie groups G via exact U(d) tensor-power Gram expansion; (2) Theorem CUB-UNIV(G), proving that the untwisted cubic pressure defect Phi_G(N, q) <= (q-1)/(27*5042) implies the center-free Theorem S seed < 1/5041 and hence a volume-uniform mass gap >= 0.04/(qN) for EVERY compact simple G; (3) Proposition PARAMAG(G), proving the exact negative Landau eigenvalue -|alpha(H)| b < 0 and universal (2 - 1/6 = 11/6) paramagnetic/diamagnetic split of b_0(G) = 11 h^vee(G)/(48 pi^2) for every compact simple G; and (4) Theorem ASSEMBLY, proving that uniform lattice exponential clustering from Module C + A4 bypasses PL3 plateau and PH1 phase-decomposition machinery to yield unique vacuum, exponential OS4, and mass gap Delta(G) > 0 directly. Open leaves isolated into three hard-analytic builds (UV-L1..UV-L3 extending Balaban/Sussman-Alpoge to general G, O(1) scale lock, and full finite-spin observable algebra A_G; RECON-L1..RECON-L3 for tensorial O(4), multi-field OS II, and 3-gluon NT2(G)) plus the ONE true Millennium crux—crossing g_eff^2 ~ O(1)—factorized into two independent center-free leaf packages: Route C-I (CORE-L1 perturbative shelf + CORE-L2 non-abelian paramagnetic stiffness decrement K_SF(Lr) <= K_SF(r) - delta_G + CORE-L3 IR trigger) and Route C-II (CORE-L4 U(1)-vs-G slab-flux channel anatomy + CORE-L5 hierarchical slab-doubling flux contraction bypassing effective actions and y_F > 2^2800).
