# Attacking 4D Yang–Mills Existence and Mass Gap: Phase A Strategy

---

## 1. Executive Thesis & Target Assessment

### 1.1 Verdict on the Working Target ($G = SU(2)$)

**Keep $SU(2)$ on $\mathbb{R}^4$ (full Osterwalder–Schrader axioms with $ISO(4)$ covariance, temperateness/growth, reflection positivity, clustering, non-triviality, and mass gap $\Delta > 0$) as the primary theorem target—do not retreat to $d < 4$ and do not pivot to $SU(N)$ at large $N$—but make three surgical refinements to how the target is formulated so that it is both maximally tractable on two machines and an unobstructed bridge to all compact simple gauge groups $G$.**

Why $SU(2)$ is the right concrete summit:
1. **Zero loss of essential difficulty.** Every genuine four-dimensional obstruction—tree-level marginality ($d=4$), non-Abelian antiscreening ($\beta_0 = \frac{11}{24\pi^2} > 0$, $\beta_1 = \frac{17}{96\pi^4} > 0$), infinite-step logarithmic UV running, Gribov ambiguity in global covariant gauges, restoration of continuous $O(4)$ rotational symmetry from a reflection-positive UV cutoff, and dimensional transmutation ($\Delta \sim a^{-1} e^{-1/(2\beta_0 g_0^2(a))}$)—is 100% present in $SU(2)$.
2. **Decisive quantitative advantages for computer-assisted bounds.** Any rigorous proof must cross an $O(1)$-coupling crossover window where qualitative asymptotics fail. On two machines, group dimension controls everything: $\dim SU(2) = 3$ (versus $\dim SU(3) = 8$, $\dim E_8 = 248$). Moreover, $SU(2) \cong S^3 \subset \mathbb{R}^4$ gives unit-quaternion arithmetic, constant positive Ricci curvature $\mathrm{Ric}_{S^3} = 2 g_{S^3} > 0$, real Chebyshev characters $\chi_j(\theta) = \frac{\sin((2j+1)\theta)}{\sin\theta} = U_{2j}(\cos\theta)$ with $j \in \frac{1}{2}\mathbb{Z}_{\ge 0}$, closed-form rational-square-root Wigner $6j$-symbols, and vanishing symmetric cubic Casimir $d^{abc} = 0$.
3. **Why Large-$N$ ($SU(N)$, $N \to \infty$) is a trap, not a shortcut.** $N = \infty$ is not a compact simple Lie group; planar perturbation theory still diverges factorially due to UV/IR renormalons (which are not $1/N$-suppressed); the 4D Makeenko–Migdal loop equation remains unsolved; large-field polymer entropy explodes as $O(N^2)$, shrinking rigorous RG convergence radii like $1/N^2$; and $1/N$ expansions are non-Borel-summable back to finite $N$.

### 1.2 Three Refinements to Make $SU(2)$ the Optimal Path to the Full Clay Problem

To ensure our $SU(2)$ proof does not paint us into a corner when upgrading to *"any compact simple gauge group $G$"* (Jaffe–Witten), and to eliminate avoidable technical friction right now:

1. **Exploit Bare-Action Freedom: Use the Menotti–Onofri Heat-Kernel Lattice Action (Alongside Wilson as Benchmark).**
   - The Clay problem asks for *existence of continuum quantum Yang–Mills on $\mathbb{R}^4$*, **not** specifically for convergence of Wilson's single-plaquette cosine action $S_W = -\frac{\beta}{2}\sum_p \mathrm{Tr}(U_p)$. We are 100% free to choose *any* bare lattice action on $a\mathbb{Z}^4$ that has the right classical continuum limit / UV universality class and satisfies exact Osterwalder–Seiler reflection positivity.
   - By Osterwalder–Seiler (1978), any single-plaquette Boltzmann weight $w(U_p) = \sum_R d_R c_R \chi_R(U_p)$ with **strictly positive character coefficients $c_R > 0$** yields exact reflection positivity on $a\mathbb{Z}^4$.
   - The **Menotti–Onofri heat-kernel weight** $w_{\mathrm{HK}}(U_p; t) = K_t^G(U_p) = \sum_R d_R e^{-C_2(R) t} \chi_R(U_p)$ (with $t = g_0^2 / 2$, so for $SU(2)$, $C_2(j) = j(j+1)$ and $u_j(t) = e^{-j(j+1)t}$) has three massive advantages over Wilson's action:
     - *Super-exponential character decay* $e^{-j(j+1)t}$ (truncating at $j_{\max} = 5$ at $t = 0.5$ [$\beta_{\mathrm{eff}} \approx 4$] incurs uniform global error $< 10^{-7}$ over all of $SU(2)$).
     - *Exact Riemannian Gaussian behavior* $\log K_t^G(e^X) = \text{const} - \frac{\|X\|^2}{2t} + \dots$ up to the injectivity radius, matching continuum heat kernels.
     - *Zero bulk lattice-artifact phase transitions for all compact simple $G$*: for $SU(N \ge 5)$, $SO(3)$, and exceptional groups, naive fundamental/adjoint Wilson actions suffer bulk first-order phase transitions separating strong and weak coupling on the real axis, whereas $K_t^G$ remains smooth and strictly positive for all $t \in (0, \infty)$ and all compact simple $G$.

2. **Never Rely on Center Symmetry $Z(G)$ or Area-Law Confinement.**
   - A widespread physics misconception equates the Yang–Mills mass gap with area-law confinement driven by center vortices ($Z(SU(2)) = \mathbb{Z}_2$).
   - **Jaffe–Witten do not ask for an area law—they ask for a mass gap $\Delta > 0$—and for centerless compact simple groups ($G = G_2, F_4, E_8$, or adjoint $SO(3) = SU(2)/\mathbb{Z}_2$), asymptotic Wilson loops in *every* representation obey a perimeter law** (color charges are screened by dynamical gluons), yet the theory still has a positive glueball mass gap!
   - Therefore, our proof mechanism must target **exponential decay of connected correlations of local gauge-invariant operators** via gauge-invariant block/polymer contraction, writing all structural Lean 4 interfaces parametrically in $(G, \mathfrak{g}, \langle\cdot,\cdot\rangle_{\mathrm{Killing}})$ and specializing only explicit crossover numerical certificates to $G = SU(2)$ first.

3. **Adopt a Two-Stage Observable Target (Localized Flow Probes $\to$ Conserved Stress Tensor) + Explicit Non-Triviality Certificate.**
   - Include Jaffe–Witten's **non-triviality** requirement explicitly in the target theorem: certify via UV perturbation control that the connected 3-point function $S_{3,c}(\rho \hat{x}_1, \rho \hat{x}_2, \rho \hat{x}_3) \neq 0$ at small physical separation $\rho \ll \Lambda_{\mathrm{YM}}^{-1}$, ruling out both trivial vacua and all generalized free fields (which obey Wick's theorem $S_{3,c} \equiv 0$).
   - Construct the continuum theory in **two decoupled observable stages** (detailed in §2.2):
     - **Milestone M1 (Fixed-Radius Localized Gradient-Flow Probes $\mathcal{O}^{(r)}(x)$, $r > 0$):** Requires *zero* UV composite-operator counterterms as $a \to 0$, establishes existence of the infinite-volume continuum measure on coarse probes, full $ISO(4)$ covariance, reflection positivity on $\{x_0 > r\}$, reconstruction of the physical Hilbert space $\mathcal{H}$ and Hamiltonian $H$ with $\mathrm{Spec}(H) \subset \{0\} \cup [\Delta, \infty)$, and $S_{3,c}^{(r)} \neq 0$.
     - **Full Target M2 (Pointlike OS/Wightman Limit $r \to 0^+$):** Taken *inside* the already-$O(4)$-symmetric continuum UV regime for the traceless spin-2 energy-momentum tensor $T_{\mu\nu}(x)$ and topological density $\mathcal{Q}(x) = \mathrm{Tr}(F_{\mu\nu}\tilde{F}_{\mu\nu})(x)$, which require **zero additive $r^{-4}$ vacuum subtraction** and **zero anomalous dimension**, yielding full pointlike OS0–OS4 down to $x_0 > 0$.

---

## 2. What Is the True Shape of the Problem?

Stripped of textbook folklore, 4D Yang–Mills is **neither** a local nonlinear PDE problem, **nor** a subcritical singular SPDE fixed-point problem, **nor** an algebraic geometry/integrability problem.

Its true mathematical shape is a **Three-Regime Multiscale Measure-Theoretic Bridge** across Euclidean length scales $\ell \in [a, \infty)$, enabled by **two structural decouplings** (Symmetry Decoupling and Observable Decoupling) that dissolve classical Catch-22s before a single hard estimate is written.

