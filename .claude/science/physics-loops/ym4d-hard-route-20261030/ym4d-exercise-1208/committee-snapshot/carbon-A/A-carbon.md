# Attacking 4D Yang–Mills Existence and Mass Gap (Phase A)

## 1. Choice of Target: Assessing $SU(2)$ Against the Full Clay Problem

Your current working target—**4D pure $SU(2)$ Yang–Mills satisfying the full Osterwalder–Schrader (OS) axioms with $O(4)$ Euclidean invariance, linear growth, exponential clustering, and a strictly positive mass gap $\Delta > 0$**—is the right primary proving ground, **subject to three architectural guardrails** that must be locked in from Day 1 so you neither prove a vacuous theorem nor paint yourselves into an $SU(2)$-specific corner.

### 1.1 Guardrail 1: Lock in UV Non-Triviality and Gauge-Group Identification
A **free massive scalar glueball field** on $\mathbb{R}^4$ satisfies all Osterwalder–Schrader axioms (including $O(4)$ invariance, reflection positivity, linear growth, and exponential clustering) with a mass gap $\Delta = m > 0$. Therefore, "OS axioms + mass gap" **alone** is insufficient to solve the Jaffe–Witten Clay problem—and if formalized naively in Lean 4, can be discharged vacuously by a massive Gaussian free field.

To match Jaffe–Witten's requirement of a *non-trivial quantum Yang–Mills theory for gauge group $G$*, your target theorem must explicitly include **short-distance correspondence with asymptotically free $SU(2)$ Yang–Mills**:
- Local renormalized gauge-invariant operators (specifically the action density / trace anomaly scalar $\mathcal{O}_{F^2}(x) \sim \mathrm{Tr}(F_{\mu\nu}F_{\mu\nu})(x)$ and the traceless symmetric energy-momentum tensor $T_{\mu\nu}(x)$), or continuum smeared Wilson/gradient-flow observables, whose connected short-distance correlators as $|x-y| \to 0$ exhibit the non-Gaussian/perturbative UV scaling dictated by $G = SU(2)$ (e.g., $|x-y|^8 \langle \mathcal{O}_{F^2}(x) \mathcal{O}_{F^2}(y) \rangle_c$ governed by asymptotic freedom with $\beta_0 = \frac{11}{24\pi^2}$, or non-vanishing connected $3$-point / truncated $4$-point functions at short distances $r \ll \Delta^{-1}$).

### 1.2 Guardrail 2: Keep $SU(2)$ for Concrete Constants, Keep the Architecture Universal Across Compact Simple $G$
The Clay statement quantifies over **all compact simple gauge groups $G$**. Why start with $SU(2)$ anyway, and what must *not* rely on $SU(2)$ accidents?
- **Why $SU(2)$ is optimal first**: $\dim \mathfrak{su}(2) = 3$ (vs. $8$ for $SU(3)$), $SU(2) \cong S^3 \subset \mathbb{H}$ has real characters $U_{2j}(\cos\frac{\theta}{2})$, and exact Mandelstam trace closure $\mathrm{Tr}(U)\mathrm{Tr}(V) = \mathrm{Tr}(UV) + \mathrm{Tr}(UV^{-1})$ holds pointwise without $1/N$ remainders. If any step uses computer-assisted bounds, $\dim G = 3$ is drastically cheaper than $\dim G \ge 8$.
- **Why $\mathbb{Z}_2$-center mechanisms are a trap**: Compact simple Lie groups include **$G_2$, $F_4$, and $E_8$, which have trivial center $Z(G) = \{\mathbf{1}\}$** (as well as adjoint forms $G/Z(G)$ like $SO(3) = SU(2)/\mathbb{Z}_2$). In pure $G_2$ or $E_8$ Yang–Mills, dynamical gluons screen *every* representation, so large Wilson loops obey a **perimeter law** (string breaking), **yet the theory still has a mass gap $\Delta > 0$**. Any proof architecture built around $\mathbb{Z}_2$ center vortices, Polyakov center symmetry, or fundamental area law:
  1. Cannot generalize to the full Clay problem ($G_2, F_4, E_8$), and
  2. Historically confuses lattice-artifact thin $\mathbb{Z}_2$ vortices (which deconfine in 4D at $\beta_c^{\mathbb{Z}_2} \approx 0.88$) with smooth non-abelian chromomagnetic disorder at the crossover scale.
- **Universal bare action choice**: Do not hard-code the naive Wilson cosine action $S_W = \frac{\beta}{2}\sum_p \mathrm{Re}\,\mathrm{Tr}(\mathbf{1} - U_p)$ where character artifacts can create spurious bulk phase transitions (as happens in $SO(3)$ Halliday–Schwimmer or fundamental-adjoint $SU(N)$ planes). Keep both Wilson and the **Menotti–Onofri heat-kernel action** $e^{-S_{\text{HK}}(U_p)} = K_{g_0^2/2}(U_p) = \sum_{\rho \in \widehat{G}} d_\rho e^{-\frac{g_0^2}{2} C_2(\rho)} \chi_\rho(U_p)$ in view: $K_t$ has strictly positive character coefficients $\hat{K}_t(\rho) > 0$ for **every** compact simple $G$ and **every** $t > 0$ (guaranteeing exact Osterwalder–Seiler reflection positivity universally), eliminates lattice cosine pockets, and behaves identically across all compact simple $G$.

### 1.3 Why *Not* Switch Primary Target to Large-$N$ $SU(N)$, While Using Two Auxiliary Diagnostic Targets
- **Against $SU(\infty)$ as main target**: Unlike 2D vector models (such as large-$N$ Gross–Neveu, where Kopper–Magnen–Rivasseau 1995 proved dynamical mass generation around an exact soluble scalar saddle $\sigma_0$), $SU(N)$ Yang–Mills is a **matrix** model. Its $N = \infty$ planar limit is itself an unsolved 4D strongly coupled QFT; while planar graph counts grow only exponentially ($C^L$), **IR renormalons ($L!$) survive at $N = \infty$** from momentum-space bubble chains, and $\dim SU(N) = N^2 - 1 \to \infty$ destroys finite-dimensional computer-assisted bounds.
- **Two mandatory fast-turnaround benchmark targets** (used as falsification filters, not detours):
  1. **$4D$ compact $U(1)$ lattice gauge theory (Negative Filter)**: Rigorously proven massless ($\Delta = 0$, Coulomb phase) at weak coupling $\beta \gg 1$ by Guth (1980) and Fröhlich–Spencer (1982). **Any proposed mass-gap inequality that does not visibly fail when $SU(2)$ is replaced by $U(1)$ is guaranteed to be wrong.**
  2. **$2D$ $O(3)$ / $SU(2)\times SU(2)$ principal chiral model (Positive Filter)**: Shares asymptotic freedom, marginal criticality, unbounded UV spin-wave fluctuations, positive target Ricci curvature ($S^2 / S^3$), and dynamical mass generation across a $\beta \to \infty$ crossover, without 4D gauge redundancy and with $16\times$ smaller block geometry.

