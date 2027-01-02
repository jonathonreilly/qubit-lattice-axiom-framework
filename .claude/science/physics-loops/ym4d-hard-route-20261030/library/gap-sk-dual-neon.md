# Row 1787 (gap-sk-dual-neon): Order-One SU(2) Blocking Dual Enclosure (`(S-k)` Kill Test) and Closed-Form Proof of `(ORD-S)`

- **Model / Lead:** Gemini 4 Neon xhigh, laptop agy
- **Date:** 2026-11-28 (completed 2026-11-29)
- **Pinned commit:** `e50e871398` (from `git log -1 --format=%h`)
- **Lane:** `.claude/science/physics-loops/ym4d-hard-route-20261030`
- **Status:** DONE (author only, unchecked by another provider; no Lean run; exact rational certificates verified in `python3 -I` with `fractions.Fraction` only; float SDP solver used only to find candidate dual matrices, never to prove)

---

## 0. Reading Log and Provenance

Files read before Phase 2 (Phase 1 closed-folder): `library/gap-purity-crux-card.md` (in full).

Files read in Phase 2:
- `library/gap-purity-direction-neon.md` (row 1781, §5 Rank 3 and §§6–7, via `git show HEAD:...`) and `library/gap-purity-directions-check-opus.md` (row 1785, in full)
- `library/gap-o1step-neon.md` (row 1783, via `git show HEAD:...`) and `library/gap-o1step-neon-check-opus.md` (row 1786, in full)
- `library/gap-cont-ct4-fable.md` (row 1751, in full, especially §3.5 on `(S-k)`)
- `library/gap-largen-build-fable.md` (row 1708, in full, especially §3 Lemma 1)
- `library/gap-largen-lv4-fable.md` (row 1741, in full, especially §5.3 Lemma H)
- `library/gap-cont-wellsearch-fable.md` (row 1753, `WELL`), `library/gap-floor-fl1-astra62.md`, `library/gap-floor-fl2-astra62.md` (row 1754 eq. (1)–(2)), `library/gap-floor-fl2b-astra62-check-opus.md`, `library/gap-largen-vort-fable.md` (row 1734)
- `library/gap-su2-wells-fable.md` (row 1794, in full, especially §7 `(ORD-S)`) and `library/gap-su2-wells-fable-check-astra62.md` (row 1800, in full)
- `library/ladders/SU2.md` (in full, rungs `S2`, `S2k`, `SW-d`) and `library/open-registry.md` (L990–1032)

Exact computation policy: All computations ran via isolated `python3 -I` using only the standard library (`fractions.Fraction` and `math.isqrt` for proofs). No external packages (`sympy`, `numpy`, `scipy`, `cvxpy`) are installed. A custom float barrier-Newton solver searched for candidate dual matrices in Theorem 5; exact rational `LDL^T` factorizations in `fractions.Fraction` verify every printed dual certificate with zero floating-point steps. Float numbers labeled `GUIDE` illustrate margins and never enter any proof.

---

## 1. Executive Summary of Verdicts

This row tests two positivity-dual targets on 4D $SU(2)$ Wilson gauge theory with the exterior fully integrated (never frozen, avoiding the frozen-exterior wells of row 1753 `WELL` and row 1783 `CHIMNEY-WELL`):

1. **Target 1 — `(S-k)` Feasibility Kill Test (Rung `S2k`):** **KILLED EARLY FOR ALL STIFF/ORDER-ONE KERNELS ($s \ge 1$).**
   - At any fixed order-one coupling $\beta = 4y \in [2, 4]$ and exact-marginal $L_c = 4$ block with stiffness $s = 4\alpha y > 0$, reflection positivity (RP) and the direction-2 diamagnetic sum rule (`Theorem 1 (RP-KL)`) yield the exact two-sided enclosure
     $$-y \le Y_{\mathrm{out}}(q) - y \le \frac{s\,\bar{u}_c}{4 w(q)} - y, \qquad \bar{u}_c := \frac{2(s + 6\beta)}{2(s + 6\beta) + 3}, \qquad w(q) = 4\sin^2(q/2).$$
     At $y = 1$ ($\beta = 4$), $\alpha = 1/2$ ($s = 2$), the reached width is $> 0.806$ at $q = \pi/4$ and $+\infty$ as $q \to 0^+$.
   - `Theorem 2 (KL-WALL)` proves this divergence is structural, not an artifact of low loop order. Even if an oracle supplies exact values of the axial correlator $C(0), \dots, C(R)$ for any finite range $R \ge 0$, every finite-range RP + sum-rule dual has $\sup Y_{\mathrm{out}}(0^+) = +\infty$ and $\operatorname{width}_R(q) \ge \frac{s^2 \Delta S(R)}{4 w(q)} \to +\infty$ as $q \to 0^+$. In the Gaussian $L_c = 4$ benchmark at $y = 1$, exact hand bounds prove $\operatorname{width}_0(\pi/4) > 0.374$ ($\alpha = 1/2$) up to $> 0.681$ ($\alpha = 4$), far above the target threshold $0.13$ (and $\approx 0.179$–$0.329$ at $R = 1$, float `GUIDE`). Even with a spectral gap $r_* = e^{-m} < 1$, bounding $Y_{\mathrm{out}}(0^+)$ from finite-range RP duals requires first proving an integrated-exterior spectral gap (`(G-k)`) for $\mu_{V=I}$ at order-one $(\beta, s)$. Furthermore, even for a single local plaquette (no 3D spatial sum and no $1/w(q)$ pole), our exact SDP enclosure at $\beta = 2$ has width $0.668 > 5 \times 0.13$.
   - `Theorem 3 (U1-SW vs SU2-COMM)` explains the sharp group contrast: in 4D compact $U(1)$, a five-line measure-preserving shift yields $0 \le Y_{\mathrm{out}}^{U(1)}(q) \le \frac{y}{\cos^2(q/4)\cos^2(q/8)} \overline{\langle \cos\theta_p\rangle}_{V=I}^{(12)}$ with no spectral gap needed; in 4D and 5D $SU(2)$, exact non-coarse fine gauge invariance kills the $(2,3)/(2,4)$ cancellation cross-term identically on $63/64$ of all sites ($255/256$ in 5D), creating an $O(\beta/w(q))$ Proca blow-up.
   - **Soft-kernel edge loophole (proved void):** At the single endpoint $y = 1/2$ ($\beta = 2$), taking $\alpha = 19/100 > 3/20$ gives $s = 19/50 < 1/2$, where `SMALL-ALPHA` (row 1783) yields the exact rational enclosure $0 \le Y_{\mathrm{out}}(q) \le \frac{6859}{86400} < 0.08 < \frac{13}{32} = y - \frac{3}{32}$. This window is mathematically void for `(S-k)`: it fails at $y = 1$ ($\beta = 4$), holds for arbitrary gauge-invariant fine actions (even $\beta = \infty$), fails the 5D $SU(2)$ sign test ($Y_{\mathrm{out}}^{5D} \le 1/9 < 13/32$ at $s = 1/3$), and fails the $U(1)$ twin test.

2. **Target 2 — `(ORD-S)` of Row 1794 / Rung `SW-d` of `SU2.md`:** **COMPLETELY CLOSED (PROVED IN FIVE LINES).**
   - `Theorem 4 (ORD-S)` proves that on every even periodic rectangular torus $\Lambda = \prod_{\mu=1}^d (\mathbb{Z}/N_\mu \mathbb{Z})$ ($d \ge 2$, $N_\mu \ge 2$ even), with one plaquette orientation at coupling $b > 0$ and all other orientations at arbitrary $\beta_{\rho\sigma} \ge 0$, the lowered-orientation mean plaquette satisfies
     $$\mu_{\mu\nu}(b, \boldsymbol{\beta}) \ge \frac{2b - 1 + e^{-2b}}{8 b} = \frac{1}{4} - \frac{1 - e^{-2b}}{8 b}.$$
   - This exceeds $1/8$ strictly for every $b \ge 4/5$ ($\ge 0.125296$ at $b = 4/5$; $> 5/36 > 1/8$ for all $b \ge 1$; $\ge 0.188644$ at $b = 2$; $\ge 0.218760$ at $b = 4$; $\ge 0.234375$ at $b = 8$), closing Rung `SW-d` unconditionally across the entire window $\beta \in [2, 8]$ with $\tau_0 = \beta - 1 \in [1, 7]$ (or $\tau_0 = \beta - 4/5$).
   - Plugging into `Proposition CB-S` (row 1794 / check 1800 eq. (78)) yields the unconditional finite-torus staple-cancellation probability bounds $P_{4D,\beta}(C_x = 1) \le 0.7044$ ($\beta = 2$), $\le 0.1906$ ($\beta = 4$), and $\le 0.00703$ ($\beta = 8$) on every even rectangular torus.
   - **Sharpness:** The probability measure $\mu_* = \frac{3}{4}\delta_0 + \frac{1}{4}\delta_1$ obeys `TW2` and $\mathbb{E}[\chi_j] \ge 0$ for all spins $j \in \frac{1}{2}\mathbb{Z}_{\ge 0}$ with mean $1/4$, proving $1/4$ is the exact asymptotic ceiling of `TW2` plus all spin-$j$ Link-RP inequalities.
   - **Bonus — `Theorem 5 (ISO-SD)`:** For isotropic $d$-dimensional $SU(2)$ Wilson **without `TW2` and without `CUBE`**, a compact 12-variable, 8-block SDP built solely from two exact $N = 2$ Schwinger-Dyson equations (row 1708 Lemma 1 on $s=(p)$ and $s=(p,p)$) and elementary RP/Gram matrices certifies verbatim in exact rational arithmetic (denominator $10000$) that $\mu_{4D}(2) \in [\frac{719}{5003}, \frac{8123}{9999}] \subset [0.14371, 0.81239]$ in infinite volume (and $\ge \frac{20365}{157453} > 1/8$ on every finite even cube $N \ge 18$), as well as $\mu_{4D}(4) \ge \frac{1678}{10001}$, $\mu_{4D}(8) \ge \frac{1684}{10001}$, and $\mu_{5D}(4) \ge \frac{809}{6000}$.

| Theorem | Scope | Status & Label | 4D $U(1)$ Twin | 5D $SU(2)$ Reading |
|---|---|---|---|---|
| **Thm 1 (`RP-KL`)** | Exact Källén-Lehmann formula, $D(0) \ge 0$, reached enclosure for $Y_{\mathrm{out}}(q) - y$ | `PROVED` (hand; exact rationals) | Verbatim with exact $D_{U(1)}(0) = 0$ | Verbatim; same $1/w(q)$ width blow-up |
| **Thm 2 (`KL-WALL`)** | Finite-range RP + sum-rule duals give $\sup Y_{\mathrm{out}}(0^+) = +\infty$ and $\operatorname{width}_R(q) \ge \frac{s^2 \Delta S(R)}{4 w(q)}$ | `PROVED` (hand + exact closed-form Gaussian check) | Verbatim (RP duals also fail in $U(1)$; shift bypasses RP) | Verbatim (kills `(S-k)` in 5D too) |
| **Thm 3 (`U1-SW`/`SU2-COMM`)** | Abelian shift gives $Y_{\mathrm{out}}^{U(1)}(0^+) \le y\overline{\langle\cos\theta_p\rangle}$; non-Abelian gauge invariance forces $O(\beta/w(q))$ Proca blow-up | `PROVED` (hand) | Succeeds: $\le y\overline{\langle\cos\theta_p\rangle}$ (5D $U(1)$: $\le 4y\overline{\langle\cos\theta_p\rangle}$) | Same $O(\beta/w(q))$ blow-up ($255/256$ of sites) |
| **Soft-kernel edge** | $y = 1/2, \alpha = 19/100 \implies Y_{\mathrm{out}} \le \frac{6859}{86400} < \frac{13}{32}$ | `PROVED` void (from `CITED` `SMALL-ALPHA`) | Fails twin test at small $s$ | Fails 5D sign test ($Y^{5D} \le 1/9 < 13/32$) |
| **Thm 4 (`ORD-S`)** | Anisotropic $\mu_{\mu\nu}(b,\boldsymbol{\beta}) \ge \frac{2b - 1 + e^{-2b}}{8b} > 1/8$ for all $b \ge 4/5$, all even tori $N_\mu \ge 2$ | `PROVED` (hand, citing `TW-ANISO` from CA-II §8.7 / row 1734 / check 1800) | Doubled: $\ge \frac{2b-1+e^{-2b}}{4b} > 1/8$ for $b \ge 2/5$ | Identical formula; feeds 5D `CB-S` at $1/8$ |
| **Thm 5 (`ISO-SD`)** | Isotropic $\mu_{4D}(2) \ge \frac{719}{5003} > 1/8$ ($N \to \infty$) and $\ge \frac{20365}{157453} > 1/8$ ($N \ge 18$ even), no `TW2`/`CUBE` | `PROVED` (exact rational `LDL^T`, verbatim certificates) | Carries over (Griffiths II already gives $I_1/I_0$) | Certified at $\beta = 4$: $\mu_{5D}(4) \ge \frac{809}{6000} > 1/8$ |

---

## 2. Target 1 Setup: Exact-Marginal $L_c = 4$ Blocking with Integrated Exterior

Fix dimension $d \ge 4$ (primary case $d = 4$, 5D reading $d = 5$), block factor $L_c = 4$, even coarse torus side $M' \ge 4$, coarse torus $\Lambda' = (\mathbb{Z}/M'\mathbb{Z})^d$, and fine torus $\Lambda = (\mathbb{Z}/4M'\mathbb{Z})^d$. Identify $SU(2)$ with the unit quaternion sphere $S^3 \subset \mathbb{R}^4$: every $U \in SU(2)$ writes as $U = c(U) + \mathbf{v}(U)$ with $c(U) := \operatorname{Re} U = \frac{1}{2}\operatorname{Tr} U \in [-1, 1]$, $\mathbf{v}(U) := \operatorname{Im} U \in \mathbb{R}^3$, and $c(U)^2 + |\mathbf{v}(U)|^2 = 1$. Let $T := J_3 = i\sigma_3$ be a unit imaginary quaternion ($T^2 = -I_2$, $e^{t T} = \cos t \cdot I_2 + \sin t \cdot T$).