```
  Bare Lattice (a -> 0)        Deep-UV Handoff (l_iso)       UV Threshold (l_1)          IR Disorder Scale (l_2)        Infinite Volume (l -> inf)
 [Exact RP + Gauge Inv] ----> [O(4) Isotropy Banked] ----> [Analytic UV RG Flow] ====> [FINITE CROSSOVER BRIDGE] ====> [IR Polymer / Dobrushin]
  Heat-kernel K_t on a Z^4     a << l_iso << l_1            g^2(l_1) = g_1^2            l_2 / l_1 = 2^(M/2) finite      Mass gap Delta >= c/l_2 > 0
  OS2 holds for every a > 0    Dim-6/8 anisotropy -> 0      2-loop log staircase        Computer-assisted enclosures    OS0-OS4 + Wightman fields
                                                            (Lean 4 inductive step)     (Lean 4 rational certificate)   + S_{3,c} != 0
```

### 2.1 Structural Pillar I: Decoupling Reflection Positivity (OS2) from $O(4)$ Invariance (OS1)

A major historical paralysis in 4D Yang–Mills is the belief that one's *working representation* must simultaneously preserve exact compact gauge invariance, exact reflection positivity (OS2), and exact continuous $O(4)$ rotational symmetry (OS1). **It does not.**

1. **Banking OS2 permanently at the bare cutoff.**
   Define the approximating sequence of probability measures $\{\mu_a\}_{a \to 0}$ on hypercubic lattices $a\mathbb{Z}^4$ using the Menotti–Onofri heat-kernel plaquette weight $K_{t(a)}^{SU(2)}(U_p)$. By Osterwalder–Seiler (1978), every $\mu_a$ satisfies exact link-reflection and site-reflection positivity on hyperplanes $x_0 = \text{const}$. Because reflection positivity of Schwinger functions
   $$\sum_{i,j=1}^N \overline{c_i} c_j \, S^{(a)}_{n_i + n_j}(\Theta X_i, X_j) \ge 0$$
   is a **closed convex-cone condition**, **any** distributional/pointwise limit $S = \lim_{a \to 0} S^{(a)}$ automatically inherits exact OS2—*regardless* of whether the internal RG blocking kernels, background gauges, or continuum interpolations used *inside the convergence proof* preserve reflection positivity!

2. **Reducing OS1 ($O(4)$ invariance) to deep-UV orientation universality.**
   For any rotation $R \in O(4)$, rotating the evaluation points of $\mu_{a, \mathbb{Z}^4}$ is identical to evaluating on the rotated lattice $a R^{-1}\mathbb{Z}^4$:
   $$S_n^{(a, \mathbb{Z}^4)}(R x_1, \dots, R x_n) = S_n^{(a, R^{-1}\mathbb{Z}^4)}(x_1, \dots, x_n).$$
   Thus $O(4)$ invariance of the continuum limit is **100% equivalent** to proving that $\mu_{a, \mathbb{Z}^4}$ and $\mu_{a, R\mathbb{Z}^4}$ flow to the **same** effective measure at an intermediate deep-UV scale $\ell_{\mathrm{iso}}$ ($a \ll \ell_{\mathrm{iso}} \ll \ell_1$, e.g. $\ell_{\mathrm{iso}} \to 0$ slowly after $a \to 0$) where $g^2(\ell_{\mathrm{iso}}) \ll 1$:
   $$\lim_{a / \ell_{\mathrm{iso}} \to 0} \left\| \mathcal{S}_{\mathrm{eff}, \ell_{\mathrm{iso}}}^{(a, \mathbb{Z}^4)} - \mathcal{S}_{\mathrm{eff}, \ell_{\mathrm{iso}}}^{(a, R\mathbb{Z}^4)} \right\|_{\mathcal{B}} = 0.$$
   **Why this holds cleanly in 4D pure Yang–Mills:** Classify all local gauge-invariant operators of canonical dimension $\le 4$ invariant under the hypercubic group $W(B_4) = S_4 \ltimes (\mathbb{Z}_2)^4$:
   - Dimensions $1, 2, 3$: **None exist** ($\mathrm{Tr}(F_{\mu\nu}) = 0$).
   - Dimension $4$: A general quadratic gauge-invariant form is $\sum_{\mu<\nu, \rho<\sigma} C_{\mu\nu,\rho\sigma}\mathrm{Tr}(F_{\mu\nu}F_{\rho\sigma})$. Invariance under single-axis reflections $x_\alpha \mapsto -x_\alpha$ ($\alpha = 1,2,3,4$) forces $\{\mu,\nu\} = \{\rho,\sigma\}$ (which also kills the parity-odd $\mathrm{Tr}(F\tilde{F})$), and permutation symmetry $S_4$ acts transitively on the $6$ coordinate planes, forcing $C_{\mu\nu,\mu\nu} = c$.
   - Hence **every $W(B_4)$-invariant gauge-invariant local operator of dimension $\le 4$ is proportional to $\sum_{\mu<\nu}\mathrm{Tr}(F_{\mu\nu}^2)$, which is already $O(4)$-invariant!**
   - The leading rotational-anisotropy operator on $\mathbb{Z}^4$ is $\sum_{\mu,\nu}\mathrm{Tr}(F_{\mu\nu} D_\mu^2 F_{\mu\nu})$ of **dimension $6$** (and on the $D_4$ 24-cell sublattice—a spherical 5-design on $S^3$—dimension-6 anisotropy vanishes identically as well, starting only at **dimension $8$**!). Under weak-coupling UV flow, a dimension-6 difference between $a\mathbb{Z}^4$ and $a R\mathbb{Z}^4$ mapped into a common $O(4)$-covariant continuum coarse field at scale $\ell_{\mathrm{iso}}$ decays as $O((a/\ell_{\mathrm{iso}})^2 (\log(\ell_{\mathrm{iso}}/a))^C) \to 0$.

### 2.2 Structural Pillar II: Decoupling Continuum/Gap Existence from Pointlike Composite Renormalization

In 4D Yang–Mills, every non-trivial gauge-invariant local field (such as $\mathrm{Tr}(F^2)$ or $T_{\mu\nu}$) has canonical scaling dimension $\Delta \ge 4$, so its short-distance two-point function scales as $|x - y|^{-8}$ (non-integrable on the diagonal, valid as an OS tempered distribution on non-coincident points $\mathbb{R}^{4n}_{\neq}$). Naive lattice plaquette composites mix with $a^{-4} \mathbf{1}$ and require delicate multiplicative renormalization across all scales.

We decouple this completely via **Compactly Supported Localized Yang–Mills Gradient Flow**:
- Fix a physical ball radius $r > 0$ and a smooth $O(4)$-radial cutoff $\chi(|y - x|/r) \in C_c^\infty(B_r(x))$ with $\chi \equiv 1$ on $B_{r/2}(x)$ and $\chi \equiv 0$ outside $B_r(x)$.
- On any lattice $a\mathbb{Z}^4$ ($a \ll r$), evolve the link variables $U_e(\tau)$ for flow time $\tau \in [0, \tau_0]$ ($\tau_0 = c_0 r^2$, say $c_0 = 1/32$) by the **localized lattice gradient-flow ODE**:
  $$\partial_\tau U_e(\tau) = -\chi_e(x, r) \left(\nabla_e S_W(U(\tau))\right) U_e(\tau), \qquad U_e(0) = U_e.$$
- Evaluate local curvature polynomials at the center $x$ (where $\chi \equiv 1$), e.g. the traceless symmetric spin-2 probe
  $$T^{(r)}_{\mu\nu}(x) := \frac{1}{\alpha_U(r)} \mathrm{Tr}\!\left(G_{\mu\alpha}(x, c_0 r^2) G_{\nu\alpha}(x, c_0 r^2) - \frac{1}{4}\delta_{\mu\nu} G_{\alpha\beta}(x, c_0 r^2)^2\right)$$
  and pseudoscalar probe $\mathcal{Q}^{(r)}(x) := \frac{1}{\alpha_Q(r)} \mathrm{Tr}(G_{\mu\nu}(x, c_0 r^2)\tilde{G}_{\mu\nu}(x, c_0 r^2))$.