---

## 2. The True Shape of the Problem

Stripped of forty years of competing formalisms, 4D Yang–Mills is **not** a mystery about infinite-dimensional path integrals in the abstract. On the infinite lattice $\mathbb{Z}^4$ at bare coupling $\beta = 4/g_0^2 > 0$, reflection-positive infinite-volume Gibbs states already exist, and Osterwalder–Seiler (1978) already gives a positive self-adjoint lattice transfer matrix $0 \le T_\beta \le \mathbf{1}$ on the physical gauge-invariant Hilbert space $\mathcal{H}_\beta$.

The entire problem lives in the **relationship between two intrinsic, gauge-invariant lattice length scales as $\beta \to \infty$**:

1. **The Asymptotic-Freedom / Crossover Scale $\ell_{\text{AF}}(\beta)$**: Defined intrinsically on the lattice as the scale where a smoothed renormalized coupling (e.g., Lüscher gradient-flow action density $\tau^2 \langle \mathrm{Tr}\, G_{\mu\nu}^2(\tau) \rangle$ at $\sqrt{8\tau} = \ell$, or block-holonomy effective coupling) crosses a fixed reference value $g_*^2$. Perturbative UV renormalization group governs scales $1 \le \ell \le \epsilon_0 \ell_{\text{AF}}(\beta)$ and gives
   $$\ell_{\text{AF}}(\beta) \asymp \beta^{-\frac{51}{121}} \exp\!\left(\frac{3\pi^2}{11}\beta\right) \approx \beta^{-0.4215} e^{2.6917\,\beta} \qquad (\text{for } SU(2),\ \beta = 4/g_0^2).$$
2. **The Exponential Correlation Length $\xi(\beta) = m_{\text{lat}}(\beta)^{-1} \in (0, \infty]$**: The inverse spectral gap of $T_\beta$ on the vacuum-orthogonal gauge-invariant subspace $\mathcal{H}_{\beta,0}^\perp$.

### 2.1 The Two-Scale Synthesis
Set the physical lattice spacing using the UV crossover scale itself: $a(\beta) := \ell_{\text{AF}}(\beta)^{-1} \to 0$ as $\beta \to \infty$. Then the physical mass gap in $\Lambda_{\text{YM}}$-units is simply the scale ratio
$$\Delta_{\text{phys}}(\beta) = \frac{m_{\text{lat}}(\beta)}{a(\beta)} = \frac{\ell_{\text{AF}}(\beta)}{\xi(\beta)}.$$
Look at how every piece of the Clay problem maps onto this ratio and the three scale regimes ($a \ll \ell_{\text{AF}} \ll \infty$):