Take the bare Wilson action at coupling $\beta = 4y > 0$ (order-one target $\beta \in [2, 4]$, i.e., $y \in [1/2, 1]$):
$$\Phi_W(U) := \beta \sum_{p \in \mathcal{P}(\Lambda)} c(U_p) = 4y \sum_{p \in \mathcal{P}(\Lambda)} c(U_p).$$
For each coarse link $c = (z, \mu) \in E(\Lambda')$, let $W_c(U) := U_{(4z, \mu)} U_{(4z+e_\mu, \mu)} U_{(4z+2e_\mu, \mu)} U_{(4z+3e_\mu, \mu)} \in SU(2)$ be the ordered product of the four consecutive fine links along the straight coarse path of $c$. For kernel strength $\alpha > 0$, put stiffness $s := \kappa_H := 4\alpha y > 0$ and define the exact-marginal $L_c = 4$ kernel (row 1741 §5.1, row 1783 §2):
$$k_{\alpha, y}^{(4)}(V \mid U) := \prod_{c \in E(\Lambda')} \frac{\exp\!\big(s\, c(V_c^* W_c(U))\big)}{z(s)}, \qquad z(s) := \int_{SU(2)} e^{s c(V)}\, dV = \frac{2 I_1(s)}{s}.$$
The blocked action is $\Phi'_W(V) := \log \int_{SU(2)^{E(\Lambda)}} \exp\!\big(\Phi_W(U) + s \sum_c c(V_c^* W_c(U))\big)\, dU$ (up to an additive constant). Evaluating at the flat coarse identity $V \equiv I_2$ defines the **exterior-integrated fluctuation probability measure**:
$$d\mu_{V=I}(U) := \frac{1}{Z_{V=I}} \exp\!\left(\beta \sum_{p \in \mathcal{P}(\Lambda)} c(U_p) + s \sum_{c \in E(\Lambda')} c(W_c(U))\right) dU. \tag{2.1}$$

**Exterior integration versus frozen-exterior wells.** Every link $U_e$ ($e \in E(\Lambda)$) is integrated in $\mu_{V=I}$. No fine link is frozen. Frozen-exterior obstructions (`WELL`, row 1753; `CHIMNEY-WELL`, row 1783) show that conditional laws on sub-blocks with worst-case frozen boundaries admit strict non-global local maxima with barriers $\propto \beta$, defeating sup-over-exterior block gaps. Because $\mu_{V=I}$ integrates the full fine field on $\Lambda$, any valid enclosure of $Y_{\mathrm{out}}(q)$ must hold for $\mu_{V=I}$ directly without freezing any exterior subset.

**Exact head-coupling formula (`CITED`: `Lemma H` of row 1741 §5.3 eq. (H1); row 1754 eq. (1)–(2); row 1783 eq. (5.3)).** Perturb the coarse direction-2 links by $V_{(z,2)}(t) = e^{t \phi_z T}$ (all other coarse links fixed at $I_2$). Let $u_c(U) := c(W_c(U))$ and $\xi_c(U) := \langle T, \operatorname{Im} W_c(U) \rangle \in [-1, 1]$. Differentiating $\Phi'_W(V(t))$ twice at $t = 0$ gives the coarse Hessian
$$H_{(0,2), (z,2)} := -\frac{\partial^2 \Phi'_W}{\partial \phi_0 \partial \phi_z}\Big|_{\phi=0} = s\,\langle u_c \rangle_{V=I}\, \delta_{z, 0} - s^2 \operatorname{Cov}_{V=I}\big(\xi_{(0,2)},\, \xi_{(z,2)}\big).$$
Global conjugation $U_e \mapsto J_1 U_e J_1^{-1}$ leaves $\Phi_W$, $c(W_c)$, and $dU$ invariant while sending $T = J_3 \mapsto -J_3$, so $\mathbb{E}_{V=I}[\xi_c] = 0$ identically and $\operatorname{Cov}_{V=I}(\xi_{(0,2)}, \xi_{(z,2)}) = \mathbb{E}_{V=I}[\xi_{(0,2)} \xi_{(z,2)}]$. Define the slice-summed axial correlator, Fourier symbol, and blocked head coupling for nonzero axial momentum $q = \frac{2\pi m}{M'}$ ($m \in \{1, \dots, M'-1\}$), with $w(q) := 4\sin^2(q/2)$:
$$C(z_1) := \sum_{z_\perp \in (\mathbb{Z}/M'\mathbb{Z})^{d-1}} \mathbb{E}_{V=I}\big[\xi_{(0,2)}\, \xi_{((z_1, z_\perp), 2)}\big], \qquad D(q) := s\langle u_c \rangle_{V=I} - s^2 \sum_{z_1=0}^{M'-1} \cos(q z_1)\, C(z_1), \tag{2.2}$$
$$Y_{\mathrm{out}}(q) := \frac{D(q) - D(0)}{4 w(q)} = \frac{s^2}{4 w(q)} \sum_{z_1 = 0}^{M'-1} \big(1 - \cos(q z_1)\big)\, C(z_1). \tag{2.3}$$
The `(S-k)` target (row 1751 §3.5, row 1781 §6, row 1787 prompt) asks for a two-sided enclosure of $Y_{\mathrm{out}}(q) - y$ at small $q$ narrow enough to resolve the one-loop running (target width $< 0.13$, and decrement test $Y_{\mathrm{out}}(0^+) \le y - 3/32$).

---

## 3. Theorem 1 (`RP-KL`): Exact Spectral Representation, Diamagnetic Sum Rule, and Reached Enclosure

**Theorem 1 (`RP-KL`, `PROVED` by hand; rational bounds verified in `python3 -I`).** *Fix $d \ge 4$, $L_c = 4$, $\beta = 4y > 0$, $s = 4\alpha y > 0$, and an even coarse side $M' \ge 4$. Under the exterior-integrated measure $\mu_{V=I}$ (2.1):*
1. *(Direction-1 reflection positivity)* *The one-coarse-step transfer operator $\mathbb{T}_1$ along direction $1$ is self-adjoint and positive semidefinite ($\mathbb{T}_1 \succeq 0$). Consequently, $C(z_1) = \sum_{a,b} w_{ab} \lambda_a^{z_1} \lambda_b^{M'-z_1}$ with $\lambda_a \ge 0$ and $w_{ab} = w_{ba} \ge 0$, so $C(0) \ge C(1) \ge \dots \ge C(M'/2) \ge 0$, and $Y_{\mathrm{out}}(q) \ge 0$ for every $q \ne 0$. In any subsequential infinite-volume limit $M' \to \infty$, there exists a finite positive Borel measure $\rho$ on $[0, 1]$ such that $C(z_1) = \int_{[0,1]} r^{|z_1|}\, d\rho(r)$ for every $z_1 \in \mathbb{Z}$.*
2. *(Direction-2 diamagnetic sum rule)* *The zero-momentum Hessian satisfies $D(0) \ge 0$ on every finite even torus $M' \ge 4$. Equivalently,*
   $$S_0 := \sum_{z_1 = 0}^{M'-1} C(z_1) \le \frac{\langle u_c \rangle_{V=I}}{s} \le \frac{1}{s}, \tag{3.1}$$
   *and in every subsequential infinite-volume limit, $\rho(\{1\}) = 0$ and $\int_{[0, 1)} \frac{1+r}{1-r}\, d\rho(r) \le \frac{\langle u_c \rangle_{V=I}}{s}$.*
3. *(Exact Källén-Lehmann formula)* *In any infinite-volume limit,*
   $$Y_{\mathrm{out}}(q) = \frac{s^2}{4} \int_{[0, 1)} \frac{r(1+r)}{(1-r)\big((1-r)^2 + r w(q)\big)}\, d\rho(r), \qquad Y_{\mathrm{out}}(0^+) = \frac{s^2}{4} \int_{[0, 1)} \frac{r(1+r)}{(1-r)^3}\, d\rho(r). \tag{3.2}$$
4. *(Exact 1-link SD bound on $\langle u_c \rangle_{V=I}$ and reached two-sided enclosure)* *On every finite even torus $M' \ge 4$, with $R_{\max} := s + 2(d-1)\beta$ ($= s + 6\beta$ in 4D),*
   $$\langle u_c \rangle_{V=I} < \bar{u}_c := \frac{2 R_{\max}}{2 R_{\max} + 3} < 1, \tag{3.3}$$
   *and for every nonzero axial momentum $q = \frac{2\pi m}{M'}$,*
   $$-y \;\le\; Y_{\mathrm{out}}(q) - y \;\le\; \frac{s\, \bar{u}_c}{4 w(q)} - y. \tag{3.4}$$

*Proof.*
**(1) Direction-1 RP.** Consider the coarse site cut planes $P_0 = \{x_1 = 0\}$ and $P_{M'/2} = \{x_1 = 2M'\}$, and the mid-block fine site cut planes $Q_k = \{x_1 = 4k + 2\}$. No fine plaquette crosses any site plane $P_0, P_{M'/2}, Q_k$. Across $P_0 \cup P_{M'/2}$, no coarse path $W_c$ crosses either cut. Across a mid-block cut $Q_k = \{x_1 = 4k + 2\}$, the only crossing terms are the direction-1 coarse paths $W_c = A_{c,-} A_{c,+}$, where $A_{c,-} = U_{(4k,1)} U_{(4k+1,1)}$ lies in $\{x_1 \le 4k+2\}$ and $A_{c,+} = U_{(4k+2,1)} U_{(4k+3,1)}$ lies in $\{x_1 \ge 4k+2\}$. Under geometric reflection $\Theta_1$ across $Q_k$, $A_{c,-}$ reflects to $A_{c,+}^\dagger = A_{c,+}^{-1}$, so $c(W_c) = \langle A_{c,+}, \Theta_1(A_{c,+}) \rangle_{\mathbb{R}^4}$ with $s > 0$. Expanding $\exp(s \sum_c \langle A_{c,+}, \Theta_1(A_{c,+})\rangle)$ in positive power series shows that the half-block transfer kernel from $x_1 = 4k$ to $x_1 = 4k + 2$ factors the one-coarse-step transfer operator as $\mathbb{T}_1 = K_1^* K_1 \succeq 0$. Because $\mathbb{T}_1$ is self-adjoint, positive semidefinite, and trace-class on compact $SU(2)^{E_{\mathrm{slice}}}$, let $\mathbb{T}_1 = \sum_a \lambda_a |\psi_a\rangle\langle\psi_a|$ ($\lambda_a \ge 0$). The observable $O(z_1) := \sum_{z_\perp} \xi_{((z_1, z_\perp), 2)}$ is real-valued and lives entirely inside the coarse slice $x_1 = 4 z_1$ (no link leaves $x_1 = 4 z_1$), so its operator $\mathcal{O}$ is self-adjoint on the slice Hilbert space. Thus
$$C(z_1) = \frac{1}{(M')^{d-1} Z_{V=I}} \operatorname{Tr}\big(\mathcal{O}\, \mathbb{T}_1^{z_1}\, \mathcal{O}\, \mathbb{T}_1^{M'-z_1}\big) = \sum_{a, b} w_{ab}\, \lambda_a^{z_1} \lambda_b^{M' - z_1}, \qquad w_{ab} := \frac{|\langle \psi_a | \mathcal{O} | \psi_b \rangle|^2}{(M')^{d-1} Z_{V=I}} = w_{ba} \ge 0.$$
Every pair $(a, b)$ contributes $w_{ab}(\lambda_a^{z_1} \lambda_b^{M'-z_1} + \lambda_b^{z_1}\lambda_a^{M'-z_1}) \ge 0$, which is nonincreasing for $0 \le z_1 \le M'/2$ because for $0 \le z_1 \le M'/2 - 1$ and $x, y \ge 0$, $(x^{z_1} y^{M'-z_1} + y^{z_1} x^{M'-z_1}) - (x^{z_1+1} y^{M'-z_1-1} + y^{z_1+1} x^{M'-z_1-1}) = (xy)^{z_1}(x - y)(x^{M'-2z_1-1} - y^{M'-2z_1-1}) \ge 0$. Hence $C(0) \ge C(1) \ge \dots \ge C(M'/2) \ge 0$, and $Y_{\mathrm{out}}(q) \ge 0$ immediately from (2.3). Passing to any subsequential limit $M' \to \infty$, the Hankel matrices $(C(a+b))_{a,b \ge 0}$ and $(C(a+b+1))_{a,b \ge 0}$ are PSD (by site-RP across $P_0$ and mid-block RP across $Q_0$) with $C(z_1)$ bounded and nonincreasing, so Hamburger/Hausdorff's theorem yields $C(z_1) = \int_{[0, 1]} r^{|z_1|}\, d\rho(r)$ for a finite Borel measure $\rho \ge 0$ on $[0, 1]$.

**(2) Direction-2 diamagnetic sum rule ($D(0) \ge 0$).** Consider the uniform coarse twist $V_{(z,2)}(t) = e^{t T}$ on every direction-2 coarse link (all other coarse links fixed at $I_2$), with partition function $Z(t) := \int \exp\!\big(\Phi_W(U) + s \sum_{c \in E_2} c(e^{-tT} W_c) + s \sum_{c \notin E_2} c(W_c)\big)\, dU$. By definition,
$$D(0) = -\frac{1}{|\Lambda'|} \frac{d^2}{dt^2}\Big|_{t=0} \log Z(t).$$
Slice $\Lambda$ along direction $2$ at coarse site planes $x_2 = 4k$ and mid-block planes $x_2 = 4k + 2$. No fine plaquette crosses $x_2 = 4k + 2$. Each crossing direction-2 coarse path writes as $W_c = A_{c,-} A_{c,+}$, and cyclicity of the trace writes the twisted term as $c(e^{-tT} A_{c,-} A_{c,+}) = c(A_{c,+} e^{-tT} A_{c,-})$. Expand the factor $e^{s c(A_+ e^{-tT} A_-)}$ in $SU(2)$ irreducible characters:
$$e^{s c(g)} = \sum_{j \in \frac{1}{2}\mathbb{Z}_{\ge 0}} (2j+1) a_j(s)\, \chi_j(g), \qquad a_j(s) := \frac{2 I_{2j+1}(s)}{s} > 0 \quad (s > 0).$$
In the diagonal eigenbasis of $T = J_3$ for the spin-$j$ representation $D^{(j)}$, $D^{(j)}(e^{-tT})_{mn} = \delta_{mn} e^{-2 i m t}$ ($m \in \{-j, \dots, j\}$), so
$$e^{s c(A_+ e^{-tT} A_-)} = \sum_{j} \sum_{m, n = -j}^j (2j+1) a_j(s)\, e^{-2 i m t}\, D^{(j)}_{mn}(A_+) \overline{D^{(j)}_{mn}(\Theta_2(A_+))}.$$
Taking the product over all coarse links crossing $x_2 = 4k + 2$ yields the exact transfer-matrix factorization
$$\mathbb{T}_2(t) = K_2^*\, \mathcal{U}(t)\, K_2,$$
where $K_2$ is the $t$-independent Hilbert-Schmidt half-block operator and $\mathcal{U}(t)$ is a diagonal **unitary** operator (eigenvalues $e^{-2 i M t}$). Since $Z(t) = \operatorname{Tr}(\mathbb{T}_2(t)^{M'}) = \operatorname{Tr}((\mathcal{U}(t) K_2 K_2^*)^{M'})$, let $B := K_2 K_2^* \succeq 0$ (trace-class). By Weyl's inequality for eigenvalues and singular values of compact operators (`CITED`, standard; Simon, *Trace Ideals and Their Applications*, 2005, theorem number `UNVERIFIED`), $|\operatorname{Tr}((\mathcal{U}(t) B)^{M'})| \le \sum_k |\lambda_k(\mathcal{U}(t) B)|^{M'} \le \sum_k s_k(\mathcal{U}(t) B)^{M'} = \sum_k s_k(B)^{M'} = \operatorname{Tr}(B^{M'})$ since $\mathcal{U}(t)$ is unitary:
$$|Z(t)| = \big|\operatorname{Tr}((\mathcal{U}(t) B)^{M'})\big| \le \operatorname{Tr}(B^{M'}) = Z(0) \qquad \forall t \in \mathbb{R}.$$
Since $Z(t) > 0$ is smooth and attains its global maximum at $t = 0$, $\log Z(t) \le \log Z(0)$ for all $t$, forcing $D(0) = -\frac{1}{|\Lambda'|} \frac{d^2}{dt^2}|_{t=0} \log Z(t) \ge 0$. From (2.2), $D(0) = s\langle u_c \rangle_{V=I} - s^2 S_0 \ge 0$, proving (3.1). For any finite $M_0$, $\sum_{|z_1| \le M_0} C(z_1) \le S_0 \le \langle u_c \rangle_{V=I}/s$, so Fatou's lemma in any limit $M' \to \infty$ gives $\int_{[0, 1]} \sum_{z_1 \in \mathbb{Z}} r^{|z_1|}\, d\rho(r) \le \langle u_c \rangle_{V=I}/s < \infty$. Because $\sum_{z_1 \in \mathbb{Z}} 1^{|z_1|} = +\infty$, $\rho(\{1\}) = 0$, and $\sum_{z_1 \in \mathbb{Z}} r^{|z_1|} = \frac{1+r}{1-r}$ on $[0, 1)$.

**(3) Exact Källén-Lehmann formula.** Substituting $C(z_1) = \int_{[0, 1)} r^{|z_1|}\, d\rho(r)$ into (2.3) (justified by Fubini-Tonelli since $(1 - \cos(q z_1)) r^{|z_1|} \ge 0$) and evaluating the elementary geometric series
$$\sum_{z_1 = -\infty}^{\infty} \big(1 - \cos(q z_1)\big) r^{|z_1|} = \frac{1+r}{1-r} - \frac{1-r^2}{1 - 2r\cos q + r^2} = \frac{r(1+r)\, w(q)}{(1-r)\big((1-r)^2 + r w(q)\big)}$$
gives (3.2) for $q \ne 0$; monotone convergence as $q \to 0^+$ yields $Y_{\mathrm{out}}(0^+)$.

**(4) Exact 1-link SD upper bound and reached enclosure.** Fix a coarse link $c$ and its first fine link $e_1$. Conditioning on all other fine links in $\mu_{V=I}$, the density of $U_{e_1} \in S^3$ is proportional to $\exp(\langle F_{e_1}, U_{e_1} \rangle)$, where $F_{e_1} = s\, \widetilde{W}_c + \beta \sum_{p \ni e_1} \widetilde{S}_p \in \mathbb{R}^4$ sums one coarse-path staple of norm $s$ and $2(d-1)$ fine plaquette staples of norm $\beta$ each. Thus $|F_{e_1}| \le R_{\max} := s + 2(d-1)\beta$. Let $r := |F_{e_1}| \ge 0$ and write $\cos\theta := \langle F_{e_1}/r, U_{e_1} \rangle$. The conditional expectation of $c(W_c) = \langle \widetilde{W}_c, U_{e_1} \rangle$ is bounded by $\mathbb{E}[\cos\theta \mid r] =: m(r)$ (by alignment of the unit vector $\widetilde{W}_c$ with $F_{e_1}/r$). Integrating by parts on $S^3$ (1-link Schwinger-Dyson: $\int_0^\pi \frac{d}{d\theta}(\sin^3\theta\, e^{r\cos\theta})\, d\theta = 0$) gives $3 m(r) = r(1 - \mathbb{E}[\cos^2\theta \mid r]) < r(1 - m(r)^2)$ (strict because $\operatorname{Var}(\cos\theta \mid r) > 0$). Thus $r m(r)^2 + 3 m(r) - r < 0$. At $m_* := \frac{2r}{2r+3}$,
$$r m_*^2 + 3 m_* - r = \frac{4 r^3 + 6r(2r+3) - r(4r^2 + 12r + 9)}{(2r+3)^2} = \frac{9r}{(2r+3)^2} \ge 0,$$
so $m(r) < \frac{2r}{2r+3} \le \frac{2 R_{\max}}{2 R_{\max} + 3} = \bar{u}_c$ for all $r \in [0, R_{\max}]$ (strict for $r > 0$, and $m(0) = 0 < \bar{u}_c$ since $R_{\max} > 0$). Averaging over all other links proves (3.3). Finally, translation invariance on $\Lambda'$ yields $\sum_{z_1=0}^{M'-1} \cos(q z_1) C(z_1) = \frac{1}{|\Lambda'|} \mathbb{E}_{V=I}\!\left[\big|\sum_{z \in \Lambda'} e^{i q z_1} \xi_{(z, 2)}\big|^2\right] \ge 0$. Therefore,
$$0 \le Y_{\mathrm{out}}(q) = \frac{s^2}{4 w(q)}\left(S_0 - \sum_{z_1=0}^{M'-1} \cos(q z_1) C(z_1)\right) \le \frac{s^2 S_0}{4 w(q)} \le \frac{s \langle u_c \rangle_{V=I}}{4 w(q)} < \frac{s\, \bar{u}_c}{4 w(q)}.$$
Subtracting $y$ proves (3.4). $\square$

**Exact rational values of the reached enclosure (3.4) (verified in `python3 -I`, `fractions.Fraction`).** Using $w(\pi/4) = 2 - \sqrt{2} \in (0.585786, 0.585787)$:
- At $\beta = 2, y = 1/2, \alpha = 1/2$ ($s = 1$): $R_{\max} = 13$, $\bar{u}_c = \frac{26}{29} \approx 0.89655$, width at $q = \pi/4$ is $\frac{26}{116\, w(\pi/4)} \approx 0.3826 > 0.13$, and $+\infty$ as $q \to 0^+$.
- At $\beta = 4, y = 1, \alpha = 1/2$ ($s = 2$): $R_{\max} = 26$, $\bar{u}_c = \frac{52}{55} \approx 0.94545$, width at $q = \pi/4$ is $\frac{52}{110\, w(\pi/4)} \approx 0.8070 > 0.13$, and $+\infty$ as $q \to 0^+$.
- At $\beta = 4, y = 1, \alpha = 1$ ($s = 4$): $R_{\max} = 28$, $\bar{u}_c = \frac{56}{59} \approx 0.94915$, width at $q = \pi/4$ is $\frac{56}{59\, w(\pi/4)} \approx 1.6203 > 0.13$, and $+\infty$ as $q \to 0^+$.

**4D $U(1)$ twin (`PROVED`).** Theorem 1 holds verbatim for 4D compact $U(1)$ with $c(U) = \cos\theta$, $\xi_c = \sin W_c$, and exact $D_{U(1)}(0) = 0$ on every finite torus (by the uniform shift $\theta_{(x,2)} \mapsto \theta_{(x,2)} + t/4$, which leaves every fine plaquette invariant and shifts every $W_{(z,2)}$ by $t$). In part (4), 1-link integration by parts on $S^1$ gives $m_{U(1)}(r) = I_1(r)/I_0(r) < \frac{2r}{2r+1}$, so $\bar{u}_c^{U(1)} = \frac{2 R_{\max}}{2 R_{\max} + 1}$.

**5D $SU(2)$ reading (`PROVED`).** Theorem 1 holds verbatim in $d = 5$ with $R_{\max} = s + 8\beta$ and identical width blow-up $\frac{s \bar{u}_c}{4 w(q)} \to +\infty$ as $q \to 0^+$.

---

## 4. Theorem 2 (`KL-WALL`): Why Finite-Range Positivity Duals Kill `(S-k)` Early

Adding higher-order Schwinger-Dyson identities and finite-range RP/SOS matrices can tighten bounds on $C(0), C(1), \dots, C(R)$ up to any finite range $R$ and tighten $\langle u_c \rangle_{V=I}$ in the sum rule (3.1). Theorem 2 proves that **no finite range $R$ can produce a finite upper bound on $Y_{\mathrm{out}}(0^+)$**—or beat the width threshold $0.13$ at small $q$—without first supplying an exterior-integrated spectral gap (`(G-k)`).

**Theorem 2 (`KL-WALL`, `PROVED` by hand; exact Gaussian rational bounds verified in `python3 -I`).** *Fix any $s > 0$, any finite integer range $R \ge 0$, any exact moment vector $(C_0, \dots, C_R)$ in the interior of the Stieltjes-Hausdorff moment cone on $[0, 1)$, and any sum-rule upper bound $\bar{S} \ge S_0$. Let $\mathcal{M}_R$ be the feasible set of all finite positive Borel measures $\rho$ on $[0, 1)$ matching $\int r^k d\rho(r) = C_k$ ($0 \le k \le R$) and $\int \frac{1+r}{1-r}\, d\rho(r) \le \bar{S}$. Put $S_{\min}(R) := \inf_{\rho \in \mathcal{M}_R} \int \frac{1+r}{1-r}\, d\rho(r)$ and assume strict slack $\Delta S(R) := \bar{S} - S_{\min}(R) > 0$. Then:*
1. *(Infinite-volume divergence at $q \to 0^+$)* *$\sup_{\rho \in \mathcal{M}_R} Y_{\mathrm{out}}(0^+)[\rho] = +\infty$.*
2. *(Quantitative width floor at every nonzero momentum $q \in (0, \pi]$)*
   $$\operatorname{width}_R(q) := \sup_{\rho \in \mathcal{M}_R} Y_{\mathrm{out}}(q)[\rho] - \inf_{\rho \in \mathcal{M}_R} Y_{\mathrm{out}}(q)[\rho] \;\ge\; \frac{s^2\, \Delta S(R)}{4 w(q)} \;\xrightarrow{q \to 0^+}\; +\infty. \tag{4.1}$$
3. *(Finite-torus version)* *On every finite even torus $M' \ge 4$ with exact $C(0), \dots, C(R)$ ($R < M'/2$) and sum-rule slack $\Delta S(R) > 0$, adding the constant mode $C_{\mathrm{const}}(z_1) \equiv \frac{\Delta S(R)}{M'}$ (which satisfies $\mathbb{T}_1$-RP with $\lambda = 1$) gives at the fundamental momentum $q_1 = 2\pi/M'$:*
   $$\operatorname{width}_{R, M'}(q_1) \;\ge\; \frac{s^2\, \Delta S(R)}{16 \sin^2(\pi/M')} \;\sim\; \frac{s^2\, \Delta S(R)\, (M')^2}{16 \pi^2} \;\xrightarrow{M' \to \infty}\; +\infty.$$
4. *(Spectral-gap prerequisite)* *If one adds an a priori spectral gap $\operatorname{supp}(\rho) \subseteq [0, r_*]$ with $r_* = e^{-m} < 1$, then at $q \to 0^+$:*
   $$\operatorname{width}_{R, r_*}(0^+) \;\ge\; \frac{s^2\, \Delta S(R)}{4} \cdot \frac{r_*}{(1 - r_*)^2}. \tag{4.2}$$
   *Thus achieving $\operatorname{width}(0^+) < 0.13$ requires an explicit, certified, exterior-integrated spectral gap $m > 0$ for $\mu_{V=I}$ at order-one $(\beta, s)$.*
5. *(Exact closed-form Gaussian $L_c = 4$ benchmark width wall)* *In the 4D Gaussian $L_c = 4$ model at $y = 1$ ($\beta = 4$) and any $\alpha > 0$, using the proved `Proposition L4-TREE` bound $G^{(4)}(q) \le \frac{1}{w(q)} + \frac{5}{4}$ (row 1783 §7, checked row 1786 Item 5), putting $A := \alpha^{-1} + \frac{5}{4}$:*
   $$s^2 \Delta S_{\mathrm{Gauss}}(0) = \frac{1}{2\pi} \int_{-\pi}^{\pi} D_{\mathrm{Gauss}}(q)\, dq \;\ge\; \frac{16}{\sqrt{1 + 4A}\big(1 + \sqrt{1 + 4A}\big)}, \tag{4.3}$$
   *which yields the hand-verifiable exact rational lower bounds on $\operatorname{width}_0(\pi/4)$:*

   | $\alpha$ | $s = 4\alpha y$ | $1 + 4A$ | Hand lower bound on $s^2\Delta S(0)$ | Exact lower bound on $\Delta S(0)$ | Hand $\operatorname{width}_0(\pi/4)$ LB | Exact $\operatorname{width}_0(\pi/4)$ LB | Float `GUIDE` $\operatorname{width}_1(\pi/4)$ LB ($R=1$, fine dist $4$) |
   |---|---|---|---|---|---|---|---|
   | $1/2$ | $2$ | $14$ | $> \frac{256}{285} > 0.898$ | $> 0.225458$ | $> \frac{64}{171} > 0.374$ | $> 0.38488$ | $\approx 0.179$ |
   | $1$ | $4$ | $10$ | $> \frac{25}{21} > 1.190$ | $> 0.075974$ | $> \frac{125}{252} > 0.496$ | $> 0.51878$ | $\approx 0.239$ |
   | $2$ | $8$ | $8$ | $> \frac{576}{391} > 1.473$ | $> 0.023087$ | $> \frac{240}{391} > 0.613$ | $> 0.63060$ | $\approx 0.292$ |
   | $4$ | $16$ | $7$ | $> \frac{18}{11} > 1.636$ | $> 0.006479$ | $> \frac{15}{22} > 0.681$ | $> 0.70792$ | $\approx 0.329$ |

   *Every value at $R = 0$ (and float `GUIDE` at $R = 1$, which already spans fine separation $4$ and Wilson loops of length $\ge 16$) exceeds the target width $0.13$ even at $q = \pi/4$, and diverges to $+\infty$ at $q \to 0^+$.*

*Proof.*
**(1)–(2) Near-unit Dirac spike perturbation.** Choose $\rho_0 \in \mathcal{M}_R$ with $\int \frac{1+r}{1-r}\, d\rho_0(r) < S_{\min}(R) + \delta$ for arbitrary $\delta \in (0, \Delta S(R))$, and put $c := \Delta S(R) - \delta > 0$. Because $(C_0, \dots, C_R)$ lies in the interior of the $R$-moment cone, the linear moment map $\mu \mapsto (\int r^k d\mu)_{k=0}^R$ restricted to smooth positive densities supported on $[0, 1/2]$ covers an open ball around $(C_0, \dots, C_R)$ in $\mathbb{R}^{R+1}$. For any small $\eta \in (0, 1/4)$, attach the Dirac mass $\nu_\eta := \frac{c\,\eta}{2} \delta_{1 - \eta}$. Its $k$-th moment is $O(\eta)$ for every $0 \le k \le R$, while its sum-rule weight is
$$\int \frac{1+r}{1-r}\, d\nu_\eta(r) = \frac{c\,\eta}{2} \cdot \frac{2 - \eta}{\eta} = c\left(1 - \frac{\eta}{2}\right) < c.$$
For $\eta$ sufficiently small, there exists a positive measure $\tilde\rho_\eta$ supported on $[0, 1/2]$ with $\|\tilde\rho_\eta - \rho_0\|_{\mathrm{TV}} = O(\eta)$ such that $\rho_\eta := \tilde\rho_\eta + \nu_\eta$ matches all $R + 1$ moments $C_0, \dots, C_R$ exactly and satisfies
$$\int \frac{1+r}{1-r}\, d\rho_\eta(r) = \int \frac{1+r}{1-r}\, d\rho_0(r) + c\left(1 - \frac{\eta}{2}\right) + O(\eta) \le \bar{S}$$
for all small $\eta > 0$. Thus $\rho_\eta \in \mathcal{M}_R$. Evaluate the contribution of $\nu_\eta$ to $Y_{\mathrm{out}}(q)$ via (3.2):
$$Y_{\mathrm{out}}(q)[\nu_\eta] = \frac{s^2}{4} \cdot \frac{c\,\eta}{2} \cdot \frac{(1-\eta)(2-\eta)}{\eta\big(\eta^2 + (1-\eta)w(q)\big)} = \frac{s^2 c}{8} \cdot \frac{(1-\eta)(2-\eta)}{\eta^2 + (1-\eta)w(q)}.$$
At $q = 0^+$ ($w(0) = 0$), this equals $\frac{s^2 c}{4 \eta^2}(1 + O(\eta)) \to +\infty$ as $\eta \downarrow 0$, proving (1). At fixed $q \in (0, \pi]$, letting $\eta \downarrow 0$ gives $Y_{\mathrm{out}}(q)[\rho_\eta] - Y_{\mathrm{out}}(q)[\rho_0] \to \frac{s^2 c}{4 w(q)}$. Letting $\delta \downarrow 0$ ($c \uparrow \Delta S(R)$) proves (4.1).

**(3) Finite-torus perturbation.** On $(\mathbb{Z}/M'\mathbb{Z})$, modifying $C(z_1) \mapsto (1 - O(1/M')) C(z_1) + \frac{c}{M'}$ (matching $C(0), \dots, C(R)$ by a small interior adjustment on eigenvalues bounded away from $1$) increases $S_0$ by $c$ and increases $Y_{\mathrm{out}}(q_1)$ by $\frac{s^2}{4 w(q_1)} \sum_{z_1=0}^{M'-1} (1 - \cos(q_1 z_1)) \frac{c}{M'} = \frac{s^2 c}{4 w(q_1)} = \frac{s^2 c}{16 \sin^2(\pi/M')}$.

**(4) Spectral-gap floor.** Repeat (1)–(2) placing the spike at $r = r_*$ with mass $\frac{c(1 - r_*)}{1 + r_*}$ (matching $C_0, \dots, C_R$ by subtracting $O(1 - r_*)$ from the interior when $r_*$ is close to $1$, or directly bounding the upper envelope against the optimal mass at $r_*$): its sum-rule weight is $c$, and its contribution to $Y_{\mathrm{out}}(0^+)$ is $\frac{s^2}{4} \cdot \frac{c(1-r_*)}{1+r_*} \cdot \frac{r_*(1+r_*)}{(1-r_*)^3} = \frac{s^2 c}{4} \cdot \frac{r_*}{(1-r_*)^2}$, giving (4.2).

**(5) Exact closed-form Gaussian $L_c = 4$ lower bound.** In the Gaussian $L_c = 4$ model (row 1754 eq. (5), row 1783 §7), $D_{\mathrm{Gauss}}(0) = 0$ and $D_{\mathrm{Gauss}}(q) = \frac{4y}{\alpha^{-1} + G^{(4)}(q)}$. Because $s^2 \widehat{C}_{\mathrm{Gauss}}(q) = s\langle u_c \rangle - D_{\mathrm{Gauss}}(q)$ and $s^2 S_0 = s\langle u_c \rangle$, the $R = 0$ slack is exactly
$$s^2 \Delta S_{\mathrm{Gauss}}(0) = s^2\big(S_0 - C_{\mathrm{Gauss}}(0)\big) = \frac{1}{2\pi} \int_{-\pi}^{\pi} D_{\mathrm{Gauss}}(q)\, dq.$$
By `Proposition L4-TREE` (row 1783 §7, checked row 1786 Item 5), $G^{(4)}(q) \le \frac{1}{w(q)} + \frac{5}{4}$ for every $q \in (0, \pi]$. Putting $A := \alpha^{-1} + \frac{5}{4}$ and $y = 1$ gives $D_{\mathrm{Gauss}}(q) \ge \frac{4 w(q)}{1 + A w(q)}$. Writing $w(q) = 2(1 - \cos q)$ and evaluating the exact Poisson integral $\frac{1}{2\pi}\int_{-\pi}^{\pi} \frac{dq}{a - b\cos q} = \frac{1}{\sqrt{a^2 - b^2}}$ ($a = 1 + 2A$, $b = 2A$, $a^2 - b^2 = 1 + 4A$) gives
$$\frac{1}{2\pi}\int_{-\pi}^{\pi} \frac{4 w(q)}{1 + A w(q)}\, dq = \frac{4}{A}\left(1 - \frac{1}{\sqrt{1 + 4A}}\right) = \frac{16}{\sqrt{1 + 4A}\big(1 + \sqrt{1 + 4A}\big)},$$
proving (4.3). Using the elementary rational squares $14 < (15/4)^2$, $10 < (16/5)^2$, $8 < (17/6)^2$, $7 < (8/3)^2$ and $w(\pi/4) = 2 - \sqrt{2} < 2 - 7/5 = 3/5$ gives the four hand-verified fractions in the table ($\frac{64}{171}, \frac{125}{252}, \frac{240}{391}, \frac{15}{22}$); exact rational `math.isqrt` brackets yield the 5-digit exact lower bounds. $\square$

### 4.1 Two Additional Obstructions That Reinforce the Kill of `(S-k)`

1. **Infinite 3D spatial sum inside $C(0)$ (`ARGUED`).** Even the single number $C(0) = \sum_{z_\perp \in (\mathbb{Z}/M'\mathbb{Z})^3} \mathbb{E}_{V=I}[\xi_{(0,2)} \xi_{((0,z_\perp), 2)}]$ is an infinite 3D sum of 8-link correlators at arbitrary spatial separation $z_\perp$. Finite-range loop equations do not contain a 3D infinite sum at all; bounding $C(0)$ from above already requires spatial clustering (another form of `(G-k)`).
2. **Local plaquette width wall (`PROVED` via Theorem 5 below).** Even for a single local $1 \times 1$ plaquette $u = \mathbb{E}[c(U_p)]$—with zero spatial sum, zero $L_c = 4$ blocking, and zero $1/w(q)$ pole—our exact rational SDP (Theorem 5) at $\beta = 2$ yields width $0.8124 - 0.1437 = 0.6687$ (and an 88-variable length-$\le 10$ pure SD+RP relaxation explored in scratch Python had width $0.619$ at $\beta = 2$ and $0.706$ at $\beta = 4$, `GUIDE`), over $4.7\times$ wider than the $0.13$ target.

### 4.2 Audit of the Soft-Kernel Edge Loophole (`PROVED` Void)

`Theorem SMALL-ALPHA` (row 1783 §5, checked row 1786 Item 3 with `Corollary V1` of `gap-vmf-lip.md` L209–220) proves that for **every** gauge-invariant fine action $\Phi$, every $M' \ge 4$, every $q \ne 0$, and every stiffness $s = 4\alpha y < 1/2$:
$$0 \le Y_{\mathrm{out}}(q) \le \frac{s^3}{12 (1 - 2s)^2}. \tag{4.4}$$
Because `SMALL-ALPHA` killed `Lemma O1-STEP` only for $\alpha_0 \le 3/20$ (tested at $y = 2/3$), there exists a narrow soft-kernel edge window at the single lower endpoint $y = 1/2$ ($\beta = 2$): choosing $\alpha = 19/100 \in (3/20, 1/4)$ gives $s = 4 \cdot \frac{19}{100} \cdot \frac{1}{2} = \frac{19}{50} < \frac{1}{2}$, and (4.4) gives the exact rational enclosure
$$0 \le Y_{\mathrm{out}}(q) \le \frac{(19/50)^3}{12(6/25)^2} = \frac{6859}{86400} \approx 0.079387 < \frac{13}{32} = y - \frac{3}{32}.$$
**Why this loophole is void for `(S-k)` (`PROVED`):**
1. *Action-blind:* (4.4) holds identically for every gauge-invariant fine action $\Phi$, even in the frozen limit $\beta \to \infty$, because the coarse-site $S^3$ spins disorder whenever $s < 1/2$ regardless of fine dynamics.
2. *Fails at $y = 1$ ($\beta = 4$):* At $\alpha = 19/100$ and $y = 1$, $s = 19/25 > 1/2$, exiting (4.4).
3. *Fails the 5D $SU(2)$ sign test (crux card §3):* In 5D (10 neighbours, check 1786 line 204), `SMALL-ALPHA` gives $0 \le Y_{\mathrm{out}}^{5D}(q) \le \frac{s^3}{12(1 - 5s/2)^2}$ for $s < 2/5$. At $y = 1/2, \alpha = 1/6$ ($s = 1/3 < 2/5$), this certifies $Y_{\mathrm{out}}^{5D}(0^+) \le \frac{1}{9} < \frac{13}{32} = y - \frac{3}{32}$—the **wrong sign** relative to 5D classical growth $Y_{\mathrm{tree}}^{5D} = 4y$.
4. *Fails the 4D $U(1)$ twin test:* At small $s$ (e.g., $\alpha = 1/16, y = 1/2, s = 1/8$), the $U(1)$ twin of `SMALL-ALPHA` gives $Y_{\mathrm{out}}^{U(1)}(0^+) < \frac{13}{32} = y - \frac{3}{32}$, certifying a fake decrement in weak-coupling 4D $U(1)$.

**4D $U(1)$ twin and 5D $SU(2)$ reading of Theorem 2 (`PROVED`).** Theorem 2 parts (1)–(4) depend only on the Källén-Lehmann representation (3.2) and sum rule (3.1); they hold verbatim for 4D compact $U(1)$ (meaning finite-range RP duals *alone* also give $+\infty$ width in $U(1)$—what saves $U(1)$ is the Abelian variational shift of Theorem 3, not RP!) and verbatim in 5D $SU(2)$.

---

## 5. Theorem 3 (`U1-SW` vs `SU2-COMM`): Exact Group Separation Between Abelian Shifts and Non-Abelian Gauge Invariance

Why can 4D compact $U(1)$ bound $Y_{\mathrm{out}}(0^+)$ from above without a spectral gap, while 4D and 5D $SU(2)$ blow up as $O(\beta/w(q))$ under the exact same variational move?

**Theorem 3 (`U1-SW` and `SU2-COMM`, `PROVED` by hand).** *Fix $d \ge 4$, $L_c = 4$, $\beta = 4y > 0$, $s = 4\alpha y > 0$, even $M' \ge 4$, and any axial momentum $q = \frac{2\pi m}{M'} \in (0, \pi)$ ($1 \le m < M'/2$).*
1. *(Abelian $U(1)$ upper bound, `U1-SW`)* *For $d$-dimensional compact $U(1)$ Wilson ($c(\theta) = \cos\theta$),*
   $$0 \;\le\; Y_{\mathrm{out}}^{d\text{D}, U(1)}(q) \;\le\; \frac{4^{d-4}\, y}{\cos^2(q/4)\cos^2(q/8)}\, \overline{\langle \cos\theta_p \rangle}_{V=I}^{(12)}, \tag{5.1}$$
   *where $\overline{\langle \cos\theta_p \rangle}_{V=I}^{(12)} := \frac{1}{4}\sum_{r=0}^3 \langle \cos\theta_{p_{12}(r)} \rangle_{V=I}$ is the spatial mean of fine $(1,2)$ plaquettes under $\mu_{V=I}$. In 4D ($4^{d-4} = 1$), $Y_{\mathrm{out}}^{4\text{D}, U(1)}(0^+) \le y\,\overline{\langle \cos\theta_p \rangle}_{V=I}^{(12)} \le y$ with no spectral gap needed. In 5D ($4^{d-4} = 4$), $Y_{\mathrm{out}}^{5\text{D}, U(1)}(0^+) \le 4y\,\overline{\langle \cos\theta_p \rangle}_{V=I}^{(12)}$.*
2. *(Non-Abelian $SU(2)$ obstruction, `SU2-COMM`)* *For $d$-dimensional $SU(2)$ Wilson, lift the plane-wave shift to the exact Haar-preserving, kernel-matching parallel-transported bijection $\Psi_t$ on fine direction-2 links:*
   $$U'_{(x,2)}(t) := g(x)^{-1} e^{t \psi(x_1) T} g(x)\, U_{(x,2)}, \qquad \psi(x_1) := \frac{1}{4}\cos\!\left(\frac{q}{4} x_1\right),$$
   *where for $x_2 = 4 z_2 + k$ ($k \in \{0, 1, 2, 3\}$), $g(x) := U_{(x_1, 4z_2, x_\perp; 2)} \cdots U_{(x_1, 4z_2+k-1, x_\perp; 2)}$ ($g = I_2$ for $k = 0$). Then $W_c(\Psi_t(U)) = e^{t \cos(q z_1) T} W_c(U)$ identically for every coarse link $c = (z, 2)$ (matching $V_c(t) = e^{t\cos(q z_1) T}$), and $\Psi_t$ reduces verbatim to the $U(1)$ shift when the links commute. However, for every transverse fine plaquette $p = p_{2\nu}(x)$ ($\nu \in \{3, \dots, d\}$) on every non-coarse column $(x_1, x_3, \dots, x_d) \notin 4\mathbb{Z}^{d-1}$ (fraction $\frac{4^{d-1}-1}{4^{d-1}}$: $63/64$ in 4D, $255/256$ in 5D):*
   $$\mathbb{E}_{V=I}\!\left[-\frac{d^2}{dt^2}\Big|_{t=0} c\big(U'_p(t)\big)\right] = 2 \psi(x_1)^2\, \mathbb{E}_{V=I}\big[c(U_p)\big], \tag{5.2}$$
   *with exact zero cancellation cross-term. Summing over all $(2, \nu)$ plaquettes ($\nu \ge 3$) yields an $O(\beta)$ bulk Proca mass in the variational upper bound on $D(q)$, forcing the resulting upper bound on $Y_{\mathrm{out}}(q) = D(q)/(4w(q))$ to diverge as $+\Omega(\beta / w(q)) \to +\infty$ as $q \to 0^+$. (Restricting $\Psi_t$ to coarse columns only—the `LB-RHO` move—gives $D(q) \le \frac{d-1}{2}\beta\,\overline{\langle c(U_p)\rangle}_{\mathrm{on}\, c}$, which likewise diverges as $O(\beta/w(q))$ as $q \to 0^+$.)*

*Proof.*
**(1) Proof of `U1-SW`.** On $\Lambda = (\mathbb{Z}/4M'\mathbb{Z})^d$, define the measure-preserving shift $\Psi_t(\theta)_{(x,2)} := \theta_{(x,2)} + t\psi(x_1)$ with $\psi(x_1) := \frac{1}{4}\cos(\frac{q}{4} x_1)$ (periodic modulo $4M'$ since $\frac{q}{4}(4M') = 2\pi m \in 2\pi\mathbb{Z}$), fixing all other directions. For every coarse link $c = (z, 2)$, all four fine links share $x_1 = 4 z_1$, so $\sum_{e \in c} \psi(x_1(e)) = \cos(q z_1) =: \phi_z$, matching $V_{(z,2)}(t) = e^{i t \phi_z}$ identically in the kernel. Every $(1, \nu)$ ($\nu \ge 3$) and $(\rho, \sigma)$ ($\rho,\sigma \ge 3$) plaquette is untouched. Every $(2, \nu)$ plaquette ($\nu \ge 3$) contains two oppositely oriented direction-2 links with the **same** $x_1$, so its shift is $t\psi(x_1) - t\psi(x_1) = 0$ identically! Only $(1, 2)$ fine plaquettes shift, by $\Delta_t(x_1) := t(\psi(x_1+1) - \psi(x_1))$. Using $\Phi'_W(V(t)) = \Phi'_W(V(-t))$, AM-GM ($\frac{1}{2}(e^a + e^b) \ge e^{(a+b)/2}$), and Jensen's inequality against $\mu_{V=I}$ gives
$$\Phi'_W(I) - \Phi'_W(V(t)) \le \beta \sum_{p \in \mathcal{P}_{12}(\Lambda)} \big(1 - \cos\Delta_t(x_1(p))\big)\, \langle \cos\theta_p \rangle_{V=I}.$$
Divide by $\frac{1}{2} t^2$ and let $t \to 0$. Since $q \in (0, \pi)$, $\sum_{z \in \Lambda'} \phi_z^2 = \frac{1}{2}(M')^d$, so the left side is $\frac{1}{2}(M')^d D_{U(1)}(q)$. On the right side, $\psi(x_1+1) - \psi(x_1) = -\frac{1}{2}\sin(q/8)\sin(\frac{q}{4}x_1 + \frac{q}{8})$. Because $2q = \frac{4\pi m}{M'} \notin 2\pi\mathbb{Z}$ for $1 \le m < M'/2$, for each residue $r \in \{0, 1, 2, 3\}$ we have $\sum_{z_1=0}^{M'-1} \sin^2(q z_1 + \frac{q}{4} r + \frac{q}{8}) = \frac{M'}{2}$. Multiplying by $(4M')^{d-1}$ (transverse fine sites) and summing over $r = 0, 1, 2, 3$ gives
$$\frac{1}{2}(M')^d D_{U(1)}(q) \le \beta \cdot 4^{d-1}(M')^{d-1} \cdot \frac{M'}{8}\sin^2(q/8) \cdot 4\,\overline{\langle \cos\theta_p \rangle}_{V=I}^{(12)} = 4^{d-1} \cdot \frac{1}{2}\beta (M')^d \sin^2(q/8)\,\overline{\langle \cos\theta_p \rangle}_{V=I}^{(12)}.$$
Dividing by $\frac{1}{2}(M')^d$ and using $\beta = 4y$, $D_{U(1)}(0) = 0$, and $16 \cdot 4\sin^2(q/8) = \frac{w(q)}{\cos^2(q/4)\cos^2(q/8)}$ yields
$$Y_{\mathrm{out}}^{d\text{D}, U(1)}(q) = \frac{D_{U(1)}(q)}{4 w(q)} \le \frac{4^{d-4}\, y}{\cos^2(q/4)\cos^2(q/8)}\, \overline{\langle \cos\theta_p \rangle}_{V=I}^{(12)},$$
proving (5.1).

**(2) Proof of `SU2-COMM`.** Integrating each 4-link segment $k = 3, 2, 1, 0$ in reverse order shows $\Psi_t$ preserves product Haar measure $dU$, and telescoping yields $W_{(z,2)}(\Psi_t(U)) = e^{4 t \psi(4z_1) T} W_{(z,2)}(U) = e^{t \cos(q z_1) T} W_{(z,2)}(U)$. Consider any fine plaquette $p = p_{2\nu}(x)$ ($\nu \ge 3$) at $x = (x_1, 4z_2 + k, x_\perp)$ with $(x_1, x_\perp) \notin 4\mathbb{Z}^{d-1}$. Write $U_p = A B$ with $A := U_{(x,2)} U_{(x+e_2, \nu)} U_{(x+e_\nu, 2)}^{-1}$ and $B := U_{(x, \nu)}^{-1}$. Under $\Psi_t$, putting $T_1 := g(x)^{-1} T g(x)$ and $T_2 := g(x+e_\nu)^{-1} T g(x+e_\nu)$ (both unit imaginary quaternions, $T_1^2 = T_2^2 = -I_2$), we get $U'_p(t) = e^{t\psi T_1} A e^{-t\psi T_2} B$. Differentiating twice at $t = 0$ gives
$$-\frac{d^2}{dt^2}\Big|_{t=0} c\big(U'_p(t)\big) = 2 \psi(x_1)^2 \Big(c(U_p) + c(T_1 A T_2 B)\Big).$$
Now let $y := (x_1, 4 z_2, x_\perp)$. Because $(x_1, x_\perp) \notin 4\mathbb{Z}^{d-1}$, $y$ is **not** a coarse vertex ($y \notin 4\mathbb{Z}^d$). Therefore, the single-site fine gauge transformation $h_y \in SU(2)$ acting at $y$ only leaves $\Phi_W(U)$, every coarse path $W_c(U)$ (since $y$ is never an endpoint of any $W_c$), and $dU$ **identically invariant**, hence preserves $\mu_{V=I}$. Check how $h_y$ acts on $c(T_1 A T_2 B)$:
- *Case $k = 0$ ($x = y$):* $g(x) = g(x+e_\nu) = I_2$, so $T_1 = T_2 = T$ are unchanged, while $A \mapsto h_y A$ and $B \mapsto B h_y^{-1}$. Thus $c(T_1 A T_2 B) \mapsto c((h_y^{-1} T h_y) A T B)$.
- *Case $k \in \{1, 2, 3\}$:* The plaquette $p_{2\nu}(x)$ lies at $x_2 \in \{4z_2 + k, 4z_2 + k + 1\}$ and does not touch $y$ (at $x_2 = 4z_2$), nor does $g(x + e_\nu)$ (which starts at $y + e_\nu \ne y$). Only $g(x)$ starts at $y$, transforming as $g(x) \mapsto h_y g(x)$, so $T_1 \mapsto g(x)^{-1}(h_y^{-1} T h_y) g(x)$ while $A, B, T_2$ are unchanged. Thus $c(T_1 A T_2 B) \mapsto c(g(x)^{-1}(h_y^{-1} T h_y) g(x) A T_2 B)$.

In both cases, integrating over $h_y \in SU(2)$ with Haar measure uses $\int_{SU(2)} h_y^{-1} T h_y\, dh_y = 0$ (as $\operatorname{Tr} T = 0$), proving $\mathbb{E}_{V=I}[c(T_1 A T_2 B)] = 0$ and hence (5.2). Because $\sum_{x_1} \psi(x_1)^2$ is $O(M')$ (independent of $q$, NOT $O(w(q))$) and $\mathbb{E}_{V=I}[c(U_{p_{2\nu}})] > 0$ (by Link-RP across $x_2$ or $x_\nu$ on $S_{V=I}$), the transverse contribution to the variational upper bound on $D(q)$ is bounded below by a positive $O(\beta)$ constant as $q \to 0^+$, so dividing by $4w(q)$ blows up as $\Omega(\beta/w(q)) \to +\infty$. $\square$

---

## 6. Target 2 (`(ORD-S)`, Rung `SW-d`): Closed-Form Proof in Five Lines

We now turn to Target 2: `(ORD-S)` of row 1794 §7 (rung `SW-d` of `library/ladders/SU2.md`, checked in row 1800 lines 75–86). Fix dimension $d \ge 2$ and an even periodic rectangular torus $\Lambda = \prod_{\mu=1}^d (\mathbb{Z}/N_\mu \mathbb{Z})$ with $N_\mu \ge 2$ even for all $\mu$. Consider the anisotropic Wilson measure with one designated plaquette orientation $\mathcal{P}_{12}$ lowered to coupling $b > 0$ and all remaining orientations at arbitrary nonnegative couplings $\beta_{\rho\sigma} \ge 0$:
$$d\mu_{b, \boldsymbol{\beta}}(U) := \frac{1}{Z_{b, \boldsymbol{\beta}}} \exp\!\left(b \sum_{p \in \mathcal{P}_{12}} c(U_p) + \sum_{\{\rho, \sigma\} \ne \{1, 2\}} \beta_{\rho\sigma} \sum_{p \in \mathcal{P}_{\rho\sigma}} c(U_p)\right) dU, \tag{6.1}$$
and let $\mu_{12}(b, \boldsymbol{\beta}) := \mathbb{E}_{b, \boldsymbol{\beta}}[c(U_p)]$ for $p \in \mathcal{P}_{12}$. (All links are integrated; no exterior is frozen.)

### 6.1 Three Elementary Lemmas

**Lemma 6.1 (`RP-SPIN1`, `PROVED` from scratch).** *For every $d \ge 2$, every periodic torus $\Lambda$ with $N_1 \ge 2$ even (other sides $N_2, \dots, N_d \ge 2$ arbitrary), every $b \ge 0$, every $\beta_{\rho\sigma} \ge 0$, and every $p \in \mathcal{P}_{12}$:*
$$\mathbb{E}_{b, \boldsymbol{\beta}}\big[c(U_p)^2\big] \;\ge\; \frac{1}{4}. \tag{6.2}$$

*Proof.* Cut $\Lambda$ along the two disjoint link-reflection hyperplanes $C_0 = \{x_1 : 0 \to 1\}$ and $C_{N_1/2} = \{x_1 : N_1/2 \to N_1/2 + 1\}$ (for $N_1 = 2$, $C_0 = \{0 \to 1\}$ and $C_1 = \{1 \to 0\}$). Let $\Lambda_+$ ($1 \le x_1 \le N_1/2$) and $\Lambda_-$ ($N_1/2 + 1 \le x_1 \le N_1 \equiv 0$) be the two mirror half-lattices under $\Theta_{1/2}(x_1) := 1 - x_1 \pmod{N_1}$. Split every link $e$ crossing $C_0 \cup C_{N_1/2}$ into two independent Haar-distributed $SU(2)$ half-links via $U_e = g_e^- (g_e^+)^{-1}$ (which preserves product Haar measure $dU$ identically, since $g_e^- \mapsto g_e^- (g_e^+)^{-1}$ is a right Haar translation for each fixed $g_e^+$).

Every non-crossing plaquette lies strictly inside $\Lambda_+$ or $\Lambda_-$, so the non-crossing action splits as $S_+ + S_-$ with $S_- = \Theta_{1/2}(S_+)$. Every crossing plaquette $q$ (belonging to $\mathcal{P}_{1\rho}$ with coupling $\beta_{1\rho} \ge 0$, or $b \ge 0$ for $\rho = 2$) takes the form $U_q = A_{q,+} A_{q,-}^{-1}$ where $A_{q,+} \in SU(2)$ depends only on $(\Lambda_+, g^+)$ and $A_{q,-} = \Theta_{1/2}(A_{q,+})$ depends only on $(\Lambda_-, g^-)$. In unit-quaternion $\mathbb{R}^4$ coordinates, $c(U_q) = \langle A_{q,+}, A_{q,-} \rangle_{\mathbb{R}^4}$. Expanding $\exp\!\big(\sum_{q \text{ crossing}} \beta_q \langle A_{q,+}, A_{q,-} \rangle_{\mathbb{R}^4}\big)$ in its power series with strictly nonnegative coefficients $\prod \beta_q^{k_q}/k_q! \ge 0$ shows that for **every** real-valued observable $F$ depending only on $(\Lambda_+, g^+)$,
$$\mathbb{E}_{b, \boldsymbol{\beta}}\big[F \cdot \Theta_{1/2}(F)\big] = \frac{1}{Z_{b,\boldsymbol{\beta}}} \sum_I w_I \left(\int e^{S_+} \Phi_I\, F\, dU_+ dg^+\right)^2 \ge 0 \qquad (w_I \ge 0).$$
Now choose $p \in \mathcal{P}_{12}$ crossing $C_0$, so $c(U_p) = x \cdot y$ where $x := A_{p,+} \in S^3$ and $y := A_{p,-} = \Theta_{1/2}(x) \in S^3$. Define the sixteen real functions $Q_{\mu\nu}(x) := 2 x_\mu x_\nu - \frac{1}{2}\delta_{\mu\nu}$ ($\mu, \nu \in \{0, 1, 2, 3\}$). Using $|x|^2 = |y|^2 = 1$,
$$\sum_{\mu,\nu=0}^3 Q_{\mu\nu}(x)\, Q_{\mu\nu}(y) = 4(x \cdot y)^2 - |x|^2 - |y|^2 + \frac{1}{4}\sum_{\mu=0}^3 1 = 4 c(U_p)^2 - 1.$$
Taking expectations gives $\mathbb{E}_{b, \boldsymbol{\beta}}[4 c(U_p)^2 - 1] = \sum_{\mu,\nu=0}^3 \mathbb{E}_{b,\boldsymbol{\beta}}[Q_{\mu\nu}(A_{p,+}) \Theta_{1/2}(Q_{\mu\nu}(A_{p,+}))] \ge 0$, proving (6.2). $\square$

**Lemma 6.2 (`TW-ANISO`, `CITED` mixed-board chessboard + `PROVED` deduction).** *For every $d \ge 2$, every even periodic rectangular torus $\Lambda = \prod_{\mu=1}^d (\mathbb{Z}/N_\mu \mathbb{Z})$ ($N_\mu \ge 2$ even), every $b \in \mathbb{R}$, every $\beta_{\rho\sigma} \ge 0$, and every $p \in \mathcal{P}_{12}$:*
$$\mathbb{E}_{b, \boldsymbol{\beta}}\big[e^{-2b\, c(U_p)}\big] \;\le\; 1. \tag{6.3}$$

*Proof.* Because $N_1$ is even, the staggered centre flip $U_{(x, 2)} \mapsto -U_{(x, 2)}$ at odd $x_1$ (all other links unchanged) is a product-Haar bijection on $SU(2)^{E(\Lambda)}$ that flips the sign of every plaquette in $\mathcal{P}_{12}$ (each touches exactly one odd-$x_1$ direction-2 link) and leaves every plaquette in every other orientation $\mathcal{P}_{\rho\sigma}$ unchanged (a $(2, \nu)$ plaquette at odd $x_1$ contains two odd-$x_1$ direction-2 links, giving $(-1)^2 = +1$; all other orientations contain zero direction-2 links). Thus $S_{b, \boldsymbol{\beta}} \mapsto S_{-b, \boldsymbol{\beta}}$, giving $Z_{-b, \boldsymbol{\beta}} = Z_{b, \boldsymbol{\beta}}$ and hence
$$\mathbb{E}_{b, \boldsymbol{\beta}}\!\left[\prod_{p \in \mathcal{P}_{12}} e^{-2b\, c(U_p)}\right] = \frac{Z_{-b, \boldsymbol{\beta}}}{Z_{b, \boldsymbol{\beta}}} = 1.$$
Because all couplings $\beta_{\rho\sigma} \ge 0$ depend only on plaquette orientation, the measure $\mu_{b, \boldsymbol{\beta}}$ is reflection-positive across every site plane in directions $1, 2$ and every link plane in directions $3, \dots, d$ (by the exact half-link splitting of Lemma 6.1). Applying the mixed-board chessboard inequality with site cuts along directions $1, 2$ and link cuts along directions $3, \dots, d$ (`CITED`: CA-II §8.7 lines 108696–108760; `lg1.md` Lemmas 3–4; row 1734 Theorem V2; verified for arbitrary unequal even sides $N_\mu \ge 2$ in check 1742 line 16 and check 1800 lines 33–37) disseminates the single-tile observable $e^{-2b c(U_p)}$ over all $|\Lambda| = \prod_\mu N_\mu$ tiles of $\mathcal{P}_{12}$, yielding $\mathbb{E}_{b,\boldsymbol{\beta}}[e^{-2b c(U_p)}] \le \left(\mathbb{E}_{b,\boldsymbol{\beta}}[\prod_{p \in \mathcal{P}_{12}} e^{-2b c(U_p)}]\right)^{1/|\Lambda|} = 1$. $\square$

**Lemma 6.3 (`EXP-QUAD`, `PROVED` from scratch).** *For every real $t > 0$ and every $c \in [-1, 1]$:*
$$e^{-t c} \;\ge\; 1 - t c + (t - 1 + e^{-t})\, c^2. \tag{6.4}$$

*Proof.* Put $A := t - 1 + e^{-t} > 0$ and $h(c) := e^{-tc} - 1 + t c - A c^2$. Then $h(0) = h'(0) = h(1) = 0$. Differentiating twice gives $h''(c) = t^2 e^{-tc} - 2 A$, which is strictly decreasing on $[-1, 1]$. At $c = 0$, $h''(0) = 2(1 - t + \frac{t^2}{2} - e^{-t}) > 0$ for all $t > 0$ (since $g(t) := 1 - t + \frac{t^2}{2} - e^{-t}$ has $g(0) = 0$ and $g'(t) = e^{-t} - 1 + t > 0$ for $t > 0$). On $[-1, 0]$, $h''(c) \ge h''(0) > 0$, so $h(0) = h'(0) = 0$ implies $h(c) \ge 0$. On $[0, 1]$, because $h''$ is strictly decreasing with $h''(0) > 0$, $h'$ can change sign at most once on $(0, 1)$, from $+$ to $-$; hence $h$ increases from $h(0) = 0$ to a unique maximum and decreases to $h(1) = 0$, staying $\ge 0$ on $[0, 1]$. $\square$

### 6.2 Main Theorem Closing `(ORD-S)` and Rung `SW-d`

**Theorem 4 (`ORD-S`, `PROVED` by hand given `CITED` mixed-board chessboard in Lemma 6.2).** *For every dimension $d \ge 2$, every even periodic rectangular torus $\Lambda = \prod_{\mu=1}^d (\mathbb{Z}/N_\mu \mathbb{Z})$ ($N_\mu \ge 2$ even), every coupling $b > 0$ on $\mathcal{P}_{12}$, and every nonnegative couplings $\beta_{\rho\sigma} \ge 0$ on all other orientations:*
$$\mu_{12}(b, \boldsymbol{\beta}) \;\ge\; \frac{2b - 1 + e^{-2b}}{8 b} \;=\; \frac{1}{4} - \frac{1 - e^{-2b}}{8 b}. \tag{6.5}$$
*In particular:*
1. *(Strict positivity above $1/8$)* *The right side $f(b) := \frac{2b - 1 + e^{-2b}}{8b}$ is strictly increasing for $b > 0$ ($f'(b) = \frac{e^{2b} - 1 - 2b}{8 b^2 e^{2b}} > 0$) and satisfies $f(b) > \frac{1}{8}$ for every $b \ge \frac{4}{5}$ (and $f(b) \ge \frac{1 + e^{-2}}{8} > \frac{5}{36} > \frac{1}{8}$ for every $b \ge 1$, using $e < 3 \implies e^{-2} > 1/9$).*
2. *(Exact rational values verified via alternating series in `python3 -I`, `fractions.Fraction`)*

   | $b$ | $4/5$ | $1$ | $2$ | $4$ | $8$ |
   |---|---|---|---|---|---|
   | $SU(2)$ lower bound $f(b)$ | $> 0.125296 > 1/8$ | $> 0.141916$ ($> 5/36$) | $> 0.188644$ | $> 0.218760$ | $> 0.234375$ |
   | $U(1)$ twin lower bound $2f(b)$ | $> 0.250592$ | $> 0.283833$ | $> 0.377289$ | $> 0.437520$ | $> 0.468750$ |

3. *(Unconditional `CB-S` staple-cancellation bound on every even rectangular torus)* *Integrating $8\mu_j(b, \beta) - 1 \ge 1 - \frac{1 - e^{-2b}}{b}$ over $b \in [1, \beta]$ ($\tau_0 = \beta - 1$) in `Proposition CB-S` (row 1794 §7; check 1800 eq. (78) with $\rho = 5/8$ in 4D, or $\rho = 7/8$ in 5D) yields, for every $\beta \in [2, 8]$ and every even rectangular torus $\Lambda$ containing the embedded $C_x$ collar:*
   $$P_{4\text{D}, \beta}(C_x = 1) \;\le\; \beta\, e^{-(\beta - 1)} \exp\!\left(-\int_1^\beta \frac{e^{-2b}}{b}\, db\right) \;\le\; \begin{cases} 0.70440 & (\beta = 2,\; \text{exponent} \ge 0.3504), \\ 0.19058 & (\beta = 4,\; \text{exponent} \ge 1.6576), \\ 0.00703 & (\beta = 8,\; \text{exponent} \ge 4.9586). \end{cases} \tag{6.6}$$
   *(Even dropping the positive $\int_1^\beta \frac{e^{-2b}}{b} db$ term yields the one-line hand bound $P_{4\text{D},\beta}(C_x = 1) \le \beta e^{-(\beta - 1)} \le 0.7358, 0.1992, 0.00730$ at $\beta = 2, 4, 8$.)*
4. *(Exact sharpness of the $1/4$ ceiling)* *The probability distribution $\mu_* := \frac{3}{4}\delta_0 + \frac{1}{4}\delta_1$ on $[-1, 1]$ obeys $\mathbb{E}_{\mu_*}[e^{-2bc}] = \frac{3}{4} + \frac{1}{4}e^{-2b} < 1$ for all $b > 0$ and $\mathbb{E}_{\mu_*}[\chi_j(c)] \ge 0$ for every $SU(2)$ spin $j \in \frac{1}{2}\mathbb{Z}_{\ge 0}$, with $\mathbb{E}_{\mu_*}[c] = \frac{1}{4}$. Therefore, no single-plaquette bound combining `TW-ANISO` with all spin-$j$ Link-RP inequalities can exceed $1/4$, even as $b \to \infty$.*

*Proof.* Set $t = 2b > 0$ in Lemma 6.3 (`EXP-QUAD`) and take expectations under $\mu_{b, \boldsymbol{\beta}}$. Applying Lemma 6.2 (`TW-ANISO`) on the left and Lemma 6.1 (`RP-SPIN1`) on the right (note $2b - 1 + e^{-2b} > 0$ for all $b > 0$):
$$1 \;\ge\; \mathbb{E}_{b,\boldsymbol{\beta}}\big[e^{-2b\, c(U_p)}\big] \;\ge\; 1 - 2b\, \mu_{12}(b, \boldsymbol{\beta}) + (2b - 1 + e^{-2b})\,\mathbb{E}_{b,\boldsymbol{\beta}}\big[c(U_p)^2\big] \;\ge\; 1 - 2b\, \mu_{12}(b, \boldsymbol{\beta}) + \frac{2b - 1 + e^{-2b}}{4}.$$
Rearranging gives $2b\,\mu_{12}(b, \boldsymbol{\beta}) \ge \frac{2b - 1 + e^{-2b}}{4}$, proving (6.5).

For (1), $f'(b) = \frac{(2 - 2e^{-2b})b - (2b - 1 + e^{-2b})}{8b^2} = \frac{1 - (1 + 2b)e^{-2b}}{8b^2} > 0$ for all $b > 0$ since $e^{2b} > 1 + 2b$. At $b = 1$, $e < 3 \implies e^{-2} > 1/9 \implies f(1) > \frac{1 + 1/9}{8} = \frac{5}{36} > \frac{1}{8}$. For $b = 4/5$, $2b = 8/5$ and alternating partial sums of $e^{-8/5}$ give $e^{-8/5} > 0.201896 \implies f(4/5) = \frac{3/5 + e^{-8/5}}{32/5} > \frac{0.801896}{6.4} > 0.125296 > 1/8$.

For (3), in check 1800 eq. (78) with $\rho = 5/8$ and $\tau = \beta - 1 \in [1, 7]$, every required orientation $j \in \{12, 13, 14, 23, 24\}$ has $I_j(\beta - 1) = \int_1^\beta \mu_j(b, \beta)\, db$, so
$$\frac{8}{5}\sum_{j} I_j(\beta - 1) - \frac{8 \cdot (5/8)}{5}(\beta - 1) = \frac{1}{5}\sum_{j} \int_1^\beta \big(8 \mu_j(b, \beta) - 1\big)\, db \;\ge\; \int_1^\beta \left(1 - \frac{1 - e^{-2b}}{b}\right) db = (\beta - 1) - \log\beta + \int_1^\beta \frac{e^{-2b}}{b}\, db.$$
Exponentiating the negative yields (6.6); exact right-endpoint Riemann lower bounds (40 subintervals) on the decreasing integrand $e^{-2b}/b$ in `fractions.Fraction` certify the three displayed decimal upper bounds.

For (4), recall $\chi_j(\cos\theta) = \frac{\sin((2j+1)\theta)}{\sin\theta}$, so $\chi_j(1) = 2j + 1$, $\chi_j(0) = 0$ for half-integer $j$, and $\chi_j(0) = (-1)^j$ for integer $j$. Hence $\mathbb{E}_{\mu_*}[\chi_j] = \frac{2j+1}{4} > 0$ for half-integer $j$, $\frac{2j+4}{4} > 0$ for even integer $j \ge 0$, and $\frac{2j-2}{4} \ge 0$ for odd integer $j \ge 1$ (equality at $j = 1$). Clearly $\mathbb{E}_{\mu_*}[e^{-2bc}] = \frac{3}{4} + \frac{1}{4}e^{-2b} < 1$ and $\mathbb{E}_{\mu_*}[c] = \frac{1}{4}$. $\square$

**4D compact $U(1)$ twin (`PROVED`).** On $S^1$, $2\cos^2(\theta_+ - \theta_-) - 1 = \cos(2\theta_+)\cos(2\theta_-) + \sin(2\theta_+)\sin(2\theta_-)$, so Link-RP gives $\mathbb{E}_{b,\boldsymbol{\beta}}^{U(1)}[\cos^2\theta_p] \ge \frac{1}{2}$ (replacing $1/4$ by $1/2$). Both `TW-ANISO` (shifting $\theta_{(x,2)} \mapsto \theta_{(x,2)} + \pi$ at odd $x_1$) and `EXP-QUAD` hold identically, doubling (6.5) to
$$\mu_{12}^{U(1)}(b, \boldsymbol{\beta}) \;\ge\; \frac{2b - 1 + e^{-2b}}{4 b} \;=\; \frac{1}{2} - \frac{1 - e^{-2b}}{4 b},$$
which exceeds $1/8$ already for all $b \ge 2/5$ ($> 0.155830$ at $b = 2/5$) and hits the exact $U(1)$ ceiling $1/2$ witnessed by $\frac{1}{2}\delta_0 + \frac{1}{2}\delta_1$.

**5D $SU(2)$ reading (`PROVED`).** Theorem 4 is dimension-independent for all $d \ge 2$, so $\mu_{12}^{5\text{D}}(b, \boldsymbol{\beta}) \ge \frac{2b - 1 + e^{-2b}}{8 b} > 1/8$ for all $b \ge 4/5$. In 5D `CB-S` (check 1800 line 94: 7 orientations, $\rho = 7/8$), the threshold is again $1/8$, giving the identical bound $P_{5\text{D},\beta}(C_x = 1) \le \beta e^{-(\beta-1)} \exp(-\int_1^\beta \frac{e^{-2b}}{b} db)$. This matches row 1794 §8: `(ORD-S)` is a dimension-blind, group-blind support lemma, not a 4D-selective mass-gap mechanism.

*Note on scope:* As established in check 1800 lines 83–86, closing `(ORD-S)` proves that the staple-cancellation class $C_x = 1$ has strictly subunit probability ($\le 0.705$ at $\beta = 2$, $\le 0.0071$ at $\beta = 8$) uniformly in the torus volume, closing Rung `SW-d`; it does **not** by itself pay the S1 absolute budget $\sim 10^{-15}$ at $\beta = 2$ or prove necessity of $C_x$ (Rung `SW-e`).

---

## 7. Bonus Theorem 5 (`ISO-SD`): Pure Schwinger-Dyson + RP Exact Rational SDP Certificates (No `TW2`, No `CUBE`)

Can the exact $N = 2$ Schwinger-Dyson (loop) hierarchy of row 1708 Lemma 1 combined *only* with elementary reflection positivity and Gram matrices—using **neither `TW2` nor `CUBE`**—certify $\mu_{4D}(\beta) > 1/8$ at $\beta = 2$ (where `CUBE` gave $f_{\mathrm{low}}(2) = 0$, check 1800 line 71)? Yes, for the **isotropic** $d$-dimensional Wilson law, with compact exact rational certificates verifiable in 12 variables.

### 7.1 The 12-Variable System and Its 8 Exact PSD Blocks

Fix $d \ge 4$, $K := 2(d - 2)$ ($K = 4$ in 4D, $K = 6$ in 5D), coupling $\beta > 0$, and an even periodic cube $\Lambda_N = (\mathbb{Z}/N\mathbb{Z})^d$ ($N \ge 4$ even). At link $e_1 = (0, e_1)$, label the $2(d-1)$ incident plaquettes starting with $U_{e_1}$ as $p_1, p_2$ (opposite in plane $12$, along $\pm e_2$) and $p_3, \dots, p_{2d-2}$ (the $K$ perpendicular plaquettes in planes $13, \dots, 1d$, lying in the hyperplane $H = \{x_2 = 0\}$). Write $U_{p_k} = c_k + \mathbf{v}_k$ ($c_k \in [-1, 1]$, $\mathbf{v}_k \in \mathbb{R}^3$, $c_k^2 + |\mathbf{v}_k|^2 = 1$). Put $\mathbf{v}_s := \sum_{k=3}^{2d-2} \mathbf{v}_k$ and $c_s := \frac{1}{K}\sum_{k=3}^{2d-2} c_k$.

Define the 12 expectations $x = (x_0, x_1, \dots, x_{11}) \in [-1, 1]^{12}$ (every entry satisfies $|x_v| \le 1$ pointwise):
$$x_0 = 1,\;\; x_1 = u := \mathbb{E}[c_1],\;\; x_2 = q_2 := \mathbb{E}[c_1^2],\;\; x_3 = q_3 := \mathbb{E}[c_1^3],\;\; x_4 = q_4 := \mathbb{E}[c_1^4],$$
$$x_5 = v_p := \mathbb{E}[\mathbf{v}_1 \cdot \mathbf{v}_2],\;\; x_6 = v_c := \mathbb{E}[\mathbf{v}_1 \cdot \mathbf{v}_3],\;\; x_7 = w_p := \mathbb{E}[c_1(\mathbf{v}_1 \cdot \mathbf{v}_2)],\;\; x_8 = w_c := \mathbb{E}[c_1(\mathbf{v}_1 \cdot \mathbf{v}_3)],$$
$$x_9 = q_{12} := \mathbb{E}[c_1 c_2],\;\; x_{10} = q_{13} := \mathbb{E}[c_1 c_3],\;\; x_{11} = z_{pp} := \mathbb{E}[(c_1 \mathbf{v}_1) \cdot (c_2 \mathbf{v}_2)].$$

**Two exact $N = 2$ Schwinger-Dyson equations (`PROVED` from row 1708 Lemma 1 at $N = 2$, $\beta = 4\beta_{1708}$).** Because $c(U_p U_{p'}^{-1}) - c(U_p U_{p'}) = 2\,\mathbf{v}_p \cdot \mathbf{v}_{p'}$ and $\operatorname{Tr}(U_p) = \operatorname{Tr}(U_p^{-1})$ in $SU(2)$, applying Lemma 1 at link $e_1$ to $s = (p_1)$ ($n_e = t_e = 1$) and $s = (p_1, p_1)$ ($n_e = t_e = 2$, two merges to $p_1^2$ with $c(p_1^2) = 2c_1^2 - 1$) yields:
$$\text{(SD1):}\quad -\beta + 3 u + \beta q_2 - \beta v_p - K\beta v_c = 0, \qquad \text{(SD2):}\quad -1 - \beta u + 4 q_2 + \beta q_3 - \beta w_p - K\beta w_c = 0. \tag{7.1}$$

**Eight exact PSD blocks (`PROVED` on every even cube $\Lambda_N$, except `mono_R` which holds exactly in every infinite-volume limit $N \to \infty$ and up to $2^{-k}(u - 1)$ on every finite even cube $N \ge 2^k + 2$):**
1. **`ImGram4` ($4\times 4$, $L^2$ Gram of $\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_s, c_1\mathbf{v}_1$):**
   $$\begin{pmatrix} 1-q_2 & v_p & K v_c & u-q_3 \\ v_p & 1-q_2 & K v_c & w_p \\ K v_c & K v_c & K(1-q_2)+K v_p + K(K-2)v_c & K w_c \\ u-q_3 & w_p & K w_c & q_2-q_4 \end{pmatrix} \succeq 0.$$
2. **`ImRP2_3` ($3\times 3$, Site-RP across $H = \{x_2 = 0\} \cup \{x_2 = N/2\}$ on $\mathbf{v}_1, \mathbf{v}_s, c_1\mathbf{v}_1$):** Conditioning on all links in $H$ makes $\{0 < x_2 < N/2\}$ and $\{N/2 < x_2 < N\}$ conditionally i.i.d. under mirror reflection $r_2(x_2) = -x_2$, which maps $\mathbf{v}_1 \mapsto \mathbf{v}_2$, $c_1\mathbf{v}_1 \mapsto c_2\mathbf{v}_2$, and fixes $\mathbf{v}_s$:
   $$\begin{pmatrix} v_p & K v_c & w_p \\ K v_c & K(1-q_2)+K v_p+K(K-2)v_c & K w_c \\ w_p & K w_c & z_{pp} \end{pmatrix} \succeq 0.$$
3. **`ImC2Gram` ($2\times 2$, $L^2$ Gram of $c_1\mathbf{v}_1, c_2\mathbf{v}_2$):** $\begin{pmatrix} q_2-q_4 & z_{pp} \\ z_{pp} & q_2-q_4 \end{pmatrix} \succeq 0$.
4. **`ScalH1` ($3\times 3$, Hamburger moment matrix of $1, c_1, c_1^2$):** $\begin{pmatrix} 1 & u & q_2 \\ u & q_2 & q_3 \\ q_2 & q_3 & q_4 \end{pmatrix} \succeq 0$.
5. **`ScalRP2_3` ($3\times 3$, Site-RP across $H = \{x_2 = 0\} \cup \{x_2 = N/2\}$ on $1, c_1, c_s$):**
   $$\begin{pmatrix} 1 & u & u \\ u & q_{12} & q_{13} \\ u & q_{13} & \frac{q_2 + q_{12} + (K-2)q_{13}}{K} \end{pmatrix} \succeq 0.$$
6. **`spin32` ($1\times 1$, Link-RP of $\chi_{3/2}(U_{p_1}) = 8c_1^3 - 4c_1$ across $x_1 = 1/2$):** $2 q_3 - u \ge 0$.
   *Proof:* By half-link splitting (Lemma 6.1), $\chi_{3/2}(A_+ A_-^{-1}) = \sum_{m,n} D^{(3/2)}_{mn}(A_+) \overline{D^{(3/2)}_{mn}(\Theta_{1/2}(A_+))}$, so $\mathbb{E}[\chi_{3/2}(U_{p_1})] \ge 0$.
7. **`chair_ge0` ($1\times 1$, Link-RP of the 6-link bent chair $L_{\mathrm{chair}} = S_1^{-1} S_3$ across $x_1 = 1/2$):** $q_{13} + v_c \ge 0$.
   *Proof:* Note $c(U_{p_1} U_{p_3}^{-1}) = c_1 c_3 + \mathbf{v}_1 \cdot \mathbf{v}_3 = c(S_1^{-1} S_3)$, where $e_1$ cancels and the remaining 6-link chair crosses $x_1 = 1/2$ on two links $(0,1,0) \to (1,1,0)$ and $(1,0,1) \to (0,0,1)$. Splitting those two links gives $U(L_{\mathrm{chair}}) = A_+ A_-^{-1}$ with $A_+ = (g_a^+)^{-1} U_{((1,0,0),2)}^{-1} U_{((1,0,0),3)} g_b^+$ and $A_- = \Theta_{1/2}(A_+)$, so $\mathbb{E}[c(U(L_{\mathrm{chair}}))] = \mathbb{E}[\langle A_+, \Theta_{1/2}(A_+)\rangle_{\mathbb{R}^4}] \ge 0$.
8. **`mono_R` ($1\times 1$, Link-RP shifted-Hankel monotonicity of $W_{1\times 1}$ vs $W_{1\times 2}$):** $u - (q_{12} + v_p) \ge 0$ in every infinite-volume subsequential limit $N \to \infty$, and on every finite even cube $N \ge 2^k + 2$ ($k \ge 1$),
   $$u - (q_{12} + v_p) \;\ge\; 2^{-k}(u - 1). \tag{7.2}$$
   *Proof:* Note $R := q_{12} + v_p = \mathbb{E}[c(U_{p_1} U_{p_2}^{-1})] = \mathbb{E}[c(W_{1 \times 2})]$. For any $0 \le L \le N/2$, put $f_N(L) := \mathbb{E}_N[c(W_{1 \times L})]$. Across the link cuts $x_2 = 1/2$ and $x_2 = (N+1)/2$, half-link splitting turns the U-shaped half-loop $U_{\mathrm{dip}}^+(a)$ running from $x_2 = 1/2$ up to $x_2 = a + 1 \le N/2$ ($0 \le a \le N/2 - 1$) into a half-space observable whose mirror pairing forms $W_{1 \times (a + b + 1)}$. Thus the shifted Hankel matrix $(f_N(a+b+1))_{a,b=0}^{N/2 - 1}$ is PSD, giving $f_N(2b+1) \ge 0$ and $f_N(b+1)^2 \le f_N(1)\, f_N(2b+1)$ for all $0 \le b \le N/2 - 1$. Taking $b = 1, 2, 4, \dots, 2^{k-1}$ (all $\le N/2 - 1$ whenever $N \ge 2^k + 2$) and iterating $k$ times gives
   $$R = f_N(2) \;\le\; f_N(1)^{1 - 2^{-k}} f_N(2^k + 1)^{2^{-k}} \;\le\; u^{1 - 2^{-k}} \;\le\; (1 - 2^{-k}) u + 2^{-k},$$
   using $|c(W)| \le 1$ and Young's inequality $u^{1-t} \cdot 1^t \le (1-t)u + t$. Rearranging yields (7.2), and letting $N \to \infty$ ($k \to \infty$) gives $u - R \ge 0$ in every infinite-volume subsequential limit. $\square$

### 7.2 Theorem 5 (`ISO-SD`) and Verbatim Exact Rational Dual Certificates

**Theorem 5 (`ISO-SD`, `PROVED` via verbatim exact rational `LDL^T` certificates, denominator $D = 10000$, zero `TW2`, zero `CUBE`).** *For any dual multipliers $(\lambda_1, \lambda_2) \in \mathbb{Q}^2$ and eight strictly positive definite symmetric rational matrices $Z_b \succ 0$ (verified by exact `fractions.Fraction` $LDL^T$ factorization), define the linear combination $S \in \mathbb{Q}^{12}$ by*
$$\sum_{v=0}^{11} S_v x_v \;:=\; \lambda_1\,\text{(SD1)}(x) + \lambda_2\,\text{(SD2)}(x) + \sum_{b=1}^8 \operatorname{Tr}\big(Z_b\, B_b(x)\big).$$
*Since $\text{(SD1)}(x) = \text{(SD2)}(x) = 0$, $\operatorname{Tr}(Z_b B_b(x)) \ge 0$ for blocks $1$–$7$, $|x_v| \le 1$ for $v = 2, \dots, 11$, and $c_{\mathrm{mono}} := (Z_{\mathrm{mono\_R}})_{00} > 0$, putting $\operatorname{res}_{\ell^1} := \sum_{v=2}^{11} |S_v|$ gives:*
- *In every infinite-volume subsequential limit $\mu_\infty$ of isotropic even cubes $\Lambda_N = (\mathbb{Z}/N\mathbb{Z})^d$ ($N \to \infty$): if $S_1 > 0$, then $u \ge \frac{-S_0 - \operatorname{res}_{\ell^1}}{S_1}$; if $S_1 < 0$, then $u \le \frac{S_0 + \operatorname{res}_{\ell^1}}{-S_1}$.*
- *On every finite even cube $\Lambda_N$ with $N \ge 2^k + 2$ ($k \ge 1$): if $S_1 > c_{\mathrm{mono}} 2^{-k}$, then $u \ge \frac{-S_0 - \operatorname{res}_{\ell^1} - c_{\mathrm{mono}} 2^{-k}}{S_1 - c_{\mathrm{mono}} 2^{-k}}$; if $S_1 < 0$, then $u \le \frac{S_0 + \operatorname{res}_{\ell^1} + c_{\mathrm{mono}} 2^{-k}}{-S_1 + c_{\mathrm{mono}} 2^{-k}}$.*

*The five exact integer certificates below (all scaled by $D = 10000$) certify the following exact rational bounds:*

| Case | Exact $N \to \infty$ Bound | Decimal ($N \to \infty$) | Exact Finite $N \ge 18$ ($k=4$) Bound | Decimal ($N \ge 18$) | Beats $1/8$? |
|---|---|---|---|---|---|
| $d = 4, \beta = 2$ (LB) | $u \ge \frac{719}{5003}$ | $\ge 0.14371377$ | $u \ge \frac{20365}{157453}$ | $\ge 0.12934018$ | **YES** (both $N \to \infty$ and $N \ge 18$) |
| $d = 4, \beta = 2$ (UB) | $u \le \frac{8123}{9999}$ | $\le 0.81238124$ | $u \le \frac{136665}{166681}$ | $\le 0.81991949$ | Width $0.6687$ ($N\to\infty$), $0.6906$ ($N\ge 18$) |
| $d = 4, \beta = 4$ (LB) | $u \ge \frac{1678}{10001}$ | $\ge 0.16778322$ | $u \ge \frac{23787}{156955}$ | $\ge 0.15155299$ | **YES** (both $N \to \infty$ and $N \ge 18$) |
| $d = 4, \beta = 8$ (LB) | $u \ge \frac{1684}{10001}$ | $\ge 0.16838316$ | $u \ge \frac{11605}{78141}$ | $\ge 0.14851358$ | **YES** (both $N \to \infty$ and $N \ge 18$) |
| $d = 5, \beta = 4$ (LB) | $u \ge \frac{809}{6000}$ | $\ge 0.13483333$ | $u \ge \frac{11111}{94167}$ ($N\ge 34$: $\ge \frac{24055}{190167} > 0.12649$) | $\ge 0.11799250$ ($N \ge 34$: $> 1/8$) | **YES** ($N \to \infty$ and $N \ge 34$) |

**Verbatim exact integer certificates ($D = 10000$; every matrix is symmetric and strictly positive definite by exact `LDL^T`):**

1. **`d = 4, beta = 2` LB:** $\lambda_1 = \frac{1241}{5000}$, $\lambda_2 = -\frac{639}{10000}$; $10000\,Z$:
   - `ImGram4`: `[[233, 11, 216, -507], [11, 2, 11, -25], [216, 11, 202, -473], [-507, -25, -473, 1112]]` (min pivot $1.325 \times 10^{-4}$)
   - `ImRP2_3`: `[[5248, 1416, -613], [1416, 383, -166], [-613, -166, 74]]` (min pivot $9.390 \times 10^{-5}$)
   - `ImC2Gram`: `[[38, -37], [-37, 38]]`; `ScalH1`: `[[283, 3, -578], [3, 2, -5], [-578, -5, 1186]]`
   - `ScalRP2_3`: `[[16, -199, 91], [-199, 2511, -1150], [91, -1150, 527]]` (min pivot $2.330 \times 10^{-5}$)
   - `spin32`: `[[137]]`; `chair_ge0`: `[[2036]]`; `mono_R`: `[[2643]]`
   - Exact $10000\,S = [-1451, 10006, -\frac{5}{4}, 0, -2, 3, 4, 2, 0, -\frac{1}{4}, -\frac{1}{2}, 0]$, $\operatorname{res}_{\ell^1} = \frac{13}{10000}$.

2. **`d = 4, beta = 2` UB:** $\lambda_1 = -\frac{399}{5000}$, $\lambda_2 = \frac{9}{1250}$; $10000\,Z$:
   - `ImGram4`: `[[1266, -10, -79, -1381], [-10, 4, 0, 11], [-79, 0, 6, 86], [-1381, 11, 86, 1512]]`
   - `ImRP2_3`: `[[4308, -923, 60], [-923, 198, -14], [60, -14, 7]]`
   - `ImC2Gram`: `[[5, -3], [-3, 5]]`; `ScalH1`: `[[65, -219, 170], [-219, 1462, -1455], [170, -1455, 1520]]`
   - `ScalRP2_3`: `[[4437, -5312, -166], [-5312, 6628, -69], [-166, -69, 274]]`
   - `spin32`: `[[2]]`; `chair_ge0`: `[[1]]`; `mono_R`: `[[6697]]`
   - Exact $10000\,S = [8112, -9999, -\frac{3}{2}, 0, -2, 3, 1, -2, 0, -\frac{1}{2}, 0, 1]$, $\operatorname{res}_{\ell^1} = \frac{11}{10000}$.

3. **`d = 4, beta = 4` LB:** $\lambda_1 = \frac{151}{625}$, $\lambda_2 = -\frac{179}{2500}$; $10000\,Z$:
   - `ImGram4`: `[[901, 99, 673, -1308], [99, 13, 74, -144], [673, 74, 504, -979], [-1308, -144, -979, 1903]]`
   - `ImRP2_3`: `[[7038, 2470, -1288], [2470, 868, -453], [-1288, -453, 240]]`
   - `ImC2Gram`: `[[121, -120], [-120, 121]]`; `ScalH1`: `[[813, -35, -1320], [-35, 3, 56], [-1320, 56, 2146]]`
   - `ScalRP2_3`: `[[36, -325, 116], [-325, 2965, -1060], [116, -1060, 382]]`
   - `spin32`: `[[68]]`; `chair_ge0`: `[[1930]]`; `mono_R`: `[[3061]]`
   - Exact $10000\,S = [-1697, 10001, \frac{3}{2}, 0, 1, -1, -14, 0, 0, -\frac{1}{2}, 1, 0]$, $\operatorname{res}_{\ell^1} = \frac{19}{10000}$.

4. **`d = 4, beta = 8` LB:** $\lambda_1 = \frac{23}{100}$, $\lambda_2 = -\frac{347}{5000}$; $10000\,Z$:
   - `ImGram4`: `[[2555, 463, 1733, -2682], [463, 87, 315, -487], [1733, 315, 1177, -1820], [-2682, -487, -1820, 2819]]`
   - `ImRP2_3`: `[[9732, 4058, -2289], [4058, 1693, -955], [-2289, -955, 542]]`
   - `ImC2Gram`: `[[272, -271], [-271, 272]]`; `ScalH1`: `[[1812, -60, -2468], [-60, 3, 82], [-2468, 82, 3363]]`
   - `ScalRP2_3`: `[[60, -467, 122], [-467, 3670, -964], [122, -964, 256]]`
   - `spin32`: `[[11]]`; `chair_ge0`: `[[1801]]`; `mono_R`: `[[3734]]`
   - Exact $10000\,S = [-1712, 10001, -4, -2, 0, 4, 9, 0, 8, 0, 1, 0]$, $\operatorname{res}_{\ell^1} = \frac{7}{2500}$.

5. **`d = 5, beta = 4` LB:** $\lambda_1 = \frac{2417}{10000}$, $\lambda_2 = -\frac{571}{10000}$; $10000\,Z$:
   - `ImGram4`: `[[683, 63, 517, -1061], [63, 8, 49, -99], [517, 49, 393, -805], [-1061, -99, -805, 1652]]`
   - `ImRP2_3`: `[[6322, 2031, -1042], [2031, 653, -336], [-1042, -336, 176]]`
   - `ImC2Gram`: `[[89, -88], [-88, 89]]`; `ScalH1`: `[[727, -23, -1153], [-23, 2, 36], [-1153, 36, 1831]]`
   - `ScalRP2_3`: `[[27, -280, 91], [-280, 3001, -981], [91, -981, 325]]`
   - `spin32`: `[[44]]`; `chair_ge0`: `[[1746]]`; `mono_R`: `[[3055]]`
   - Exact $10000\,S = [-1376, 10000, -\frac{17}{6}, -2, 1, 1, 6, 2, 12, \frac{1}{6}, \frac{2}{3}, 0]$, $\operatorname{res}_{\ell^1} = \frac{83}{30000}$.

### 7.3 Structural Diagnostics: Why `mono_R` and `TW2` Matter (`ARGUED` from Float SDP `GUIDE`)

1. *Finite-$N$ diagnostic without `mono_R`:* Dropping `mono_R` (keeping all finite-$N$ spin-$1$, spin-$2$, spin-$3/2$, localizing, and `chair_ge0` constraints) drops the 12-variable relaxation at $d = 4, \beta = 2$ to $u_{\min} \approx 0.0112$ via a fake $N = 2$ state with $R = q_{12} + v_p \approx 0.9998$. Hence `mono_R` (which holds cleanly via (7.2) for $N \ge 18$ even) is essential in the pure SD+RP relaxation, whereas Theorem 4 (`ORD-S`) holds on every even torus $N_\mu \ge 2$ with no `mono_R`.
2. *Why anisotropic pure SD+RP without `TW2` fails for `(ORD-S)`:* Splitting the 12-variable SDP into anisotropic orientations $(12)$ versus $(13, 14, 23, 24)$ without `TW2` drops $u_{12}$ to $\approx 0.0389$ even at $b = \beta = 2$ via a fake symmetry-breaking bimodal state ($u_{12} = 0.039, q_{2,12} = 0.689, v_{13} = 0.595$ placing $\approx 48\%$ mass near $c_{12} = -1$). Adding `TW2` kills negative-$c_{12}$ weight immediately and lifts the anisotropic SDP lower bound (`GUIDE`) to $0.1952$ ($\beta = b = 2$), $0.1490$ ($\beta = 2, b = 1$), and $0.2200$ ($\beta = b = 4$), slightly above the closed-form Theorem 4 curve.
3. *4D $U(1)$ twin and 5D $SU(2)$ reading of Theorem 5:* In $U(1)$, (SD1)–(SD2) become $u = \beta(1 - q_2 + v_p + K v_c)$ and $2q_2 - 1 = \beta(u - q_3 + w_p + K w_c)$ with $\cos(3\theta) = 4q_3 - 3u \ge 0$ (`PROVED` setup; Griffiths II already gives $\mu_{U(1)}(\beta) \ge I_1(\beta)/I_0(\beta)$, `CITED` Ginibre 1970, theorem number `UNVERIFIED`). In 5D $SU(2)$, Certificate 5 above certifies $\mu_{5D}(4) \ge \frac{809}{6000} > 1/8$ (and at $\beta = 2$ the float SDP sits at $u_{\min} \approx 0.119 < 1/8$, `GUIDE`).

---

## 8. Phase 2 Deduplication Against `library/open-registry.md` and Prior Lane Files

| Nearest Registry Row or File | Quoted Scope / Statement | Exact Difference in This Row (1787) |
|---|---|---|
| `library/gap-cont-ct4-fable.md` §3.5 (row 1751) | "(S-k): dual certificates for the head ... Whether positivity bounds reach that precision for conditional block laws is GUESSED, not known." | **Settles the question negatively** (`Theorem 1–3`): finite-range RP + sum-rule duals have $+\infty$ width at $q \to 0^+$ without first proving `(G-k)` for $\mu_{V=I}$; kills `(S-k)` early for all $s \ge 1$. |
| `library/gap-o1step-neon.md` (row 1783; check 1786) | "`SMALL-ALPHA` refutes `O1-STEP` for $\alpha_0 \le 3/20$; `CHIMNEY-WELL` gives frozen-exterior second well; `L4-TREE` gives $G^{(4)}(q) \le 1/w + 5/4$." | Uses integrated exterior $\mu_{V=I}$ (not frozen); turns `L4-TREE` into an exact closed-form Gaussian width wall (`Theorem 2 (5)`); audits the $y = 1/2, \alpha = 19/100$ edge window as void. |
| `library/gap-su2-wells-fable.md` §7 & check 1800 (`SW-d`) | "`(ORD-S)`: mean plaquette with one orientation lowered to $b \in [\beta - \tau_0, \beta]$ is $\ge \mu_0 > 1/8$, $\beta \in [2, 8]$; four attacks failed." | **Completely proved** (`Theorem 4 (ORD-S)`): five-line closed-form proof $\mu_{12}(b, \boldsymbol{\beta}) \ge \frac{2b - 1 + e^{-2b}}{8b} > 1/8$ for all $b \ge 4/5$ on all even rectangular tori, closing Rung `SW-d`. |
| `library/gap-largen-vort-fable.md` (row 1734, `V2`) & CA-II §8.7 | "Mixed-board chessboard gives $\mathbb{E}[e^{-2\beta c_p}] \le 1$ and $P(c_p \le -1 + \delta) \le e^{-2\beta(1-\delta)}$." | Combines the anisotropic version `TW-ANISO` with our new `RP-SPIN1` ($\mathbb{E}[c^2] \ge 1/4$) and `EXP-QUAD` to turn an exponential tail bound into a sharp mean lower bound $\ge 1/4 - O(1/b)$. |
| `library/gap-largen-build-fable.md` Lemma 1 (row 1708) | "Exact edge loop equation `(SD)` for $SU(N)$." | Instantiated at $N = 2$ on $s = (p)$ and $s = (p, p)$ with 8 exact RP/Gram blocks to give the first exact rational `ISO-SD` certificates beating $1/8$ at $\beta = 2$ without `TW2` or `CUBE`. |
| `library/open-registry.md` `W-CUBE-23` (L1016), `R10` (L1017), `R11` (L1018), `R12` (L1019) | "`W-CUBE-23` refutes `(W)` at small cubes; `R10` asks for `(FL)` covariance decay; `R11`/`R12` address relative transport / bare-Wilson carry." | Distinct: `Theorem 2 (KL-WALL)` gives an independent impossibility barrier for `(S-k)` dual enclosures without `(G-k)` (matching `R10`'s need for in-law decay); `Theorem 4 (ORD-S)` supplies the missing order-one mean input for `CB-S`, not a cube criterion `(W)`. |

*(No candidate here is equivalent to `(PUR-io)`; `(PUR-io)` remains **OPEN**.)*

---

## 9. Ladder update

Proposed updates to `library/ladders/SU2.md` (and `CONT.md`, for the lead to apply):

| Ladder / Rung | Statement | Status after row 1787 | Label | Next / Gate |
|---|---|---|---|---|
| `SU2` **`S2k`** | `(S-k)` feasibility: rigorous two-sided enclosure of $Y_{\mathrm{out}}(q) - y$ at $\beta = 4y \in [2, 4]$, $L_c = 4$, by positivity duals; kill if width $> 0.13$ | **KILLED EARLY (CLOSED NEGATIVE)** for all stiff/order-one kernels ($s \ge 1$): reached width $\frac{s \bar{u}_c}{4w(q)} \to +\infty$ as $q \to 0^+$ (`> 0.806` at $q = \pi/4$, $y=1, s=2$); `Theorem 2 (KL-WALL)` proves finite-range RP + sum-rule duals have $\sup Y_{\mathrm{out}}(0^+) = +\infty$ and Gaussian $\operatorname{width}_0(\pi/4) > 0.374$–$0.681$ without an a priori spectral gap `(G-k)` for $\mu_{V=I}$; `Theorem 3 (SU2-COMM)` proves Abelian variational shifts fail in $SU(2)$ by $O(\beta/w(q))$ bulk Proca mass; soft-kernel edge $y=1/2, s=19/50$ proved void (fails 5D sign, $U(1)$ twin, and $y=1$). | `PROVED` (author only, unchecked) | Other-provider check; retire `(S-k)` pure positivity-dual enclosures unless an exterior-integrated spectral gap `(G-k)` is proved first |
| `SU2` **`SW-d`** | `(ORD-S)`: mean plaquette with one orientation lowered to $b \in [\beta - \tau_0, \beta]$ is $\ge \mu_0 > 1/8$, $\beta \in [2, 8]$; then `CB-S` makes $C_x = 1$ rare | **CLOSED (PROVED)** by `Theorem 4 (ORD-S)`: $\mu_{\mu\nu}(b, \boldsymbol{\beta}) \ge \frac{2b - 1 + e^{-2b}}{8b} > 1/8$ for all $b \ge 4/5$ ($\ge 5/36$ for $b \ge 1$) on every even rectangular torus $N_\mu \ge 2$ ($d \ge 2$), integrating the exterior; yields `CB-S` bounds $P_{4D,\beta}(C_x=1) \le 0.7044, 0.1906, 0.00703$ at $\beta = 2, 4, 8$; exact $1/4$ ceiling sharpness proved; bonus `Theorem 5 (ISO-SD)` proves isotropic $\mu_{4D}(2) \ge 719/5003 > 1/8$ ($N\to\infty$) and $\ge 20365/157453 > 1/8$ ($N \ge 18$ even) with no `TW2` and no `CUBE`. | `PROVED` (hand + exact rational `LDL^T`, citing `TW-ANISO`; unchecked) | Other-provider check; proceed to `SW-e` (necessity of frustrated rings / small staples) and S1/S2 consumers |
| `SU2` `S2` / `CONT` `(S-k)` | Order-one $L_c = 4$ blocking decrement step | **NARROWED:** `S2k` kill shows finite-range positivity duals cannot certify $Y_{\mathrm{out}}(0^+) \le y - 3/32$ independently of `(G-k)`; any viable `S2` proof must control the exterior-integrated fluctuation spectrum `(G-k)` first. | `PROVED` obstruction | Pair with `SW-e` / fine-plaquette polymer control |

RESULT: TARGET 1 (S-k / Rung S2k) KILLED EARLY for all stiff/order-one kernels (s >= 1) and TARGET 2 ((ORD-S) / Rung SW-d) COMPLETELY CLOSED (commit e50e871398, author only, unchecked, no Lean run, exact rational verification in python3 -I with fractions.Fraction only). (1) PROVED (Theorem 1 RP-KL, by hand + exact rationals): for every d >= 4, L_c = 4, beta = 4y > 0, s = 4 alpha y > 0, and even M' >= 4, the exterior-integrated fluctuation law mu_{V=I} obeys direction-1 RP (C(0) >= ... >= C(M'/2) >= 0, exact Kallen-Lehmann representation in infinite volume), direction-2 diamagnetic sum rule D(0) >= 0 (S_0 <= <u_c>_{V=I}/s), and 1-link SD bound <u_c>_{V=I} < u_bar := 2(s+2(d-1)beta)/(2(s+2(d-1)beta)+3), yielding the reached two-sided enclosure -y <= Y_out(q) - y <= s u_bar / (4 w(q)) - y (width > 0.806 at q = pi/4 for beta = 4, alpha = 1/2, and +infinity as q -> 0+; 4D U(1) twin verbatim with D_{U(1)}(0) = 0; 5D SU(2) verbatim). (2) PROVED (Theorem 2 KL-WALL, by hand + exact closed-form Gaussian check): for every s > 0, every finite range R >= 0, every interior moment vector (C_0,...,C_R), and every sum-rule cap S_bar with slack Delta S(R) > 0, finite-range RP + sum-rule duals have sup Y_out(0^+) = +infinity, width_R(q) >= s^2 Delta S(R)/(4 w(q)) -> +infinity as q -> 0+ (finite M': >= s^2 Delta S(R)/(16 sin^2(pi/M'))), and even with a spectral gap r_* < 1 have width(0^+) >= (s^2 Delta S(R)/4) r_*/(1-r_*)^2, proving an exterior-integrated spectral gap (G-k) is a prerequisite for (S-k); in the 4D Gaussian L_c = 4 benchmark at y = 1 (using checked L4-TREE), exact hand bounds prove width_0(pi/4) > 64/171 (> 0.374) at alpha = 1/2 up to > 15/22 (> 0.681) at alpha = 4 (all >> 0.13); soft-kernel edge window y = 1/2, alpha = 19/100 (s = 19/50) gives 0 <= Y_out(q) <= 6859/86400 < 13/32 via CITED SMALL-ALPHA but is PROVED void (action-blind, fails at y = 1, fails 5D SU(2) sign test via Y_out^(5D) <= 1/9 < 13/32 at s = 1/3, fails 4D U(1) twin). (3) PROVED (Theorem 3 U1-SW vs SU2-COMM, by hand): for every d >= 4, beta = 4y > 0, s > 0, even M' >= 4, and q = 2 pi m/M' in (0, pi), 4D/5D compact U(1) obeys 0 <= Y_out^(dD,U(1))(q) <= 4^(d-4) y <cos theta_p>_{V=I}^(12) / (cos^2(q/4) cos^2(q/8)) with no spectral gap, whereas for 4D/5D SU(2) exact non-coarse fine gauge invariance kills the (2,nu) cross-term identically on (4^(d-1)-1)/4^(d-1) of columns (63/64 in 4D, 255/256 in 5D), creating an O(beta/w(q)) bulk Proca blow-up. (4) PROVED (Theorem 4 ORD-S, by hand citing mixed-board chessboard TW-ANISO from CA-II s8.7 / row 1734 / check 1800): for every d >= 2, every even periodic rectangular torus (N_mu >= 2 even), every lowered-orientation coupling b > 0, and arbitrary other-orientation couplings beta_{rho,sigma} >= 0 (exterior integrated), mu_{12}(b, beta) >= (2b - 1 + e^(-2b))/(8b) > 1/8 for all b >= 4/5 (> 5/36 for all b >= 1; exact asymptotic ceiling 1/4 sharp for TW2 + all spin-j Link-RP via mu_* = (3/4) delta_0 + (1/4) delta_1), closing Rung SW-d and yielding via CB-S P_{4D,beta}(C_x=1) <= beta e^(-(beta-1)) exp(-int_1^beta e^(-2b)/b db) <= 0.7044, 0.1906, 0.00703 at beta = 2, 4, 8 (4D U(1) twin doubled: >= (2b - 1 + e^(-2b))/(4b) > 1/8 for b >= 2/5; 5D SU(2) identical formula and 1/8 CB-S threshold). (5) PROVED (Theorem 5 ISO-SD, verbatim exact rational LDL^T certificates, DEN = 10000, no TW2, no CUBE): from two exact N = 2 Schwinger-Dyson equations (row 1708 Lemma 1) and 8 RP/Gram blocks, isotropic SU(2) Wilson satisfies mu_{4D}(2) in [719/5003, 8123/9999] (width 0.6687 > 5 x 0.13), mu_{4D}(4) >= 1678/10001, mu_{4D}(8) >= 1684/10001, and mu_{5D}(4) >= 809/6000 in every infinite-volume limit of even cubes, and on every finite even cube N >= 18 satisfies mu_{4D}(2) >= 20365/157453 > 1/8, mu_{4D}(4) >= 23787/156955 > 1/8, mu_{4D}(8) >= 11605/78141 > 1/8 (N >= 34: mu_{5D}(4) >= 24055/190167 > 1/8). (PUR-io) remains OPEN.