Look at what $\mathcal{O}^{(r)}(x) \in \{T^{(r)}_{\mu\nu}(x), \mathcal{Q}^{(r)}(x)\}$ achieves simultaneously:
1. **Strict support inside $B_r(x)$:** Unlike standard parabolic gradient flow on $\mathbb{R}^4$ (whose Gaussian tails leak across $x_0 = 0$ and spoil reflection positivity!), $\chi_e \equiv 0$ outside $B_r(x)$ guarantees that $\mathcal{O}^{(r)}(x)$ depends **only** on links strictly inside $B_r(x)$. Thus for $x_0 > r$, $\mathcal{O}^{(r)}(x)$ lies strictly in $\{y_0 > 0\}$ and satisfies **exact reflection positivity** with $\Theta(T^{(r)}_{\mu\nu}(x)) = \Theta_\mu^{\mu'}\Theta_\nu^{\nu'} T^{(r)}_{\mu'\nu'}(\Theta x)$.
2. **Zero UV operator counterterms as $a \to 0$ at fixed $r > 0$:** On $B_{r/2}(x)$ where $\chi \equiv 1$, interior parabolic smoothing (modulo gauge via DeTurck's trick, Lüscher–Weisz 2011) damps all UV momenta $|p| \gg r^{-1}$ exponentially, making $\lim_{a \to 0} \langle \mathcal{O}^{(r)}(x_1)\cdots \mathcal{O}^{(r)}(x_n)\rangle_{\mu_a}$ completely UV-finite without subtractions.
3. **Already sufficient to prove the physical Hilbert-space mass gap $\Delta > 0$:** Reflection positivity on $\{x_0 > r\}$ constructs the physical Hilbert space $\mathcal{H}$ and contraction semigroup $e^{-t H}$ ($t > 2r$); exponential decay of connected correlations at rate $\Delta > 0$ as $|x - y| \to \infty$ immediately forces $\mathrm{Spec}(H) \subset \{0\} \cup [\Delta, \infty)$.
4. **Clean $r \to 0^+$ recovery of pointlike OS fields (Suzuki 2013):** Once $a \to 0$ is taken first, $O(4)$ symmetry is **already exact** at every $r > 0$. By exact $O(4)$ and parity symmetry, $\langle T^{(r)}_{\mu\nu}(x) \rangle \equiv 0$ and $\langle \mathcal{Q}^{(r)}(x) \rangle \equiv 0$ (**zero $r^{-4}$ additive subtraction!**). Moreover, in pure Yang–Mills there are no other gauge-invariant spin-2 symmetric traceless operators of dimension $\le 4$ for $T_{\mu\nu}$ to mix with, and spatial momentum conservation $P_i = \int_{x_0=t} T_{0i} \, d^3x$ fixes the canonical running prefactor $\alpha_U(r) = 2 g_{\mathrm{eff}}^2(r)(1 + O(g_{\mathrm{eff}}^2(r)))$ (**zero anomalous dimension!**). Taking $r \to 0^+$ inside the weak-coupling UV regime $r \ll \Lambda_{\mathrm{YM}}^{-1}$ yields the literal pointlike OS0–OS4 Schwinger distributions and Wightman local fields.

### 2.3 The Three Regimes of the Bridge

With OS1, OS2, and composite operators cleanly decoupled, constructing 4D $SU(2)$ Yang–Mills reduces to controlling the bare measure $\mu_a$ across **three distinct physical scale regimes** as $a \to 0$ with $g_0^2(a)^{-1} = 2\beta_0 \log(\ell_1 / a) + \frac{\beta_1}{\beta_0}\log\log(\ell_1 / a) + g_1^{-2}$:

- **Regime I — The Infinite-Step Logarithmic UV Staircase ($\ell \in [a, \ell_1]$, $\beta_{\mathrm{eff}} \in [\beta_1, \infty)$):**
  An infinite number of RG blocking steps ($K \sim \frac{\beta_0}{2\ln\lambda} g_0^{-2} \to \infty$) driving the effective running coupling from $g_0^2(a) \to 0$ up to a fixed, $a$-independent weak-coupling threshold $g_1^2 = 4/\beta_1$ at physical scale $\ell_1$. Here fluctuations are ordered around locally flat connections; small/large-field polymer RG applies, *provided* two-loop running is tracked accurately (since $\sum_k g_k^2 = \infty$ while $\sum_k g_k^4 < \infty$).
- **Regime II — The Finite-Scale $O(1)$-Coupling Crossover Window ($\ell \in [\ell_1, \ell_2]$, $\beta_{\mathrm{eff}} \in [\beta_2, \beta_1]$):**
  A **fixed, cutoff-independent, volume-independent** finite number $M$ of scale steps ($\ell_2 / \ell_1 = (\sqrt{2})^M$) carrying the effective measure from the weak-coupling boundary $\beta_1$ (ordered, Gaussian-dominated) across $O(1)$ coupling into the strong-disorder basin $\beta_2$ (Haar-dominated).
- **Regime III — The Massive / Disordered IR Regime ($\ell \in [\ell_2, \infty)$, $\beta_{\mathrm{eff}} \le \beta_2$):**
  Once the effective theory at physical scale $\ell_2$ enters the strong-disorder / weak-inter-block-coupling basin, cluster expansions or gauge-invariant Dobrushin–Shlosman contraction yield the infinite-volume limit $\Lambda \to \mathbb{R}^4$, exponential clustering, and mass gap $\Delta \ge c / \ell_2 > 0$ in a single stroke.

---

## 3. Where Does the Essential Difficulty Lie?

It is critical not to mislocate the bottleneck. Neither pure UV renormalizability in isolation (mapped out on $T^4$ by Balaban, 1984–1989) nor pure IR mass gap generation at strong coupling in isolation (solved in 20 pages by Osterwalder–Seiler, 1978) is the essential open obstruction anymore.

**The essential difficulty lies in two interlocking seams:**
1. **The Quantitative $O(1)$-Coupling Crossover Desert (Regime II, $\beta_{\mathrm{eff}} \in [\beta_2, \beta_1]$):** Connecting the bottom of the weak-coupling UV RG regime (ordered around flat connections, governed by Lie-algebraic Gaussian fluctuations + rare large-field polymers) to the top of the strong-disorder IR regime (governed by global $S^3$ compactness and Haar randomization), where **no natural small analytical parameter exists**.
2. **The State-Space / Interface Seam Between UV and IR:** Balaban's 600-page UV stability proof does *not* output a clean, single-scale, translation-invariant, compact-link effective Gibbs measure $\exp(-S_{\mathrm{eff}, \ell_1}(U))$ at scale $\ell_1$ with explicit constants. Instead, it outputs a history-dependent multiscale polymer expansion across all scales $[a, \ell_1]$ simultaneously, with unquantified existential thresholds ($\beta_1 \sim 10^{50}$ if unpacked naively) that stop dozens of orders of magnitude above any strong-disorder threshold $\beta_2$.

### 3.1 The Three Litmus Tests Every Proposed Proof Must Pass

Any serious mathematical strategy must immediately explain why it **fails** in three closely related theories where the mass gap is false or obstructed. These three litmus tests destroy almost every "conceptual" or purely qualitative shortcut:

1. **The Abelian Coulomb-Phase Test (Guth 1980; Fröhlich–Spencer 1982):**
   - Four-dimensional compact $U(1)$ lattice gauge theory has exact reflection positivity, compact gauge group, strong-coupling mass gap for $\beta < \beta_c \approx 1.01$, and topological monopoles—yet for $\beta > \beta_c$ it sits in a **deconfined, massless photon phase ($\Delta = 0$)**.
   - *What separates $SU(2)$ from $U(1)$:* Non-Abelian antiscreening ($\beta_0 = \frac{11}{24\pi^2} > 0$ vs. $\beta_0 = 0$). In $U(1)$, $\beta_{\mathrm{eff}}(\ell)$ renormalizes by only a finite amount and freezes above $\beta_c$; in $SU(2)$, $\beta_{\mathrm{eff}}(\ell)$ decreases monotonically at weak coupling by $\Delta\beta \approx \frac{11}{3\pi^2}\ln 2 \approx 0.2575$ per octave. Any proof mechanism that does not explicitly track the negative sign and magnitude of the non-Abelian $\beta$-function across scales is dead on arrival.

2. **The Banks–Zaks Conformal-Window Test (Why No Purely Perturbative or Qualitative Proof Can Exist):**
   - Add $N_f$ fermions to 4D $SU(2)$ Yang–Mills in the Banks–Zaks regime ($\beta_0 > 0$, $\beta_1 < 0$, $\beta_0 / |\beta_1| \ll 1$). The theory is **still 4D, still compact non-Abelian $SU(2)$, and still asymptotically free in the UV ($\beta_0 > 0$)**—yet the RG flow arrests at an infrared conformal fixed point $g_*^2 > 0$, yielding an interacting continuum theory with **zero mass gap ($\Delta = 0$)**.
   - Even in pure scalar/spin analogues with $\beta_0 > 0$ and $\beta_1 > 0$ at two loops (such as the 2D $O(3)$ nonlinear $\sigma$-model), perturbation theory at $g^2 \ll 1$ **cannot logically rule out** a non-perturbative zero of the exact beta function at $g_*^2 = O(1)$.
   - *Crucial structural consequence:* **No purely asymptotic, perturbative, Borel-resummation, or Gribov-horizon argument can ever prove the 4D $SU(2)$ mass gap.** Crossing Regime II is an inherently **quantitative** theorem about the exact RG map of pure $SU(2)$ on $S^3$ at $O(1)$ coupling: one must *certify* with rigorous bounds that $\beta_{\mathrm{eff}}$ continues to drop strictly across $[\beta_2, \beta_1]$ rather than stalling at an intermediate fixed point.

3. **The Griffiths–Pearce / van Enter–Fernández–Sokal & Gribov-Horizon Test:**
   - When $\beta_{\mathrm{eff}} \in [1.5, 4.5]$, typical plaquette holonomies explore all of $SU(2) \cong S^3$, reaching the Lie-algebra injectivity boundary ($-I \in SU(2)$) and crossing the Gribov horizon in any covariant background gauge. Linear Lie-algebra parameterizations $U = e^X$ break down globally.
   - Simultaneously, as proved by Griffiths–Pearce (1978–1979) and van Enter–Fernández–Sokal (1993), **sharp or overly stiff block-spin conditioning** ($\delta(U' - \mathcal{B}(U))$) can trigger a **spurious first-order phase transition inside the conditioned fine-variable system** for adversarial/frustrated coarse configurations $U'$—even when the unconditioned measure is completely analytic with a large mass gap! When that happens, fine fluctuations correlate over long distances across block boundaries, causing the renormalized polymer remainder $\|R_{k+1}\|_\kappa$ to diverge in $\sup_{U'}$ norm.

### 3.2 The Exact Quantitative Coupling Map of 4D $SU(2)$

To design a realistic attack on two machines, we cannot deal in vague $O(1)$ symbols; we must look at the actual numbers of 4D $SU(2)$ (using Wilson normalization $\beta = 4/g^2$, equivalent to heat-kernel time $t = g^2/2 = 2/\beta$):

| Coupling Scale ($\beta = 4/g^2$) | Physical / Analytical Regime in 4D $SU(2)$ | Key Quantitative Parameter | Status of Known Rigorous Technology |
| :--- | :--- | :--- | :--- |
| **$\beta \to \infty$ down to $\beta_1^{\mathrm{qual}} \sim 10^{50}$** | Deep UV asymptotic freedom | $\lambda_{\mathrm{loop}} = \frac{1}{2\pi^2 \beta} \to 0$ | Balaban (1984–89) qualitative UV stability on $T^4$ |
| **$\beta \in [4.5, \; 20]$** | Quantitative weak-coupling UV | $\lambda_{\mathrm{loop}} \in [0.0025, 0.011]$; 96 plaquettes per $2^4$ cell | Reachable by modernized small/large-field RG with **sharp computer-assisted Gaussian/operator bounds** |
| **$\beta \in [2.2, \; 4.5]$** | Upper Crossover (onset of scaling around $\beta \approx 2.3$–$2.5$) | $\lambda_{\mathrm{loop}}(2.5) \approx \mathbf{0.020}$; character tail $u_5 \le 3\times 10^{-7}$ at $\beta=4$ | **Core Crossover Bridge** ($\sim 5$–$9$ octaves, i.e., $10$–$18$ steps of scale $\sqrt{2}$); glueball correlation length $\xi(\beta=2.4) \approx \mathbf{1.04\,a}$! |
| **$\beta \in [1.4, \; 2.2]$** | Lower Crossover (above thin-surface roughening $\beta_R \approx 1.85$) | Glueball gap $a m_{0^{++}} \in [1.25, 2.5]$, so $\xi \in [\mathbf{0.4\,a, 0.8\,a}] < 1$! | **Sub-lattice-spacing correlation length!** Accessible to soft-blocked conditional contraction & gauge-invariant finite-box Dobrushin–Shlosman |
| **$\beta \in [0.35, \; 1.4]$** | Resummed closed-surface strong disorder | Minimal 6-face 3-cube weight $4 u_{1/2}(\beta)^6 \approx \mathbf{0.0021}$ at $\beta=1.2$ | Directly provable via **tree-graph polymer / character surface expansion** (Fernández–Procacci / Kotecký–Preiss) |
| **$\beta \in [0, \; 0.35]$** | Naive single-link strong coupling | 18 link neighbors $\times \frac{\beta}{4} < 1$ ($\beta < 0.222$ naive, $\sim 0.35$ sharp) | Trivial single-link Dobrushin uniqueness & Osterwalder–Seiler (1978) |

Two quantitative facts in this table completely reshape our strategy:
1. **The $2\pi^2$ loop factor:** In 4D $SU(2)$, the true perturbative loop parameter is $\lambda_{\mathrm{loop}} = \frac{g^2 C_2(SU(2))}{16\pi^2} = \frac{1}{2\pi^2 \beta} \approx \frac{0.0507}{\beta}$—already $1\%$ at $\beta = 5$ and $2\%$ at $\beta = 2.5$.
2. **The $m_{0^{++}} \approx 3.7\sqrt{\sigma}$ glueball-mass bonus:** In 4D $SU(2)$, glueballs are heavy relative to the string tension ($m_{0^{++}}/\sqrt{\sigma} \approx 3.7$–$3.8$). Consequently, the true exponential correlation length $\xi = (a m_{0^{++}})^{-1}$ is **nearly $4\times$ shorter** than the string scale $(a\sqrt{\sigma})^{-1}$: at $\beta = 2.30$, $\xi \approx 0.77\,a < a$, and even at $\beta = 2.50$, $\xi \approx 1.47\,a$. In four dimensions, a $3.7\times$ reduction in required box side $L$ cuts the 4D cell volume $L^4$ by **$(3.7)^4 \approx 187$-fold**.

---

## 4. Which Route(s) Would You Take, and Why?

### 4.1 Primary Route: Single-Scale Markovian Block-Polymer RG + Computer-Assisted Crossover Bridge + Gauge-Invariant IR Contraction

We recommend a single integrated primary architecture—with one built-in early-exit shortcut ("Hedge B") sharing the exact same infrastructure—designed specifically for a small team with multi-provider AIs, two workstations, and Lean 4.

The route replaces every fragile or unquantifiable piece of 20th-century constructive gauge theory with an explicit, computer-verifiable object:

#### Component 1: Exact Markovian (Single-Scale) Gauge-Covariant Blocking via the Quaternion Bessel Kernel
Balaban's 1984–1989 series became unmanageable (and unusable as input to an IR proof) because it composed blocking operators across all $k$ scales simultaneously back to the bare lattice $a\mathbb{Z}^4$, dragging history-dependent large-field defect regions from every prior scale.

We make the RG **strictly Markovian (single-scale)**: at every scale $k$, the measure on the unit-rescaled lattice lives in a single gauge-invariant Banach manifold of effective actions
$$d\mu_k(U) = \mathcal{Z}_k^{-1} \exp\!\left(-S_{\mathrm{local}}(\vec{\beta}_k; U)\right) \left[1 + \sum_{\{X_i\} \text{ disjoint}} \prod_i K_k(X_i; U|_{X_i})\right] \prod_e dU_e,$$
where $S_{\mathrm{local}}(\vec{\beta}_k; U)$ is a finite gauge-invariant loop/character ansatz and $K_k \in \mathcal{B}_{\kappa}(g_k)$ is a collection of **strictly gauge-invariant** connected polymer activities bounded in exponential size-weighted norm $\|K_k\|_\kappa = \sup_{e_0} \sum_{X \ni e_0} e^{\kappa |X|} \|K_k(X)\|_{C^r}$.

How do we block from fine links $U$ to coarse links $U'$ without polar-decomposition singularities when block averages vanish in disordered/large-field regions?
- For any coarse edge $e' = (x', y')$, let $M_{e'}(U) = \sum_{\gamma : x' \to y'} w_\gamma U(\gamma)$ be a symmetric real-weighted sum of stapled fine paths from $x'$ to $y'$.
- Define the **bi-invariant Markov blocking transition kernel**
  $$P_{\gamma_k}^G(U'_{e'} \mid M_{e'}(U)) \, dU'_{e'} := \frac{\exp\!\left(\frac{\gamma_k}{2} \, \mathrm{Re}\,\mathrm{Tr}(U'_{e'} M_{e'}(U)^\dagger)\right)}{\mathcal{N}_G(\gamma_k M_{e'}(U))} \, dU'_{e'}, \qquad \mathcal{N}_G(A) := \int_G \exp\!\left(\frac{1}{2} \, \mathrm{Re}\,\mathrm{Tr}(V A^\dagger)\right) dV.$$
- Look at what this achieves for **all** compact simple $G$, and concretely for **$G = SU(2)$**:
  1. **Exact probability conservation ($\int_G P_{\gamma_k}^G(U' \mid M) \, dU' \equiv 1$):** Integrating $U'$ out of the joint measure recovers $\mu_k(U)$ identically—zero Jacobian anomalies and exact preservation of all coarse/localized correlation functions.
  2. **Zero large-field projection singularities:** Unlike Balaban's polar projection $M(M^\dagger M)^{-1/2}$ onto $G$ (which blows up whenever $\det M = 0$), $\mathcal{N}_G(\gamma_k M)$ is **strictly positive and globally real-analytic** everywhere on $G^{|E|}$, including at $M = 0$! Better still, for $G = SU(2) \cong S^3 \subset \mathbb{H}$, *every* real sum of unit quaternions satisfies $M = \rho \widehat{U}$ with $\rho = \sqrt{\det M} = \sqrt{\frac{1}{2}\mathrm{Tr}(M M^\dagger)} \ge 0$ and $\widehat{U} \in SU(2)$, giving the **exact closed-form entire Bessel denominator**:
     $$\mathcal{N}_{SU(2)}(\gamma_k M) = \frac{2 I_1(\gamma_k \rho)}{\gamma_k \rho} = \sum_{n=0}^\infty \frac{(\gamma_k^2 \mathrm{Tr}(M M^\dagger)/8)^n}{n!(n+1)!} \ge 1.$$
  3. **Exact coarse gauge invariance:** Under $U_{xy} \mapsto g(x)U_{xy}g(y)^{-1}$ and $U'_{x'y'} \mapsto g(x')U'_{x'y'}g(y')^{-1}$, $M_{e'}(U) \mapsto g(x') M_{e'}(U) g(y')^{-1}$ and $\mathcal{N}_G$ is bi-invariant. Fixing fine gauge degrees of freedom *only locally inside each connected fluctuation cluster* yields coarse polymer activities $K_{k+1}(X'; U'|_{X'})$ that are **100% gauge-invariant**.

#### Component 2: The Hadamard–Quaternion $\sqrt{2}$-Step Lattice $T(\mathbb{Z}^4)$ (Cutting 4D Cell Volume from $16$ to $4$)
Standard factor-$2$ blocking ($2\mathbb{Z}^4 \subset \mathbb{Z}^4$) in $d=4$ has index $2^4 = 16$ ($64$ links, $147$ gauge-fixed real dimensions per cell)—far too large for tight computer-assisted cell enclosures on two workstations.

In $d=4$, quaternion multiplication by $1 + i$ gives the orthogonal similarity matrix
$$T = \begin{pmatrix} 1 & 1 & 0 & 0 \\ 1 & -1 & 0 & 0 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & -1 \end{pmatrix}, \qquad T^T T = 2 I_4, \qquad \det T = 4, \qquad T^2 = 2 I_4.$$
- **$T(\mathbb{Z}^4) \cong \sqrt{2}\, R_{45^\circ} \mathbb{Z}^4$ is an exact hypercubic lattice of scale factor $\sqrt{2}$ and index only $4$** (only $4$ sites and $16 - 3 = 13$ independent $SU(2)$ links per fundamental domain—cutting dimensionality nearly $4\times$!).
- Better yet, $T(\mathbb{Z}^4) \subset D_4 \subset \mathbb{Z}^4$ factors into **two index-2 bipartite sub-steps** through the $D_4$ (24-cell / Hurwitz quaternion) root lattice, and rotating by $45^\circ$ at every step actively suppresses axis-aligned hypercubic anisotropy (remembering that on $D_4$, dimension-6 rotational anisotropy vanishes identically!).

#### Component 3: Regime I — Quantitative UV RG Flow + Deep-UV $O(4)$ Orientation Handoff ($\beta \in [\beta_1, \infty)$)
1. **Deep-UV $O(4)$ Handoff at $\ell_{\mathrm{iso}}$ ($a \ll \ell_{\mathrm{iso}} \ll \ell_1$):**
   Compare $\mu_{a, \mathbb{Z}^4}$ and $\mu_{a, R\mathbb{Z}^4}$ ($R \in O(4)$) by mapping both at deep-UV scale $\ell_{\mathrm{iso}}$ (where $g^2(\ell_{\mathrm{iso}}) \to 0$ as $a/\ell_{\mathrm{iso}} \to 0$) via an $O(4)$-radial continuum heat/gradient-flow coarse-graining kernel onto a common continuum coarse field space. Because $W(B_4)$ symmetry forbids all gauge-invariant anisotropic operators of dimension $\le 4$ (§2.1), their effective actions at $\ell_{\mathrm{iso}}$ agree up to $O((a/\ell_{\mathrm{iso}})^2 \log^C(\ell_{\mathrm{iso}}/a)) \to 0$, proving **exact $O(4)$ covariance (OS1)** while the bare sequence $\mu_{a, \mathbb{Z}^4}$ permanently retains **exact reflection positivity (OS2)**.
2. **Sharp Two-Loop Inductive Invariant Down to $\beta_1 \approx 5$–$8$:**
   On $T(\mathbb{Z}^4)$ steps from $\ell_{\mathrm{iso}}$ to $\ell_1$, split into small-field blocks $\{|1 - U_p| < \delta_k\}$ (where local covariant tree/Landau gauge fixing + Brascamp–Lieb Gaussian integration extracts the universal 1-loop and 2-loop running of $\beta_k$ and contracts dimension-6 local operators by $(\sqrt{2})^{-2} = \frac{1}{2}$ per step!) and rare large-field polymer blocks (suppressed by $e^{-c \beta_k \delta_k^2}$). Using **computer-assisted exact lattice Green's function norms** (Schur-test rational bounds verified in Lean 4 instead of loose paper-and-pencil Sobolev constants) compresses $\beta_1$ from Balaban's unquantified $\sim 10^{50}$ down to $\beta_1 \in [5, 8]$.

#### Component 4: Regime II — Crossing the Finite $O(1)$-Coupling Window ($\beta_{\mathrm{eff}} \in [1.4, \beta_1]$) Without Griffiths–Pearce or Gribov Singularities
Across the finite, cutoff-independent window $\beta_k \in [1.4, \beta_1]$ ($\sim 12$–$24$ $\sqrt{2}$-steps):
1. **Adaptive Soft Stiffness $\gamma_k \propto \beta_k$:** Scaling the Bessel blocking stiffness down smoothly with $\beta_k$ avoids over-constraining disordered blocks (preventing Griffiths–Pearce double-well bifurcations in the conditioned fine measure $\mu_{\mathrm{fine}}(\cdot \mid U')$).
2. **Two-Tier Local Representation (Eliminating Gribov Horizons):**
   - For $\beta_k \in [2.4, \beta_1]$: Frustrated coarse configurations still carry small Boltzmann weight and are routed into the polymer remainder $K_{k+1}$, so Gaussian + quartic-remainder saddle enclosures only ever run on strictly convex small-field neighborhoods.
   - For $\beta_k \in [1.4, 2.5]$: Switch completely out of Lie-algebra charts into the **global $SU(2)$ Chebyshev-character polynomial basis** $\chi_j(U)$ truncated at $j_{\max} = 4$ or $5$ (uniform global error $< 10^{-7}$ over *all* of $S^3$, including $-I$, with **exact rational-square-root Clebsch–Gordan / Wigner $6j$ link integration** and zero coordinate-chart or Gribov singularities!), embedding inter-cell couplings in a conditionally convergent Mayer/cluster expansion certified by FLINT/ARB rational ball arithmetic.

#### Component 5: Regime III & "Hedge Route B" — Outward-Forest Gauge-Invariant Dobrushin–Shlosman Contraction & Closed-Surface IR Expansion
Once $\beta_k$ reaches $\beta_2 \approx 1.4$ (via closed-surface character expansion with Fernández–Procacci tree-graph inequalities, where the minimal 6-face 3-cube has weight $4 u_{1/2}(\beta)^6 \approx 0.004$), **or even earlier at $\beta_k \approx 2.2$–$2.4$ via Hedge Route B** (since at $\beta = 2.3$, $\xi \approx 0.77$ lattice spacings!), we close the infinite-volume limit and prove $\Delta > 0$ via an **exact gauge-invariant finite-box Dobrushin–Shlosman contraction**:

> **Outward-Forest Bi-Invariant Coupling Lemma:** Let $\Lambda_L \subset \mathbb{Z}^4$ be a finite hypercube of side $L$, and let $\omega \sim_{e_0} \omega'$ be two exterior link configurations differing at a single boundary edge $e_0$.
> 1. Choose a spanning forest $T^{(e_0)}$ of $\Lambda_L^\circ \cup \partial\Lambda_L$ in which every connected component contains **exactly one** boundary vertex in $\partial\Lambda_L$ and grows outward toward boundary faces *away* from $e_0$. Because no component connects two boundary vertices, $\{U_e = I : e \in T^{(e_0)}\}$ is a **global cross-section** of the interior gauge group $\mathcal{G}(\Lambda_L^\circ) = SU(2)^{\Lambda_L^\circ}$ with **zero Gribov copies** and **Haar Jacobian $\equiv 1$**.
> 2. Construct an optimal/contractive coupling $(\tilde{U}, \tilde{U}')$ of the gauge-fixed conditional measures on $\Lambda_L$ with boundary $\omega, \omega'$.
> 3. Draw a *single* uniform Haar-random interior gauge transformation $h \sim \mathrm{Haar}(SU(2)^{\Lambda_L^\circ})$ and set $(U, U') := (h \cdot \tilde{U}, \, h \cdot \tilde{U}')$.
> 4. Then $U \sim \mu_{\Lambda_L}^\omega$ and $U' \sim \mu_{\Lambda_L}^{\omega'}$ have exact un-gauge-fixed marginals, while by **bi-invariance** of the Riemannian/Frobenius metric on $SU(2)$,
>    $$d_{SU(2)}(U_e, U'_e) = d_{SU(2)}\!\left(h(x)\tilde{U}_e h(y)^{-1}, \; h(x)\tilde{U}'_e h(y)^{-1}\right) \equiv d_{SU(2)}(\tilde{U}_e, \tilde{U}'_e)$$
>    (vanishing identically on all $(L-1)^4$ forest edges!).

**Why this passes the 4D Abelian Litmus Test:** In 4D massless $U(1)$ ($\beta > \beta_c$), shifting $e_0$ shifts interior harmonic curvature by $|F^{\mathrm{harm}}| \sim L^{-4}$; by Stokes's theorem around loops of side $L/2$, **in every gauge** $\sum_{e \in \Lambda_L} d(U_e, (h\cdot U')_e) \ge c L$, so the Dobrushin–Shlosman boundary-to-volume ratio $\frac{|\partial\Lambda_L|}{|\Lambda_L|} \cdot c L \sim \frac{8}{L}(c L) \ge 1$ never contracts for any $L$. In gapped 4D $SU(2)$ ($\xi < \infty$), boundary influence localizes to a collar of thickness $\xi$, making $\gamma_{\mathrm{DS}}(L) \le C\xi / L < 1$ as soon as $L > C\xi$—implying unique infinite-volume limit $\Lambda \to \mathbb{R}^4$ and exponential clustering (mass gap $\Delta > 0$).

---

### 4.2 How We Orchestrate Multi-Provider AIs, Two Machines, and Lean 4

Our resources are small in raw FLOPs (two machines) but extraordinary in **formal & analytical leverage** (multi-provider frontier AIs + Lean 4). The entire route is engineered to play to that exact asymmetry:

1. **Multi-Provider AI Ensemble — Three-Role Adversarial Protocol:**
   - *Role 1 (Prover / Bound Architect):* Derives explicit finite constants for lattice Green's functions, Brascamp–Lieb Hessians, polymer tree-graph sums, and $6j$ character truncations.
   - *Role 2 (Cross-Provider Red-Team Adversary):* A model from a **different provider** receives *only* the claimed lemma statement and proof draft, tasked exclusively with breaking it against our three litmus benchmarks (4D massless $U(1)$, Banks–Zaks fixed point, and adversarial $\mathbb{Z}_2$-frustrated coarse configurations $U'$).
   - *Role 3 (Clean-Room Dual Implementation):* Two independent models from different providers implement the rigorous certificate generator (e.g., one in Rust/C++ using FLINT/ARB ball arithmetic, one in Python/Sage exact rationals on reduced test cases); any discrepancy $> 0$ triggers an immediate halt.

2. **Two Machines — Exploration vs. Rational Certificate Emission (Never Monte Carlo "Proofs"):**
   - *Machine A (Fast Numerical Scout):* Runs rapid non-rigorous saddle/MCMC/tensor diagnostics on $T(\mathbb{Z}^4)$ cells to optimize the free design parameters (path weights $w_\gamma$, stiffness schedule $\gamma_k$, character ansatz couplings $\vec{\beta}_k$) before any rigorous run is launched.
   - *Machine B (Rigorous Certificate Engine):* Runs deterministic interval/ball arithmetic + exact rational Wigner-$6j$ algebra to emit **dyadic rational certificate files** certifying (i) lattice operator Schur norms in Regime I, (ii) each finite RG step enclosure $\mathcal{I}_k \implies \mathcal{I}_{k+1}$ across Regime II, and (iii) the Fernández–Procacci / Dobrushin–Shlosman inequality $< 1$ in Regime III.

3. **Lean 4 — Fault-Line-First ("Top-Down Blueprint") Formalization:**
   - **Rule #1:** Do *not* spend the first year formalizing general Schwartz distribution theory or textbook OS 1973/1975 reconstruction in Mathlib from scratch.
   - Formalize **from the fault line outward**:
     1. Define the **top-level Blueprint in Lean 4** with clean `opaque`/`axiom` interfaces for standard classical theorems (OS reconstruction, Bochner–Minlos, standard Gaussian integration by parts).
     2. Prove **in full kernel-checked Lean 4** the two places where human referees cannot trust 500-page calculations: (a) the **single-step inductive UV RG theorem** ($\forall k, \, \mathcal{I}_k \implies \mathcal{I}_{k+1}$ with explicit rational constants), and (b) a **compiled Lean 4 dyadic-rational certificate verifier** that checks the finite Regime II crossover steps and Regime III polymer contraction inequality $< 1$ inside Lean's kernel.
     3. Dispatch parallel AI formalization agents to backfill the classical analysis axioms once the novel mathematical bridge is 100% locked.

---

## 5. What Are the First Concrete Steps?

Do not begin with multi-month formalization of classical functional analysis, and do not begin at $a \to 0$ hoping constants will work out years later. **Attack from the hardest seam (the Regime II/III interface) outward**, so every existential risk is tested on our two machines within the first 4–5 weeks.

### Step 1 (Week 1): Lock the Top-Down Lean 4 Blueprint & Prove the Two Algebraic Pillars Without `sorry`
1. Create the master formal dependency graph (`Blueprint.lean`) reducing the full $SU(2)$ theorem (OS0–OS4 + $O(4)$ + mass gap $\Delta > 0$ + non-triviality $S_{3,c} \neq 0$) to four modular theorems with exact typed interfaces:
   - `Thm_RP_Preservation`: Osterwalder–Seiler reflection positivity for $K_t^{SU(2)}$ ($c_j = e^{-j(j+1)t} > 0$) and preservation of OS2 under distributional limits of compactly supported probes $\mathcal{O}^{(r)}(x)$ ($x_0 > r$) and their $r \to 0^+$ limit.
   - `Thm_UV_Inductive_And_O4`: Deep-UV $O(4)$ orientation universality at $\ell_{\mathrm{iso}}$ + single-step Markovian UV RG invariance $\mathcal{I}_k \implies \mathcal{I}_{k+1}$ for $\beta_k \ge \beta_1$.
   - `Thm_Crossover_Tube`: Certified crossing of the effective measure from $\beta_1$ into the IR contraction basin $\beta_2$.
   - `Thm_IR_Gap_And_PointFields`: Infinite-volume exponential decay ($\Delta \ge c/\ell_2 > 0$) at $\beta_2$ + $r \to 0^+$ UV convergence of the conserved traceless stress tensor $T_{\mu\nu}(x)$ and $S_{3,c} \neq 0$.
2. **Immediate Week-1 Lean 4 wins (100% `sorry`-free):**
   - Formalize the finite-dimensional representation-theory proof that $W(B_4)$-invariance eliminates all gauge-invariant anisotropic curvature polynomials of dimension $\le 4$ (and $W(F_4)$-invariance on $D_4$ eliminates dimension $6$ as well).
   - Formalize the **Outward-Forest Bi-Invariant Coupling Lemma** (§4.1, Component 5) on arbitrary finite subgraphs.

### Step 2 (Weeks 1–2): Nail the Exact Ceiling $\beta_2$ of Regime III from Below
Before building Regime II, determine how high we can push the IR target ceiling $\beta_2$:
1. Have two AIs from different providers independently implement (in Rust/FLINT-ARB and Python/exact-rationals) the **closed-surface character polymer weight calculator** for $K_t^{SU(2)}$ (and Wilson action for benchmark) on $\mathbb{Z}^4$, including representations $j \in \{\frac{1}{2}, 1, \frac{3}{2}, 2\}$ and exact rational Wigner $6j$-symbols at branching edges.
2. Evaluate the **Fernández–Procacci tree-graph polymer convergence criterion** (which exploits hard-core plaquette/edge exclusion on $\mathbb{Z}^4$ and extends convergence radii $2\times$–$3\times$ beyond naive Kotecký–Preiss) to establish a certified rational threshold $\beta_2^{\mathrm{surf}}$ (target: $\beta_2^{\mathrm{surf}} \in [1.2, 1.5]$).
3. On Machine A, run an adversarial optimization over boundary conditions $\omega \sim_{e_0} \omega'$ on small boxes $L \in \{2, 3, 4\}$ to measure the empirical **Outward-Forest Dobrushin–Shlosman constant $\gamma_{\mathrm{DS}}(L, \beta)$** for $\beta \in [1.0, 2.5]$, testing how high "Hedge B" reaches.

### Step 3 (Weeks 2–3): Execute the Regime II Crossover Feasibility Probe on a Single $T(\mathbb{Z}^4)$ Step
Test the $O(1)$-coupling bridge *before* investing months in UV asymptotics:
1. Implement the quaternion Bessel blocking kernel $P_{\gamma}^{SU(2)}(U' \mid M(U))$ on the index-4 sublattice $T(\mathbb{Z}^4)$ ($4$ sites, $13$ gauge-independent links per cell) at test couplings $\beta \in \{1.7, 2.2, 2.8, 3.5, 4.5\}$.
2. Use Machine A to tune path weights $w_\gamma$, stiffness $\gamma(\beta)$, and a compact gauge-invariant coarse ansatz ($1\times 1$ plaquette $j=\frac{1}{2}, 1$; $1\times 2$ rectangle; 6-link chair/cube).
3. Run gradient ascent over coarse configurations $U'$ on Machine A to hunt for **worst-case frustrated coarse configurations** and measure the conditional fine-measure mixing constant $\sup_{U'} \gamma_{\mathrm{cond}}(\beta, \gamma)$. This pinpoints the exact switchover coupling $\beta_{\mathrm{split}}$ between small/large-field polymer carrying ($\beta \ge \beta_{\mathrm{split}}$) and global Chebyshev-character integration ($\beta \le \beta_{\mathrm{split}}$).
4. Verify on Machine B with ARB ball arithmetic that the rigorous upper bound on $\beta'$ satisfies $\beta' \le \beta - \delta_{\min}$ ($\delta_{\min} > 0$) at $\beta = 2.2$ and $\beta = 3.5$.

### Step 4 (Weeks 3–5): Compute Sharp UV Lattice Green's Function Norms to Pin Down $\beta_1$
1. Replace qualitative continuum-like Sobolev bounds with exact computer-assisted lattice Fourier + real-space Schur norms on Machine B for the $T(\mathbb{Z}^4)$ background-covariant gauge-fixed fluctuation covariance.
2. Plug those certified rational operator norms and 4D lattice-animal tree constants into the small/large-field UV inductive inequalities to determine the **true numerical threshold $\beta_1$** where analytic UV RG closes (target: $\beta_1 \in [5, 10]$).
3. **Crucial trick if $\beta_1 \in [8, 25]$:** Rather than stepping discrete numbers $\beta_0 \mapsto \beta_1 \mapsto \dots$ over 50+ steps (which compounds interval-arithmetic wrapping error), partition $[4.5, \beta_1]$ into $\sim 15$–$25$ overlapping coupling intervals $I_m = [\underline{\beta}_m, \overline{\beta}_m]$ and prove **Cone / Tube Invariance** ($\beta'(I_m) \le \beta - c/\beta$ and $\|K'\|_\kappa \le \varepsilon_{\max}$ *simultaneously across each interval $I_m$*), eliminating multi-step wrapping blowup completely!

### Step 5 (Weeks 5–8): End-to-End Lean 4 Kernel Verification of One Complete Crossover Step
1. Build a fast, compiled dyadic-rational interval & polynomial/matrix-norm verifier inside Lean 4.
2. Emit Machine B's rational certificate for a single crossover interval around $\beta \approx 2.3$ (right at the heart of the physical UV-to-IR crossover!) and verify $\mathcal{I}_k \implies \mathcal{I}_{k+1}$ **inside Lean 4's kernel with zero `sorry`**. Once one crossover step compiles in Lean 4 on two machines, scaling to the remaining 15–25 intervals in Regime II is straightforward parallel execution.

### Step 6 (Months 2–4): Close the Full UV Inductive Step, $O(4)$ Handoff, and Full Crossover Chain
1. Complete the general-$k$ symbolic Lean 4 proof of the UV inductive step ($\beta \ge \beta_1$) and the deep-UV $\ell_{\mathrm{iso}}$ lattice-to-continuum $O(4)$ orientation comparison bound.
2. Run Machine B to generate the complete set of dyadic certificates covering $[\beta_2, \beta_1]$ and verify the linked chain in Lean 4.

### Step 7 (Months 4–6): Localized Gradient-Flow Observables (M1 $\to$ M2) & Classical Axiom Backfill
1. Incorporate source insertions for the localized gradient-flow stress-tensor probe $T^{(r)}_{\mu\nu}(x)$ ($r > 0$) to seal **Milestone M1** (infinite-volume continuum limit, $O(4)$ invariance, OS2 for $x_0 > r$, Hilbert-space gap $\Delta > 0$, and $S_{3,c}^{(r)} \neq 0$).
2. Prove the $r \to 0^+$ asymptotic-freedom convergence $T^{(r)}_{\mu\nu}(x) \to T_{\mu\nu}(x)$ inside the already-$O(4)$-symmetric continuum UV regime to seal **Full Target M2**, while parallel AI agents finish backfilling textbook OS reconstruction lemmas in Lean 4.

---

## 6. How Would We Know Early That a Route Is Wrong? (Kill Criteria & Pivots)

A five-week falsification window protects the team from multi-year mirages. Here are the four hard quantitative red flags—each observable in Weeks 2–5—that tell us a component is failing, paired with the exact diagnosis and pivot:

| Diagnostic (Tested in Weeks 2–5) | Hard Red-Flag / Kill Signal | What It Means Mathematically | Immediate Action / Pivot |
| :--- | :--- | :--- | :--- |
| **1. Griffiths–Pearce Pinch Test** (Step 3, Week 3) | Adversarial search over frustrated coarse links $U'$ finds conditional mixing failure $\sup_{U'} \gamma_{\mathrm{cond}}(\beta, \gamma) \ge 1$ at couplings $\beta < \beta_{\mathrm{LF\text{-}min}}$ where frustrated $U'$ are no longer rare enough to carry as un-expanded large-field polymers. | Coarse-link block conditioning is inducing an artificial Griffiths–Pearce phase transition in fine variables inside an un-bridged pinch window $[\beta_{\mathrm{GP}}, \beta_{\mathrm{LF\text{-}min}}]$. | **Kill auxiliary coarse-link conditioning below $\beta_{\mathrm{LF\text{-}min}}$.** Pivot immediately either to (a) direct **Hedge B** (Outward-Forest Dobrushin–Shlosman on $L=3,4$ boxes at $\beta_{\mathrm{LF\text{-}min}}$), or (b) bipartite $D_4$ decimation / Mayer resummation without auxiliary block variables. |
| **2. Fake Banks–Zaks Stalling (Interval Slack > Drift)** (Step 3, Week 3–4) | Rigorous ARB enclosure of the effective coupling step yields $\beta'_{k,\mathrm{upper}} \ge \beta_k$ (triangle-inequality & polymer-projection slack $\pm\varepsilon_k$ exceeds the physical $\sqrt{2}$-step drop $\Delta\beta \approx 0.13$). | Single $\sqrt{2}$-step projection onto $S_{\mathrm{local}}$ is leaking too much norm into the polymer remainder $K_{k+1}$. | First amortize projection error over a full octave $T^2 = 2I_4$ ($\Delta\beta \approx 0.26$) and enrich $S_{\mathrm{local}}$ with $j=1$ adjoint + $1\times 2$ + chair loops. **If $\beta'_{\mathrm{upper}} \ge \beta_k$ still persists within two-machine compute limits, abort step-by-step interval RG across Regime II.** |
| **3. UV Threshold Explosion** (Step 4, Week 4–5) | Even with exact computer-assisted lattice Green's function Schur norms on $T(\mathbb{Z}^4)$, 4D polymer animal entropy forces the analytic UV threshold to $\beta_1 > 35$. | The large-field penalty / phase-space entropy trade-off in the chosen polymer norm is too lossy across 4D cell boundaries. | Do **not** try to brute-force 250 crossover steps. Either tighten the polymer norm using tree-graph Fernández–Procacci exclusions + multiscale background smoothing, or verify tube invariance on $\beta$-intervals $[\underline{\beta}_m, \overline{\beta}_m]$ using explicit $1/\beta$ asymptotic Taylor enclosures. |
| **4. Cold/Twisted Boundary Metastability in Hedge B** (Step 2, Week 2) | While equilibrium $\xi(\beta=2.3) \approx 0.77\,a$, adversarial pinned boundary conditions $\omega$ on $\partial\Lambda_L$ keep $\sup_{\omega \sim_{e_0} \omega'} \gamma_{\mathrm{DS}}(L, 2.3) \ge 1$ for $L \le 4$. | Worst-case boundary pinning creates metastable interior layers at $\beta \approx 2.3$ that exceed two-machine box sizes. | **Kill Hedge B at $\beta > 1.6$ immediately in Week 2.** Commit 100% to carrying RG coarse-graining down to $\beta_2^{\mathrm{surf}} \approx 1.3$–$1.5$ where closed-surface character expansion converges uniformly without boundary sensitivity. |

---

## 7. What Should a Team Like Ours NOT Spend Effort On?

With a small team, two workstations, multi-provider AIs, and Lean 4, **discipline in what we refuse to touch is half the battle.** Do not spend a single week on any of the following nine traps:

1. **Singular SPDEs, Regularity Structures, Paracontrolled Distributions, or Langevin Stochastic Quantization in $d = 4$.**
   - Modern singular SPDE methods (Hairer, Gubinelli–Imkeller–Perkowski, Duch, Chandra–Chevyrev–Hairer–Shen 2024 on 3D Yang–Mills–Higgs) rely fundamentally on **strict local subcriticality** ($d < 4$). Four-dimensional Yang–Mills is **critical** ($[g] = 0$): infinitely many trees have scaling degree $\le 0$, local parabolic contraction fails even for short Langevin time, and DeTurck gauge fixing destroys gradient structure—which is why even in $d = 3$ SPDE methods have not yielded an invariant measure on $\mathbb{R}^3$, reflection positivity, or a mass gap. Use *deterministic, compactly supported* gradient flow strictly as an observable smoother (§2.2), never as a stochastic quantization engine.

2. **Bottom-Up Mathlib Formalization ("Formalizing Textbook Analysis First").**
   - Do not spend 12–18 months formalizing general Schwartz distribution theory on $\mathbb{R}^{4n}_{\neq}$, Bochner–Minlos theorems, or the 1973/1975 Osterwalder–Schrader reconstruction theorem in Lean 4 before the open mathematical bridge (Regime I $\to$ II $\to$ III) is closed. No referee doubts OS reconstruction; every referee doubts the 4D non-Abelian UV-to-IR crossover. Encapsulate classical textbook theorems behind clean Lean 4 interfaces first and formalize **from the fault line outward**.

3. **Symanzik-Improved ($1 \times 2$ Rectangle) Bare Lattice Actions.**
   - A lethal trap for teams borrowing from numerical lattice QCD: adding $1 \times 2$ rectangular plaquettes with negative coefficients ($c_1 < 0$) to cancel $O(a^2)$ discretization errors couples across two Euclidean time steps with negative weights and **destroys exact Osterwalder–Seiler reflection positivity** (introducing complex/non-positive transfer-matrix eigenvalues at high momentum). Stick strictly to single-plaquette positive-character bare weights (specifically the Menotti–Onofri heat-kernel weight $K_t^{SU(2)}$), which guarantee **100% exact OS2** at every $a > 0$; $O(a^2)$ anisotropy dies automatically in the deep-UV handoff at $\ell_{\mathrm{iso}}$ (§2.1).

4. **Markov Chain Monte Carlo (HMC / Heatbath) as a Proof Ingredient.**
   - MCMC carries $O(N^{-1/2})$ statistical uncertainty and **unproven mixing times** in the crossover window (rigorously bounding the MCMC mixing time on $\mathbb{Z}^4$ is *equivalent* to proving a Log-Sobolev / Dobrushin–Shlosman mass gap!). Use MCMC on Machine A strictly as a fast non-rigorous heuristic scout to choose ansatz parameters; every theorem-bearing number must come from deterministic ball/rational arithmetic on Machine B.

5. **Proving Area-Law Confinement or $\mathbb{Z}_2$ Center-Vortex / Monopole Condensation (Mack–Petkova / Tomboulis Bond-Moving).**
   - First, Jaffe–Witten ask for a **mass gap $\Delta > 0$**, *not* an area law for Wilson loops. Second, asymptotic area-law confinement is **false** for centerless compact simple groups ($G_2, F_4, E_8$, and adjoint $SO(3)$), so any proof built on $Z(SU(2)) = \mathbb{Z}_2$ center symmetry blocks generalization to the full Clay problem. Third, Migdal–Kadanoff and reflection-positive chessboard bond-moving inequalities only provide one-sided bounds on $\log Z$ that break $O(4)$ rotational invariance and cannot control continuum $n$-point Schwinger functions.

6. **Uncontrolled Truncations (Dyson–Schwinger Hierarchies, Wetterich Functional RG, Gribov–Zwanziger Horizon Actions, Instanton Liquids).**
   - Truncating infinite Schwinger–Dyson towers or inserting phenomenological Gribov–Zwanziger horizon terms $\gamma_{\mathrm{GZ}}^4$ generates plausible mass scales on paper while breaking reflection positivity or discarding non-Borel-summable remainders with zero Banach-space error control. None of these can be rehabilitated into a rigorous proof.

7. **Semidefinite Programming (SDP) / Positivity Loop Bootstraps for Long-Distance Gaps.**
   - Makeenko–Migdal loop equations combined with reflection-positivity matrices (Kazakov–Zheng, Anderson–Kruczenski) yield rigorous bounds on *short-distance* plaquette expectations at fixed bare $\beta$, but the loop hierarchy is vastly underdetermined in the infrared: a gapless theory and a theory with mass gap $10^{-5}$ have virtually identical local plaquette expectations, and fixed-$\beta$ SDPs cannot take $a \to 0$.

8. **Continuous-Time Hamiltonian Lattice Gauge Theory (Kogut–Susskind) or Frustration-Free Finite-Size Gap Theorems (Knabe's Criterion).**
   - Formulating the cutoff on $\mathbb{R} \times a\mathbb{Z}^3$ breaks Euclidean $O(4)$ symmetry at the foundation, turning Lorentz restoration into a nightmare. Furthermore, Kogut–Susskind is **frustrated** ($[E_e^2, \mathrm{Tr}\,U_p] \neq 0$), so frustration-free finite-patch spectral-gap theorems (Knabe / Nachtergaele) do not apply.

9. **Large-$N$ Master Fields, AdS/CFT Dualities, Twistors, or Pure Instanton Moduli Spaces.**
   - Planar diagrams still diverge factorially from UV/IR renormalons, $N \to \infty$ explodes rigorous polymer phase-space bounds as $O(N^2)$, and semiclassical instanton gases diverge in the infrared precisely where Regime II lives.

---

## Summary Architecture at a Glance

1. **Target:** $G = SU(2)$ on $\mathbb{R}^4$ via the **Menotti–Onofri heat-kernel bare action** on $a\mathbb{Z}^4$ (exact OS2 at every $a > 0$, super-exponential character decay, zero bulk artifact transitions for all compact simple $G$), structured parametrically in $(G, \mathfrak{g}, \langle\cdot,\cdot\rangle_{\mathrm{Killing}})$ without center-symmetry crutches.
2. **Observables & Non-Triviality:** Two-stage decoupling via **compactly supported localized gradient-flow probes** $T^{(r)}_{\mu\nu}(x)$ in $B_r(x)$ ($a \to 0$ first at fixed $r > 0$ with zero UV counterterms, banking $O(4)$, OS2 on $\{x_0 > r\}$, $\mathrm{Spec}(H) \subset \{0\}\cup[\Delta,\infty)$, and $S_{3,c}^{(r)} \neq 0$; then $r \to 0^+$ inside the $O(4)$-symmetric UV regime with zero vacuum subtraction and zero anomalous dimension).
3. **Symmetry Restoration:** Deep-UV lattice-to-continuum orientation comparison at $\ell_{\mathrm{iso}}$ ($a \ll \ell_{\mathrm{iso}} \ll \ell_1$), exploiting $W(B_4)$ elimination of all dim-$\le 4$ anisotropy (and $W(F_4)$ elimination of dim-$6$ on $D_4$).
4. **Crossing the UV $\to$ Crossover $\to$ IR Bridge:** Single-scale Markovian RG using the **globally analytic quaternion Bessel blocking kernel** on the **index-4 Hadamard sublattice $T(\mathbb{Z}^4)$** ($\sqrt{2}$ scale step, 13 independent links/cell):
   - *Regime I ($\beta \ge \beta_1 \approx 5$–$8$):* Two-loop small/large-field polymer invariant with sharp computer-assisted Green's function Schur norms verified symbolically in Lean 4.
   - *Regime II ($\beta \in [1.4, \beta_1]$):* Finite chain of $\sim 15$–$25$ interval-tube steps certified by deterministic FLINT/ARB ball arithmetic + global Chebyshev-character/$6j$ algebra (zero Gribov horizons, adaptive soft stiffness preventing Griffiths–Pearce), checked by a compiled dyadic certificate verifier inside Lean 4's kernel.
   - *Regime III ($\beta \le 1.4$, or up to $\beta \approx 2.3$ via Hedge B):* Infinite-volume convergence and mass gap $\Delta \ge c/\ell_2 > 0$ via **Fernández–Procacci closed-surface character expansion** and the **Outward-Forest Bi-Invariant Dobrushin–Shlosman Coupling**.