- **Why $\xi(\beta) \ge c_1 \ell_{\text{AF}}(\beta)$ is automatic from the UV**: Up to distances $r \le \epsilon_0 \ell_{\text{AF}}(\beta)$, asymptotic freedom keeps the running coupling tiny ($g^2(r) \le \epsilon_* \ll 1$), so connected curvature correlators decay algebraically like $r^{-8}(\ln r)^{-\gamma}$, preventing exponential decay from setting in much below $\ell_{\text{AF}}(\beta)$. (Indeed, even the leading $\beta \to \infty$ Gaussian limit at fixed lattice separation $R$ already forces $\lim_{\beta \to \infty} \xi(\beta) = +\infty$.)
- **Why $O(4)$ Euclidean rotational symmetry requires the UV ($1 \ll \ell_{\text{AF}}(\beta)$) and cannot come from IR arguments alone**: On $\mathbb{Z}^4$, strong-coupling equipotentials are $\ell^1$ hyperoctahedra, not Euclidean spheres. Continuum $O(4)$ invariance emerges **only** because in $d = 4$ pure Yang–Mills, bare axis-reflection symmetry ($x_\mu \mapsto -x_\mu$ in $W(B_4) \subset O(4)$) forbids the parity-odd $\theta$-term $\mathrm{Tr}(F_{\mu\nu}\tilde{F}_{\mu\nu})$ identically at every scale, leaving $O(4)$-invariant $\mathrm{Tr}(F_{\mu\nu}F_{\mu\nu})$ as the unique gauge-invariant local operator of dimension $\le 4$; hypercubic-anisotropic operators start at **scaling dimension $6$** (e.g., $\sum_\mu \mathrm{Tr}(D_\mu F_{\mu\nu} D_\mu F_{\mu\nu})$) and are suppressed across the UV RG flow by $O((a/\ell_{\text{AF}})^2 |\ln(a/\ell_{\text{AF}})|^\gamma) \to 0$, upgrading continuum $SO(4)$ invariance to full $O(4)$.
- **Why Reflection Positivity (OS2) and $n$-Point Linear Growth (OS0') do *not* require coarse-scale RG reflection positivity**: Block-spin / covariant RG destroys manifest reflection positivity on the coarse lattice because integrating out fluctuations produces weakly non-local polymer tails. **Never try to prove reflection positivity on coarse effective actions.** Instead, evaluate continuum Schwinger functions on Osterwalder–Schrader's time-ordered non-coincident Schwartz space $\mathcal{S}_<(\mathbb{R}^{4n})$ (where test functions vanish to infinite order at coincident times $x_{i,0} = x_{j,0}$). For disjointly supported $f_i \in C_c^\infty(\{x_0 > \delta\})$ and $a < \delta/10$, smeared bare lattice curvature operators $O^{(a)}(f_i)$ depend strictly on links in $\{y_0 > 0\}$, so **exact bare Osterwalder–Seiler link reflection positivity holds at every $a > 0$** and passes directly to the $a \to 0$ limit. Likewise, pairing UV multiscale short-distance OPE bounds (controlling negative powers of $\min_{i\neq j}|x_i - x_j|$) with 4D bare **chessboard inequalities** (controlling $n$-dependence via single-cube partition functions with smooth external sources) yields OS0' linear growth cleanly once UV RG bounds the renormalized free energy per unit physical volume.
- **Why Area Law $\neq$ Mass Gap**: Area law of a large fundamental Wilson loop $W(C)$ tests static quark confinement (and fails in centerless groups like $G_2$), whereas the mass gap is exponential decay $\langle O(x) O(y) \rangle_c \le C e^{-\Delta |x-y|}$ of separated local gauge-invariant operators (glueball exchange). Moreover, planar lattice Wilson loops undergo a **roughening transition** at $\beta_R \approx 1.9$ in $SU(2)$ (delocalization of a 2D lattice interface in 4D), whereas the glueball mass $m_{\text{lat}}(\beta)$ has **no** roughening singularity.

**Bottom line on the shape of the problem**: Once UV RG flows from bare scale $a \to 0$ down to the physical scale $\ell_1 = \epsilon_0 \ell_{\text{AF}}$ where the effective coupling reaches a small, **fixed, $a$-independent** value $\epsilon_*$, the UV cutoff $a$ has *already* been eliminated into $O(a^{2-\eta})$ remainders. Everything—both existence of the $O(4)$-invariant non-trivial OS continuum limit and $\Delta_{\text{phys}} > 0$—reduces to:
1. Constructing the converged UV-renormalized unit-lattice effective measure $\mu_{\epsilon_*}^*$ on $\mathbb{Z}^4$ (with local operator insertions and source free-energy bounds), and
2. Proving **uniform exponential decay of gauge-invariant correlations for $\mu_{\epsilon_*}^*$** across the remaining finite coupling bridge from $\epsilon_*$ to the strong-disorder cluster-expansion regime.

---

## 3. Where the Essential Difficulty Lies: The Four Mathematical Walls

Why has nobody connected Balaban's UV renormalization group (1984–1989) to Osterwalder–Seiler's strong-coupling cluster expansion (1978) in nearly four decades? Because four distinct, quantitative mathematical walls guard the crossover scale $\ell \sim \ell_{\text{AF}}(\beta)$. Any viable strategy must confront all four explicitly.

### 3.1 Wall 1: The Quantitative Crossover Gulf ($\beta_0 = \frac{11}{24\pi^2}$ Arithmetic)
A seductive naive idea is: *"Run analytical UV RG down to coupling $\epsilon_*$, then jump across a finite box $\Lambda_L$ of size $L > \xi(\epsilon_*)$ using a computer-assisted Dobrushin–Shlosman contraction."* Simple arithmetic destroys the naive version of this plan:
- For $SU(2)$, $\beta_0 = \frac{11}{24\pi^2} \approx 0.04644$, so $2\beta_0 \approx 0.09288 \approx \frac{1}{10.77}$.
- In pencil-and-paper constructive QFT (tracking 4D covariant Green's functions, Faddeev–Popov commutators, and polymer tree combinatorics with crude analytical bounds), the perturbative RG convergence threshold is tiny: $\epsilon_* \lesssim 10^{-4}$ to $10^{-6}$.
- At $g_{\text{eff}}^2 = \epsilon_* = 10^{-2}$, the correlation length in unit block-lattice spacings is on the order of
  $$\xi(\epsilon_*) \sim \exp\!\left(\frac{1}{2\beta_0 \epsilon_*}\right) \approx \exp(1077) \approx 10^{467}.$$
  Even at $g_{\text{eff}}^2 = 0.5$, $e^{10.77/0.5} \approx 2.3 \times 10^9$. No single-step finite-box computation in the universe can span a box of side $10^{467}$ or $10^9$.
- **Where the opening actually lies**: While the *linear box size* $L = 2^M \sim e^{10.77/\epsilon_*}$ grows exponentially in $1/\epsilon_*$, the **number of factor-2 RG scale doublings** grows only *linearly* in $1/\epsilon_*$:
  $$M(\epsilon_*) = \log_2 \xi(\epsilon_*) \approx \frac{15.5}{\epsilon_*} - \text{const}.$$
  Each factor-2 RG step in $SU(2)$ shifts $\beta_{\text{eff}} = 4/g_{\text{eff}}^2$ downward by $\Delta \beta_{\text{eff}} = 8\beta_0 \ln 2 \approx 0.2575$. Empirically and via the Hasenfratz–Hasenfratz / glueball scale ratio ($m_{0^{++}} \approx 6.5\,\Lambda_{\overline{\text{MS}}}$), in terms of true renormalized $\alpha_s(\ell) = \frac{g_{\text{eff}}^2(\ell)}{4\pi}$:
  - At $\alpha_s = 0.30$ ($g^2 \approx 3.8$): $\xi_{\text{gap}} \approx 2.7$ spacings ($\sim 2$ doublings to strong disorder).
  - At $\alpha_s = 0.15$ ($g^2 \approx 1.9$): $\xi_{\text{gap}} \approx 47$ spacings ($\sim 6$ doublings).
  - At $\alpha_s = 0.05$ ($g^2 \approx 0.63$): $\xi_{\text{gap}} \approx 4 \times 10^6$ spacings ($\sim 22$ doublings).
  Thus, **multi-step coarse-graining** reduces an impossible $10^7$-site length scale to **$\sim 15$–$30$ discrete RG steps**—*if and only if* tight computer-certified UV constants push $\epsilon_*$ up to $O(0.5)$ *and* you can execute ~20 non-perturbative RG steps through $g^2 \in [0.5, 4.0]$.

### 3.2 Wall 2: Percolation of the Large-Field Defect Gas & the Gribov Horizon
In Regime I ($g^2(\ell) \ll 1$), Balaban circumvents the global **Gribov–Singer obstruction** (impossibility of smooth global gauge fixing) by partitioning spacetime at each scale into:
- **Small-field cubes** ($|F_{\mu\nu}| \le C g(\ell)^{-1+\delta}$), where a local axial/covariant Landau gauge has a unique minimum far from the Gribov horizon and perturbation theory applies; and
- **Large-field defects**, bounded crudely as a sparse polymer gas suppressed by Peierls weights $\exp(-\kappa / g^2(\ell)) \ll 1$.

As $\ell \uparrow \ell_{\text{AF}}$, $g^2(\ell) \uparrow O(1)$ and $\exp(-\kappa / g^2(\ell)) \uparrow O(1)$: **the large-field defect gas percolates to $O(1)$ density, and typical fluctuations touch the Gribov horizon**. That percolation of $O(1)$ chromomagnetic curvature *is* the physical mechanism generating the mass gap, yet it simultaneously blows up the small-field/large-field expansion that carried you out of the UV.

### 3.3 Wall 3: The Three Traps Inside $g^2 \sim O(1)$ Coarse-Graining
When you switch back from tangent Lie-algebra variables $A_\mu \in \mathfrak{su}(2)$ to **compact group variables $U_e \in SU(2) \cong S^3$** at $g^2 \sim O(1)$ (eliminating unbounded bosonic field amplitudes), three hard technical traps wait inside the crossover:

1. **Pure-gauge zero modes defeat naive link-by-link Dobrushin contraction ($3 > 1$)**:
   On $\mathbb{Z}^4$, a link $e_0$ belongs to $6$ plaquettes and couples to $18$ neighbor links ($6$ parallel, $12$ perpendicular). Expanding around smooth fields with block-pinning stiffness $\kappa > 0$, the ratio of off-diagonal absolute couplings to diagonal stiffness $6 + \kappa$ is $\frac{6 + 12}{6 + \kappa} = \frac{18}{6+\kappa} \approx 3 > 1$, so naive un-gauge-fixed Dobrushin uniqueness fails completely—because pure-gauge modes $A_\mu = \partial_\mu \lambda$ have zero plaquette stiffness. Adding the covariant/Hodge gauge-fixing term $+\frac{\beta}{2}(d^* A)^2$ invokes the exact lattice Hodge identity
   $$\frac{1}{2}\|dA\|_2^2 + \frac{1}{2}\|d^*A\|_2^2 = \frac{1}{2}\langle A, -\Delta_{\text{Hodge}} A \rangle = \frac{1}{2}\sum_{\mu}\sum_{\langle x,y\rangle} |A_\mu(x) - A_\mu(y)|^2,$$
   which **cancels all $12$ perpendicular staple couplings identically**, dropping the linear sensitivity sum to $\frac{8}{8+\kappa} < 1$ for every $\kappa > 0$—at the cost of controlling the block-local Faddeev–Popov determinant $\det(-\Delta_{\text{FP}}(U))$ at $O(1)$ curvature.
2. **Griffiths–Pearce / van Enter–Fernández–Sokal non-Gibbsian threat**:
   Under discrete block-averaging $e^{-S'(V)} = \int \mathcal{D}U\, K_\gamma(V, \mathcal{B}(U)) e^{-S(U)}$, even when the *unconditioned* theory has finite correlation length, **hostile frustrated coarse configurations $V$** (e.g., coarse plaquettes near $-\mathbf{1} \in Z(SU(2))$ where two fine saddles compete inside blocks) can induce a first-order phase transition in the *conditioned* fine fluctuation system $\mu(dU \mid V)$. At $g^2 \ll 1$, frustrated $V$ are hidden in exponentially rare large-field polymers; at $g^2 \sim O(1)$, $V_{p'} \approx -\mathbf{1}$ occurs with $O(1)$ probability, so if $\mu(dU \mid V)$ loses exponential mixing for *any* $V$, the coarse effective action $S'(V)$ becomes non-local.
3. **The $144$-dimensional block quadrature barrier**:
   A single $2^4$ lattice hypercube contains $64$ links ($48$ independent $SU(2)$ holonomies modulo interior gauge transformations = **$144$ real dimensions**). Rigorous interval-arithmetic numerical integration works in dimensions $1$–$10$, never by brute-force grid quadrature in $\mathbb{R}^{144}$. Any computer-assisted step at $g^2 \sim O(1)$ must factorize into directional 1D sub-steps, Peter–Weyl character truncations (exploiting super-exponential Casimir decay $e^{-g^2 j(j+1)} < 10^{-16}$ for $j > 8$ when $g^2 \ge 0.5$), conditional single-link Wasserstein contractions, or semidefinite/variational dual bounds.

### 3.4 Wall 4: Absence of Scalar Positivity Representations & $d=4$ SPDE Criticality
- **Oscillating $6j$-symbol signs block random-current / FK percolation**: Unlike Ising/$\phi^4_4$ (where Aizenman–Duminil-Copin used positive random currents) or 4D $U(1)$ Villain models (positive dual integer 2-form representations), dual spin-foam surface sums for $SU(2)$ over plaquette spins $j_p \in \frac{1}{2}\mathbb{N}$ carry Wigner $6j$/$15j$ vertex symbols with **alternating signs**, defeating geometric percolation comparisons.
- **$d=4$ parabolic scaling criticality blocks subcritical SPDE regularity structures**: In the Parisi–Wu Langevin SPDE $\partial_t A_\mu = -D^\nu F_{\nu\mu} + D_\mu(\partial^\nu A_\nu) + \xi_\mu$ over $\mathbb{R}_{\text{time}} \times \mathbb{R}^4$ (parabolic dimension $4 + 2 = 6$), spacetime white noise $\xi$ has parabolic Hölder regularity $-3-\epsilon$, so $A_\mu$ has regularity $-1-\epsilon$, and both $A\partial A$ and $A^3$ have regularity $-3-\epsilon$—**matching the noise regularity**. $d=4$ Yang–Mills sits right on the **critical barrier** where Hairer's regularity structures and paracontrolled calculus break down (infinitely many divergent trees of non-positive degree), while the DeTurck gauge-fixing drift $+D_\mu(\partial^\nu A_\nu)$ breaks reversibility and forfeits bare OS reflection positivity.

---

## 4. Recommended Attack Architecture: Which Routes to Take and Why

Do not treat the problem as a single monolithic 500-page calculation. Divide it cleanly at a concrete **unit-lattice Banach-space interface** so that the continuum UV limit ($a \to 0$, $O(4)$ restoration, reflection positivity, growth bounds, and short-distance $SU(2)$ identification) is **completely decoupled** from the finite-scale non-perturbative crossover problem.

```
Bare RP Lattice (spacing a_N = 2^{-N}, coupling beta_N)
   │
   │  STAGE I: Directional Covariant UV RG (N -> infinity steps, g^2 <= eps_*)
   │  [Analytical + Ball-Arithmetic Tight Constants + Lean-Verified Combinatorics]
   ▼
INTERFACE: Unit-Lattice Polymer Ball  B_{delta_*}(mu^*_{eps_*})  on Z^4
   │  (a -> 0 ALREADY TAKEN; O(4) up to O(4^{-N}); Short-Distance AF Locked In)
   │
   │  STAGE II: Crossover Bridge (M(eps_*) ~ 15-30 finite scales, g^2: eps_* -> G_SC^2)
   │  [Dual-Track: Track B1 (Soft-Kernel CAP-RG)  ||  Track B2 (Orbit-Wasserstein / S^3 Localization)]
   ▼
Strong-Disorder / Dobrushin-Shlosman / Kotecky-Preiss Threshold on Coarse Z^4
   │
   │  STAGE III: Cluster Expansion to R^4 + Bare-Lattice OS Reconstruction
   │  [Exact Bare RP + 4D Chessboard OS0' Growth + Mass Gap Delta_phys > 0]
   ▼
Full Clay Target for SU(2) (Ready to Lift Parametrically to Compact Simple G)
```

### 4.1 The Master Firewall: Conditional OS Reconstruction via $\mathcal{B}_{\delta_*}(\mu_{\epsilon_*}^*)$
Fix a reflection-positive bare lattice action on $\mathbb{Z}^4$ (test both Wilson and Menotti–Onofri heat-kernel; heat-kernel is preferred for universal group harmony, Wilson for exact polynomial/quaternionic algebra in $SU(2) \subset \mathbb{H} \cong \mathbb{R}^4$). Choose a small, fixed renormalized coupling threshold $\epsilon_* > 0$ (to be maximized in Stage I).

Split the entire proof into two independent theorems joined at a precisely specified Banach ball $\mathcal{B}_{\delta_*}(\mu_{\epsilon_*}^*)$ of gauge-invariant, hypercubic-symmetric, exponentially decaying polymer actions on the unit lattice $\mathbb{Z}^4$:

- **Theorem A (UV Convergence & Conditional OS Reconstruction)**:
  1. Tuning $\beta_N$ via 2-loop asymptotic freedom + an implicit-function contraction on the marginal flow, $N$ exact covariant RG steps map the bare measure on $(2^{-N}\mathbb{Z})^4$ (with spacing $a_N = 2^{-N}\ell_1$) into $\mathcal{B}_{\delta_*}(\mu_{\epsilon_*}^*)$ on $\mathbb{Z}^4$, converging in polymer norm as $N \to \infty$ to a unique continuum-renormalized unit-lattice measure $\mu_{\epsilon_*}^*$ whose hypercubic-anisotropic dimension-$\ge 6$ remainders vanish as $O(4^{-N} N^\gamma)$.
  2. **Conditional Bridge Implication**: *If* every measure in $\mathcal{B}_{\delta_*}(\mu_{\epsilon_*}^*)$ exhibits uniform exponential decay of connected gauge-invariant correlators at rate $\Delta_* > 0$ on $\mathbb{Z}^4$ (and uniform pressure bounds with smooth bounded external sources), *then* the bare rescaled Schwinger functions of renormalized curvature polynomials converge as $N \to \infty$ to continuum Schwinger functions on $\mathbb{R}^4$ satisfying **all Osterwalder–Schrader axioms** (OS0' linear growth via 4D bare chessboard estimates + source free-energy bounds, OS1 $E(4) = \mathbb{R}^4 \rtimes O(4)$ invariance, OS2 bare link reflection positivity, OS3 symmetry, OS4 clustering with mass gap $\Delta_{\text{phys}} = \Delta_*/\ell_1 > 0$) **plus UV asymptotic-freedom non-triviality**.

- **Theorem B (Exponential Clustering of $\mathcal{B}_{\delta_*}(\mu_{\epsilon_*}^*)$)**:
  Every lattice gauge measure $\mu \in \mathcal{B}_{\delta_*}(\mu_{\epsilon_*}^*)$ on $\mathbb{Z}^4$ has uniform infinite-volume exponential decay of connected gauge-invariant correlations with rate $\Delta_* > 0$.

**Why this separation is decisive**: Theorem A contains zero guesswork—it modernizes and sharpens Balaban (1984–1989) + Osterwalder–Seiler (1978) + Glimm–Jaffe chessboard reconstruction. Formalizing the interface and top-level deduction of Theorem A in Lean 4 early guarantees that no subtle axiom mismatch (like OS1973 vs. OS1975 growth bounds, or broken RP from gauge fixing) survives, while isolating 100% of the open mathematical risk inside a clean, UV-finite unit-lattice statistical mechanics theorem (Theorem B).

### 4.2 Stage I Route: Directional Block-RG + Computer-Certified Constants to Maximize $\epsilon_*$
Do **not** transcribe Balaban's original 1984–1989 papers literally. Instead:
1. **Factorize each scale-2 RG step into four sequential 1D directional blocking steps** $\mathbb{Z}^4 \to 2\mathbb{Z}\times\mathbb{Z}^3 \to (2\mathbb{Z})^2\times\mathbb{Z}^2 \to (2\mathbb{Z})^3\times\mathbb{Z} \to (2\mathbb{Z})^4$ (in the spirit of Dimock's reformulation of Balaban and Brydges–Guadagni multiscale polymers). Blocking $2\times 1\times 1\times 1$ dimers instead of $2^4 = 16$-site hypercubes slashes polymer intersection combinatorics by orders of magnitude while restoring full hypercubic symmetry every fourth sub-step.
2. **Replace loose pencil-and-paper dimensional constants with computer-certified ball-arithmetic bounds**: Compute the exact 4D covariant block-averaging Green's functions $G(x,y)$ via FFT + rigorous rational/interval enclosure, bounding their $\ell^1$/exponentially weighted norms to 10+ digits rather than losing factors of $10^5$ to crude Cauchy–Schwarz estimates. Every factor-of-$2$ gain in $\epsilon_*$ cuts the remaining crossover RG step count $M(\epsilon_*) \approx 15.5/\epsilon_*$ **in half**.

### 4.3 Stage II Route: Dual-Track Attack on the Crossover Bridge (Theorem B)
Because crossing $g_{\text{eff}}^2 \in [\epsilon_*, G_{\text{SC}}^2]$ is the unsolved core of the Millennium Problem, run **two parallel, falsifiable tracks** rather than betting blindly on one:

#### Track B1 (Primary): Soft Heat-Kernel CAP-RG + Hodge-Gauge Conditioned-Fluctuation Contraction
Instead of jumping across $\xi(\epsilon_*)$ in one box, continue iterating a **soft heat-kernel blocking transformation**
$$e^{-S_{k+1}(V)} = \int \mathcal{D}U \prod_{e'} K_{\gamma_k}\!\left(V_{e'} \mathcal{B}_{e'}(U)^{-1}\right) e^{-S_k(U)}$$
across the $M(\epsilon_*) \sim 15$–$30$ directional steps from $g_{\text{eff}}^2 = \epsilon_*$ down to $\beta_{\text{eff}} \lesssim 1.0$, where Osterwalder–Seiler / Kotecký–Preiss strong-coupling cluster expansion takes over unconditionally.
- **How to avoid $144$-dimensional quadrature at $g_k^2 \sim O(1)$**: Do *not* integrate over blocks by grid quadrature. Instead, prove that the **conditioned fluctuation measure $\mu_k(dU \mid V)$** (after block-local tree/Hodge gauge fixing so perpendicular zero-mode couplings cancel!) satisfies a **single-link / dimer conditional Wasserstein contraction uniformly in $V$** when the heat-kernel stiffness $\gamma_k^{-1}$ is tuned appropriately, while representing single-plaquette/polymer kernels in truncated $SU(2)$ Peter–Weyl characters $j \le J_{\max} \approx 8$ with rigorously bounded Casimir tails $\sum_{j > J_{\max}} (2j+1) e^{-g_k^2 j(j+1)/2}$.
- **Crucial gate**: This track succeeds *if and only if* tuning $\gamma_k$ avoids the Griffiths–Pearce frustrated-$V$ obstruction across $\beta_{\text{eff}} \in [1.0, 5.0]$—which we test numerically in **Week 1** before investing months of proof engineering (see Section 5 & Section 6).

#### Track B2 (Complementary / Backup): Intrinsic Non-Perturbative Disorder on $SU(2) \cong S^3$
If adversarial coarse configurations $V$ *do* trigger Griffiths–Pearce long-range correlations in discrete block-RG around $\beta_{\text{eff}} \approx 2.3$, bypass discrete block boundaries by attacking exponential mixing directly via the geometry of $SU(2) \cong S^3$:
1. **Gauge-Orbit Dobrushin–Shlosman Contraction + Convex Duality at the Crossover Scale**: Formulate Dobrushin–Shlosman finite-size contraction directly on the **quotient metric space of gauge orbits** $\mathcal{A}(\Lambda_{L_0}) / \mathcal{G}_{\text{int}}(\Lambda_{L_0})$ with quotient Wasserstein distance
   $$d_{\mathcal{G}}(U, U') := \inf_{g|_{V_{\text{int}}} \in SU(2)^{V_{\text{int}}},\, g|_{\partial}= \mathbf{1}} \sum_{e \in E(\Lambda_{L_0})} d_{S^3}(g_x U_{xy} g_y^{-1}, U'_{xy}),$$
   which eliminates spurious boundary pure-gauge sensitivity identically. Instead of quadrature on $\Lambda_{L_0}$, investigate bounding conditional covariance / log-Sobolev constants via **multiscale stochastic localization / Bakry–Émery curvature on $S^3$**—explicitly exploiting strict positivity of the bi-invariant Ricci curvature ($\mathrm{Ric}_{S^3} = 2 g_{\text{unit } S^3} > 0$, and universally $\mathrm{Ric}_G = \frac{1}{4} B_{\text{Killing}} > 0$ for every compact simple $G$, versus $\mathrm{Ric}_{S^1} = 0$ for abelian $U(1)$).
2. **Exact $SU(2)$ Single-Loop Schwinger–Dyson + Reflection-Positivity Semidefinite Bounds**: By Cayley–Hamilton on $SU(2)$ ($V + V^{-1} = (\mathrm{Tr}\,V)\mathbf{1}$), **disconnected products of separated Wilson loops collapse identically to single connected "dumbbell" loops** along any connecting path $\Gamma$:
   $$\mathrm{Tr}(M_{C_1})\,\mathrm{Tr}(M_{C_2}) = \mathrm{Tr}(M_{C_1} P_\Gamma M_{C_2} P_\Gamma^{-1}) + \mathrm{Tr}(M_{C_1} P_\Gamma M_{C_2}^{-1} P_\Gamma^{-1}).$$
   Consequently, the infinite-volume $SU(2)$ Schwinger–Dyson loop equations are **100% linear** in single-loop expectations $\{\langle W(C) \rangle\}$ at finite $N = 2$ (no large-$N$ factorization required!). Paired with Osterwalder–Seiler reflection positivity matrices $\langle \overline{\Theta \mathcal{O}}\,\mathcal{O} \rangle \succeq 0$, exact rational semidefinite programming (SDP) produces rigorous, non-perturbative two-sided bounds on short/medium-distance correlators and plaquette/vortex densities across $\beta \in [1.5, 4.0]$—which can supply certified a priori disorder inputs to a conditional contraction argument.

### 4.4 Deploying Your Team's Specific Resources

#### Multi-Provider AI Protocol: Adversarial Red / Blue / Judge Separation
Never let the same model family both invent and review an analytical bound; correlated blind spots across prompts within one provider will rubber-stamp subtle sign, gauge-boundary, or Jensen-inequality errors.
- **Blue Role (Architect / Constructor)**: Designs covariant kernels, polymer tree estimates, character expansions, and candidate localization/contraction inequalities.
- **Red Role (Adversarial Falsifier — strictly a different model provider)**: Tasked solely with breaking Blue's lemma within 1 hour via: (i) substituting $G = U(1)$ at large $\beta$, (ii) substituting a free massive scalar field into abstract specs, (iii) running differentiable Riemannian counterexample search on $(S^3)^{|E|}$ (Machine 2), and (iv) hunting hidden swap-of-quantifier or one-sided Jensen ratio bugs.
- **Judge Role (Formalizer / Interface Auditor)**: Translates surviving finite-dimensional lemmas and module interfaces into Lean 4 on Machine 1; rejects any informal lemma whose hypotheses drift from upstream outputs.

#### Two-Machine Hardware Split
- **Machine 1 (Formal Proof & Exact Symbolic/Interval Engine)**: Continuous Lean 4 / Lake build server; verified dyadic/rational interval-arithmetic certificate generation (Python/FLINT/ARB $\to$ Lean 4 kernel `norm_num` / custom tactic certificates); exact symbolic algebra for lattice covariant Laplacians, Baker–Campbell–Hausdorff series, and $SU(2)$ Clebsch–Gordan / $6j$ identities.
- **Machine 2 (Adversarial Numerical Falsification & Diagnostics Lab)**: GPU-accelerated PyTorch/JAX **Riemannian optimization on $(S^3)^{|E|}$** (searching for worst-case frustrated coarse configurations $V$ and worst-case boundary conditions $\eta$), hybrid Monte Carlo / heat-bath measurements of conditioned fluctuation correlation lengths $\xi_{\text{fluct}}(V)$, and high-precision SDP bootstrap solvers (SDPA-GMP / Clarabel) for exact rational dual certificates at $\beta \in [1.5, 4.0]$.

#### High-Leverage Lean 4 Policy (Avoiding "Formalization Theater")
Do **not** spend the next year formalizing 1975 multivariable complex edge-of-the-wedge Wightman tube-domain continuation in Lean 4 while Theorem B remains open. Use Lean 4 where human and AI mathematical error rates are highest:
1. **Top-down specification & vacuity audit first**: Formalize the exact statements of Theorem A, the Banach-ball interface $\mathcal{B}_{\delta_*}(\mu_{\epsilon_*}^*)$, and Theorem B, and have the Red agent try to satisfy your top-level Lean target with a trivial/Gaussian model.
2. **Error-prone lattice gauge identities & RG combinatorics**: Formalize lattice Hodge identities, covariant derivative Leibniz/commutator rules on $\mathbb{Z}^4$, Osterwalder–Seiler link reflection positivity, 4D chessboard inequalities, and Kotecký–Preiss polymer convergence criteria.
3. **Kernel-verified CAP numerical certificates**: Every computer-assisted bound on 4D propagators, character tails, or finite-step RG contractions must emit rational bounds checked inside Lean 4, eliminating unverified C++/Python code from the trusted computing base.
4. **Finite-lattice guillotine**: Before trying to prove any new non-perturbative inequality on $\mathbb{Z}^4$, formalize and check it on a tiny finite graph (e.g., a single plaquette or $2^4$ torus) in Lean 4 alongside numerical optimization.

---

## 5. First Concrete Steps (Weeks 1–4 Action Plan)

Execute these five concrete deliverables in parallel across Machine 1, Machine 2, and your multi-provider AI roster. They are ordered to surface hidden obstructions **before** heavy proof engineering begins.

### Step 1 (Machine 2, Days 1–7): The Adversarial Frustrated-$V$ Diagnostic for Track B1
Before spending months proving uniform polymer bounds for crossover RG, test Track B1's critical physical/mathematical assumption directly:
- Implement directional ($2\times 1^3$) and isotropic ($2^4$) soft heat-kernel block-averaging $K_\gamma(V \mathcal{B}(U)^{-1})$ in PyTorch/JAX on $4^4$ and $8^4$ lattices for $SU(2)$ across $\beta \in [1.0, 6.0]$ and kernel stiffnesses $\gamma^{-1} \in [0.5, 25]$.
- Run **Riemannian Adam gradient ascent on $(S^3)^{E_{\text{coarse}}}$** (seeded with random fields, instantons, and maximally frustrated $\mathbb{Z}_2$ checkerboard plaquettes $V_{p'} = -\mathbf{1}$) to *maximize* the conditioned fine fluctuation susceptibility and block-Hodge-gauge single-link Wasserstein sensitivity matrix norm.
- **Deliverable**: A quantitative map of $\sup_V \xi_{\text{fluct}}(V; \beta, \gamma)$ across $\beta \in [1.0, 6.0]$. If a choice of $(\mathcal{B}, \gamma(\beta))$ keeps $\sup_V \xi_{\text{fluct}}(V) \ll 1$ with single-link contraction $< 1$ uniformly in $V$, Track B1 has a clear path; if frustrated $V$ triggers a Griffiths–Pearce spike across all $\gamma$, you save six months in Week 1.

### Step 2 (Machine 1, Days 1–10): Exact Quantitative $\epsilon_*$ Ceiling Calculation for Stage I
Before writing full polymer tree estimates, determine how large $\epsilon_*$ can realistically be made in Stage I:
- Compute in FLINT/ARB ball arithmetic the exact 4D lattice Hodge–Landau Green's functions and covariant derivative kernels for Dimock-style 1D directional blocking ($\mathbb{Z}^4 \to 2\mathbb{Z}\times\mathbb{Z}^3$).
- Evaluate the exact linearized + leading cubic/quartic small-field RG contraction norms to obtain a sharp upper ceiling $\epsilon_*^{\max}$ on the analytical/CAP UV RG exit threshold.
- **Deliverable**: Concrete number for $\epsilon_*^{\max}$ and the implied crossover step count $M(\epsilon_*) \approx 15.5/\epsilon_*$. Reaching $\epsilon_* \in [0.3, 0.8]$ ($M \approx 20$–$50$ steps) validates finite-step CAP-RG; getting stuck below $10^{-3}$ rules out naive step-by-step interval iteration immediately.

### Step 3 (Machine 1 + Cross-Provider Red/Judge, Days 1–14): Lean 4 Top-Level Spec, Vacuity Audit, and Bare RP/Chessboard Skeleton
Build the formal firewall in Lean 4 first:
1. State the exact Continuum Target (OS0'–OS4 + mass gap $\Delta > 0$ + short-distance $SU(2)$ asymptotic-freedom scaling clause).
2. Formalize bare $SU(2)$ Wilson and character-positive (heat-kernel) lattice measures on finite periodic tori $\mathbb{T}_{2L}^4$, **Osterwalder–Seiler link reflection positivity**, and the **4D hypercubic chessboard inequality** reducing $n$-point OS0' linear growth bounds on disjoint cubes to single-cube partition functions with bounded smooth external sources.
3. Define the abstract Banach-ball interface $\mathcal{B}_{\delta_*}(\mu_{\epsilon_*}^*)$ separating Theorem A from Theorem B.
4. **Adversarial Vacuity Audit**: Have a rival-provider Red model try to instantiate your Lean target with (a) a free massive scalar field, (b) an ultralocal disconnected lattice measure, and (c) $4D$ $U(1)$ gauge theory. Patch every missing hypothesis until all cheat instantiations fail to typecheck or fail a stated axiom.

### Step 4 (Machine 2 + Blue/Red Pair, Weeks 2–4): Automated $U(1)_4$ Negative & $2D\ O(3)$ Positive Filter Harness
Stand up an automated numerical + symbolic falsification suite containing:
- **$4D$ compact $U(1)$ LGT** at $\beta = 1.5 > \beta_c^{U(1)} \approx 1.01$ (deconfined massless Coulomb phase), and
- **$2D$ $O(3)$ nonlinear $\sigma$-model** (and $2D$ $SU(2)$ principal chiral model) across $\beta \in [0.5, 2.5]$.
Every candidate contraction, localization, or bootstrap inequality proposed for Stage II must run through this harness automatically before anyone invests formal proof effort.

### Step 5 (Machine 1 + Machine 2, Weeks 2–4): Push the Rigorous Strong-Coupling Floor $\beta_{\text{SC}}$ Upward via CAP Cluster Bounds
Textbook analytical strong-coupling proofs for 4D $SU(2)$ stop around $\beta_{\text{SC}} \lesssim 0.2$, whereas the true strong-coupling series radius reaches $\beta \approx 1.9\text{–}2.0$ ($u(\beta) = I_2(\beta)/I_1(\beta) \approx 0.41\text{–}0.43$).
- Enumerate exact low-order 4D plaquette-polymer incompatibility graphs on Machine 1 and apply **Fernández–Procacci** (improvements over Kotecký–Preiss) cluster-expansion convergence criteria with Lean-verified rational arithmetic.
- **Deliverable**: Push the unconditionally proven strong-coupling mass-gap floor from $\beta \approx 0.2$ up toward $\beta_{\text{SC}} \in [1.1, 1.6]$. Every $+0.26$ gained in $\beta_{\text{SC}}$ removes an entire non-perturbative RG step from the bottom of the crossover bridge.

---

## 6. Early Kill Criteria: How We Know Quickly That a Route Is Wrong

Enforce these six objective kill switches across all human and AI tracks:

1. **The $U(1)_4$ Acid Test (Instant Kill)**: If a proposed mass-gap proof or crossover contraction does not explicitly break down when $G = SU(2)$ is replaced by $G = U(1)$ on $\mathbb{Z}^4$ at large $\beta$, **it is false** (Guth 1980; Fröhlich–Spencer 1982). A valid proof must depend quantitatively on a strictly non-abelian invariant ($\beta_0 \propto C_2(\mathrm{Ad}) > 0$, $\mathrm{Ric}_{S^3} > 0$, or non-vanishing Lie brackets).
2. **The One-Sided Jensen / Bond-Moving Ratio Trap (Instant Kill)**: Any Migdal–Kadanoff, variational, or character-dropping inequality that bounds $Z \ge Z_{\text{lower}}$ from one side and uses it to bound a correlation function or twisted/untwisted partition-function ratio $Z_{\text{tw}}/Z_0$ (the classic Tomboulis 1983 error) is immediately invalid without a matching upper bound whose error is strictly smaller than $e^{-\Delta R}$.
3. **Persistent Griffiths–Pearce Frustration Across All Blocking Kernels (Kills Track B1)**: If Step 1 discovers coarse configurations $V \in (S^3)^{E_{\text{coarse}}}$ at $\beta \in [1.8, 3.5]$ for which the conditioned fine fluctuation correlation length $\xi_{\text{fluct}}(V)$ diverges with box size under *every* tested covariant blocking kernel and stiffness $\gamma$, halt discrete block-spin CAP-RG across the crossover and pivot immediately to Track B2 (continuous $S^3$ localization / gauge-orbit finite-box contraction).
4. **UV Contraction Ceiling $\epsilon_*^{\max} < 10^{-3}$ (Kills Naive Step-by-Step Interval Iteration)**: If Step 2 reveals that even with exact 4D lattice Green's functions and directional sub-steps, small-field polymer contraction fails above $g^2 = 10^{-3}$ ($> 15,000$ RG steps remaining), step-by-step interval propagation of polymer norms will blow up via wrapping effects; you must either construct an analytical asymptotic RG invariant cone up to $g^2 \sim 0.3$ or rely on Track B2.
5. **The Spectral-Tail Illusion in Truncated Bootstrap / Loop Equations (Instant Kill)**: Bounding $|\langle O(0) O(R) \rangle_c| \le 10^{-6}$ for $R \le 12$ via SDP bootstrap **never** implies a mass gap $\Delta > 0$ by itself, because a spectral measure $(1 - 10^{-6})\delta_{e^{-1}} + 10^{-6}\delta_1$ satisfies every finite-$R$ bound while having $\Delta = 0$. Bootstrap bounds are valid *only* as certified inputs to a Markovian / Dobrushin–Shlosman conditional contraction theorem.
6. **Coarse-Scale Reflection-Positivity Dependence (Instant Kill)**: Any proof sketch that assumes intermediate RG-blocked actions $S_k(V)$ ($k \ge 1$) satisfy Osterwalder–Seiler reflection positivity is dead on arrival; non-local polymer tails break coarse RP after a single blocking step. RP must always live on the bare lattice ($k = 0$).

---

## 7. What a Team Like Ours Should NOT Spend Effort On

With multi-provider AI models, two machines, and Lean 4, your scarcest resource is **disciplined focus on the actual mathematical bottleneck**. Do not spend effort on any of the following nine traps:

1. **4D Stochastic Quantization / Regularity Structures / Paracontrolled SPDEs**: $d = 4$ Yang–Mills is scaling-critical (destroying subcritical regularity-structure trees), DeTurck gauge-fixing drift forfeits reversibility and OS reflection positivity, and global $t \to \infty$ Langevin ergodicity across Gribov horizons is just as hard as the lattice crossover without bare RP.
2. **Bottom-Up Lean 4 Formalization of 1970s Multivariable Complex Wightman Reconstruction Before Solving Theorem B**: Formalizing Bargmann–Hall–Wightman tube-domain analytic continuation and edge-of-the-wedge theorems in Mathlib4 would consume months of elite formalization effort on settled 1975 functional analysis while leaving the Millennium Problem (`Theorem B`) untouched. State OS1975 cleanly with verified hypotheses (including OS0'!) and attack the open physics/mathematics first.
3. **Thin $\mathbb{Z}_2$ Center-Vortex / Monopole Percolation Models & Fundamental Area-Law Proofs**: Thin $\mathbb{Z}_2$ vortices deconfine at $\beta \approx 0.88$ in 4D; planar Wilson loops hit an irrelevant interface roughening singularity at $\beta_R \approx 1.9$; and centerless simple groups ($G_2, F_4, E_8$) have perimeter law *with* a mass gap. Target local gauge-invariant correlator clustering ($\Delta > 0$), not static quark string tension ($\sigma > 0$).
4. **Brute-Force Interval Quadrature on Multi-Dimensional Lattice Blocks**: A single $2^4$ gauge block has $144$ continuous real dimensions. Never attempt grid-based numerical integration over $(S^3)^{48}$; use directional 1D sub-steps, single-link conditional Wasserstein contractions, and truncated Peter–Weyl characters.
5. **Equilibrium Average-Case Monte Carlo "Confirmations"**: Lattice physicists have measured $SU(2)$ glueball masses to $1\%$ precision since the 1980s. Spend **zero** compute confirming typical-case scaling; spend 100% of numerical compute on **worst-case adversarial optimization** ($\sup_V, \sup_\eta$), **exact ball-arithmetic operator norms**, and **exact rational SDP/cluster certificates**.
6. **Uncontrolled Continuum Truncations (Wetterich FRG, Dyson–Schwinger Truncations, Unproven Resurgence/Trans-Series)**: Truncating an infinite hierarchy without an explicit Banach-space remainder norm cannot be repaired afterward and cannot be certified in Lean 4.
7. **Direct Continuum Hamiltonian / Operator-Algebra Approaches Without a Lattice UV Cutoff**: Constructing the renormalized Yang–Mills Hamiltonian $\int (E^2 + B^2)$ and non-abelian Gauss-law constraint directly in continuum $\mathbb{R}^3$ forces you to solve 4D UV renormalization *without* Euclidean symmetry or Osterwalder–Seiler reflection positivity.
8. **Adiabatic $\mathbb{R}^3 \times S^1_L$ Double-Trace Continuation as the Main Route**: Center-stabilized $\mathrm{YM}_4$ on small $\mathbb{R}^3 \times S^1_L$ is a great weakly coupled 3D-monopole toy model, but taking $L \to \infty$ while turning off the $O(4)$-breaking double-trace deformation $c \to 0$ hits the exact same $g \sim O(1)$ crossover barrier while forfeiting manifest $O(4)$ symmetry.
9. **Single-Provider AI Self-Review Loops**: Never let an AI model verify its own informal constructive bounds without an adversarial cross-provider Red agent, a numerical counterexample search on Machine 2, and a finite-lattice Lean 4 typecheck on Machine 1.
