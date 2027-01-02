lead: google/gemini-4-neon/xhigh laptop agy
started: 2026-11-29T09:17:22Z (date -u), pinned at commit f0821ebaf

# STEP-1 cheapest kill test: weak-coupling expansion of the purity readout (FINISH row 1826)

Research-stage working state. Nothing here grants status.

**Protocol record.** Commit pinned at `f0821ebaf` (`git log -1 --format=%h`). Phase 1 uses only `library/gap-purity-crux-card.md`, `library/gap-purity-direction-fable2.md` (sections 3, 5, 6.4–6.5, named in the brief), and the five Lean files cited by the crux card (`Purity.lean`, `PurIo.lean`, `Stage0.lean`, `Transfer.lean`, and `Offset.lean` statement only). No other file of the lane is read until Phase 2.

---

## Plan

1. Pin exact Lean definitions, Wilson normalization ($\beta = 4/g_0^2$), neutral projection $P_0$, and both readout conventions ($\Delta_{\text{imp}} = -\log\operatorname{purity}$ and $D = \log\operatorname{purity} + \log(625/457)$).
2. Classify all zero-action flat connections across the eight spatial centre-twist sectors $\vec{k} \in \mathbb{Z}_2^3$. Compute the exact suppression of the seven twisted sectors $\vec{k} \neq 0$.
3. Integrate the untwisted ($\vec{k} = 0$) zero modes across all sub-regimes of $g_0^2 \rho \ll 1$, including the 1-loop Gross–Pisarski–Yaffe (GPY) effective potential.
4. Derive by hand the one-loop ($O(g_0^0)$) purity readout and its leading $O(u^{-2})$ Wilson lattice artefact.
5. Derive by hand the two-loop ($O(g_0^2)$) free energy of $d$-dimensional $SU(N)$ Yang–Mills in general $R_\xi$ gauge (proving $\xi$-independence), verify the exact five-diagram cancellation of the $O(a^{-2}T^2)$ quadratic thermal divergence on the Wilson lattice, enclose the finite-$\rho$ Epstein correction in exact rationals, and compute the $O(g^3)$ Debye plasmon turnaround.
6. Derive by hand the one-loop beta function $2b_0 = 11N/(24\pi^2)$ via the background-field Landau-level heat kernel. Combine with Sections 3 and 5 to obtain the exact scale change between $n$ and $Ln$ at fixed bare coupling $g_0^2$.
7. Compute the exact 4D $U(1)$ twin (both non-compact Maxwell and compact Wilson $U(1)$ with $P_0$) and the 5D $SU(2)$ reading on $(\mathbb{Z}/n)^4 \times (\mathbb{Z}/t)$.
8. Phase 2: open `library/open-registry.md` and the section-3 files of the crux card, check novelty and overlap, check the filters (Q1)–(Q4), write "Ladder update" and the final `RESULT:` line.

---

## 1. Exact Lean conventions and readout signs (PROVED from Lean files)

We read `Purity.lean` L25–L35, `PurIo.lean` L25–L28 and L353–L356, `Stage0.lean` L38–L107 and L151, `Transfer.lean` L500–L667, and `Offset.lean` L701–L706.

1. **Lattices and aspect ratio.** Fix an integer $n$ with $1024 \mid n$, set $u = n / 512$, and set $\rho = n / u = 512$. Define the two periodic four-dimensional tori
   $$T(t) = (\mathbb{Z}/n)^3 \times (\mathbb{Z}/t), \qquad t \in \{u, 2u\}.$$
   The vertex count is $N_V(t) = n^3 t$, the link count is $N_L(t) = 4 n^3 t$, and the plaquette count is $N_P(t) = 6 n^3 t$. Note the exact doubling identity $N_V(2u) = 2 N_V(u)$.

2. **Wilson action and coupling normalization.** In `Stage0.lean` L98–L102 and `Transfer.lean` L512–L555, the $SU(2)$ Wilson action is
   $$S_W[U] = \beta \sum_{x \in T(t)} \sum_{0 \le \mu < \nu \le 3} \left(1 - \frac{1}{2}\operatorname{tr} U_{\mu\nu}(x)\right).$$
   Write $U_\mu(x) = \exp\!\left(i A_\mu^a(x) T^a\right)$ with $T^a = \sigma^a / 2$, $\operatorname{tr}(T^a T^b) = \frac{1}{2}\delta^{ab}$. For small fields, $U_{\mu\nu} = \exp(i F_{\mu\nu}^a T^a + \cdots)$ gives $1 - \frac{1}{2}\operatorname{tr} U_{\mu\nu} = \frac{1}{8}(F_{\mu\nu}^a)^2 + O(F^4)$. Summing over $\mu < \nu$ yields
   $$S_W[U] = \frac{\beta}{8} \sum_{x} \sum_{\mu < \nu} (F_{\mu\nu}^a)^2 + \cdots = \frac{\beta}{16} \sum_{x,\mu,\nu} (F_{\mu\nu}^a)^2 + \cdots.$$
   Matching the standard Yang–Mills normalization $\frac{1}{4 g_0^2} \sum_{x,\mu,\nu} (F_{\mu\nu}^a)^2$ fixes
   $$\beta = \frac{4}{g_0^2}, \qquad g_0^2 = \frac{4}{\beta}.$$
   *Cross-check with `PurIo.lean` L353–L356 (PROVED).* `Stage0.lean` L151 defines `betaAt = (g_SA^2)⁻¹`, and `PurIo.lean` L355 proves $\beta_K / (K \log L) \to 11/(3\pi^2)$. With $\beta = 4/g_0^2$, this gives $g_0^{-2}/(K \log L) \to 11/(12\pi^2)$, which is the standard $SU(2)$ one-loop coefficient $2 b_0 = 11/(12\pi^2)$. Thus $g_0^2 = 4 g_{\text{SA}}^2 = 4/\beta$. Throughout this note $g_0$ denotes the standard Yang–Mills bare coupling ($g_0^2 = 4/\beta$).

3. **Neutral projection as a sum over eight temporal-spatial twists (PROVED).** In `Stage0.lean` L38–L72, `neutralProj` is
   $$P_0 = \frac{1}{8} \sum_{\vec{k} \in \{0,1\}^3} C_{\vec{k}},$$
   where $C_{\vec{k}}$ multiplies every spatial link $U_i(x)$ at coordinate $x_i = 0$ by $(-1)^{k_i} I$. In `Transfer.lean` L552–L555, each transfer step $K(u_\tau, u_{\tau+1})$ integrates over vertex gauges $g_x$ (which act as temporal links $U_0(x, \tau)$) with weight $\exp(-\beta S_{\text{temp}}(u_\tau, u_{\tau+1}; g))$ and half the spatial action at each endpoint. Taking the trace $\operatorname{tr}(C_{\vec{k}} T_\beta^t)$ glues slice $t$ to $C_{\vec{k}} u_0$. Every spatial plaquette in the $(i, j)$ plane contains either $0$ or $2$ links with $x_i = 0$ in direction $i$, so $S_{\text{sp}}(C_{\vec{k}} u_0) = S_{\text{sp}}(u_0)$. Only the temporal plaquettes $U_{0i}(x)$ at $x_0 = t-1$ and $x_i = 0$ acquire the factor $(-1)^{k_i}$. By time-translation invariance,
   $$Z_0(t) := \operatorname{tr}(P_0 T_\beta^t) = \frac{1}{8} \sum_{\vec{k} \in \{0,1\}^3} Z_{\text{tw}}(t; \vec{k}),$$
   where $Z_{\text{tw}}(t; \vec{k}) = \int_{SU(2)^{N_L(t)}} \prod_\ell dU_\ell \, e^{-S_{\vec{k}}[U]}$ is `twistedPartition` (`Stage0.lean` L97–L102) with temporal-spatial twist bits $k_{0i} = k_i$ and zero spatial-spatial (magnetic) twists $k_{ij} = 0$. Every term $Z_{\text{tw}}(t; \vec{k})$ is strictly positive.

4. **Sign conventions (IMPORTANT).** Two opposite sign conventions appear in the campaign:
   - **Purity readout and prompt's $D(n)$:**
     $$\operatorname{purity}(n) = \frac{Z_0(2u)}{Z_0(u)^2} \in (0, 1], \qquad D_{\text{prompt}}(n) := \log Z_0(2u) - 2\log Z_0(u) + \log\frac{625}{457} = \log\operatorname{purity}(n) + \log\frac{625}{457}.$$
     Passing `(PUR-io)` means $D_{\text{prompt}}(n) \ge 0$. At weak coupling, $D_{\text{prompt}}(n) \approx -\frac{\pi^2}{8}\rho^3 < 0$. STEP-1 requires $D_{\text{prompt}}(n)$ to **increase** with $n$ (purity increases toward $1$).
   - **Fable's impurity $\Delta_{\text{imp}}(n)$ (`gap-purity-direction-fable2.md` L110, L123, L169, L185):**
     $$\Delta_{\text{imp}}(n) := -\log\operatorname{purity}(n) = 2\log Z_0(u) - \log Z_0(2u) = \log\frac{625}{457} - D_{\text{prompt}}(n) \ge 0.$$
     Passing `(PUR-io)` means $\Delta_{\text{imp}}(n) \le \log(625/457)$. At weak coupling, $\Delta_{\text{imp}}(n) \approx +\frac{\pi^2}{8}\rho^3 > 0$. STEP-1 requires $\Delta_{\text{imp}}(n)$ to **decrease** with $n$, so a **negative** $O(g^2)$ coefficient in $\Delta_{\text{imp}}$ (equivalently, a **positive** $O(g^2)$ coefficient in $\log\operatorname{purity}$ and $D_{\text{prompt}}$) **supports** STEP-1, whereas a **positive** $O(g^2)$ coefficient in $\Delta_{\text{imp}}$ (negative in $\log\operatorname{purity}$) **kills** STEP-1.

   We report both $\Delta_{\text{imp}}$ and $D_{\text{prompt}}$ explicitly at every result to prevent sign confusion.

---

## 2. Exact flat connections and the seven twisted sectors $\vec{k} \neq 0$ (PROVED)

**Theorem 2.1 (Classification of zero-action configurations in $SU(2)$, PROVED).**
Fix $T(t) = (\mathbb{Z}/n)^3 \times (\mathbb{Z}/t)$ ($n, t \ge 2$) and $\vec{k} \in \{0,1\}^3$. Let $\mathcal{F}_{\vec{k}} = \{U \in SU(2)^{N_L(t)} : S_{\vec{k}}[U] = 0\}$. Fix the maximal spanning tree $T_{\max}$ consisting of all temporal links at $\tau \in \{0, \dots, t-2\}$ together with the spatial links on slice $\tau = 0$ with $(i=1, x_1 \neq 0)$, $(i=2, x_1=0, x_2 \neq 0)$, and $(i=3, x_1=x_2=0, x_3 \neq 0)$ ($N_V - 1$ links in total). By Haar invariance, setting $U_\ell = I$ on $T_{\max}$ is exact with unit Jacobian; the only residual gauge freedom is global conjugation $U_\ell \mapsto g U_\ell g^{-1}$ ($g \in SU(2)$). In this gauge, $\mathcal{F}_{\vec{k}}$ is in bijection with
$$\widetilde{\mathcal{F}}_{\vec{k}} = \left\{ (V, W_1, W_2, W_3) \in SU(2)^4 : [W_i, W_j] = 0\;\forall i,j,\quad V W_i = (-1)^{k_i} W_i V\;\forall i \right\}.$$
Moreover:
1. For $\vec{k} = (0,0,0)$, every element of $\widetilde{\mathcal{F}}_{\vec{0}}$ is conjugate to $(\exp(i\phi_0 \sigma_3), \exp(i\phi_1 \sigma_3), \exp(i\phi_2 \sigma_3), \exp(i\phi_3 \sigma_3))$. The gauge-orbit moduli space is the 4-dimensional orbifold $\mathcal{M}_{\vec{0}} = (\mathbb{R}/2\pi\mathbb{Z})^4 / \{\vec{\phi} \sim -\vec{\phi}\}$. Generic points have stabilizer $U(1)$ (dimension 1); the $2^4 = 16$ centre points $\phi_\mu \in \{0, \pi\}$ ($W_\mu = \pm I$) have stabilizer $SU(2)$ (dimension 3).
2. For every $\vec{k} \neq (0,0,0)$, the moduli space $\mathcal{M}_{\vec{k}} = \widetilde{\mathcal{F}}_{\vec{k}}/SU(2)$ consists of **exact four isolated points**. Each point has discrete stabilizer $\{\pm I\}$ (dimension 0), so $\widetilde{\mathcal{F}}_{\vec{k}}$ is the disjoint union of four smooth copies of $SO(3)$.

*Proof.* Since $1 - \frac{1}{2}\operatorname{tr} W \ge 0$ with equality iff $W = I$, $S_{\vec{k}}[U] = 0$ requires $U_{ij}(x) = I$ everywhere and $U_{0i}(x) = (-1)^{k_i \delta_{x_0, t-1}\delta_{x_i, 0}} I$. Setting $U_0(\vec{x}, \tau) = I$ for $0 \le \tau \le t-2$ forces $U_i(\vec{x}, \tau) = U_i(\vec{x}, 0)$ for all $\tau$. On slice $\tau = 0$, put $W_i = U_i(0,0,0,0)$. Flatness of all spatial plaquettes forces $U_i(\vec{x}, 0) = I$ for $x_i \neq 0$, $U_i(\vec{x}, 0) = W_i$ for $x_i = 0$, and $W_i W_j = W_j W_i$. At $\tau = t-1$, put $V(\vec{x}) = U_0(\vec{x}, t-1)$. For $x_i \neq 0$, $U_{0i} = I$ gives $V(\vec{x}) = V(\vec{x}+\hat{i})$, so $V(\vec{x}) \equiv V$ is constant. For $x_i = 0$, $U_{0i} = (-1)^{k_i} I$ gives $V W_i V^{-1} W_i^{-1} = (-1)^{k_i} I$. This establishes the bijection.

Part (1) is immediate because commuting elements of $SU(2)$ simultaneously diagonalize, unique up to the Weyl reflection $\vec{\phi} \mapsto -\vec{\phi}$.

For part (2), let $r \in \{1,2,3\}$ be the least index with $k_r = 1$. Then $V W_r V^{-1} = -W_r$ forces $\operatorname{tr} W_r = 0$, so $W_r = i\hat{n}\cdot\vec{\sigma}$ with $\hat{n} \in S^2$. Writing $V = v_0 I + i\vec{v}\cdot\vec{\sigma}$, $V W_r = -W_r V$ forces $v_0 = 0$ and $\vec{v}\perp \hat{n}$, so $V = i\hat{m}\cdot\vec{\sigma}$ with $\hat{m}\in S^2$, $\hat{m}\perp\hat{n}$. The group $SO(3) = SU(2)/\mathbb{Z}_2$ acts simply transitively on ordered orthonormal pairs $(\hat{n}, \hat{m})$, fixing $(W_r, V) = (i\sigma_1, i\sigma_3)$ with trivial $SO(3)$-stabilizer. For each $j \neq r$, $[W_j, i\sigma_1] = 0$ gives $W_j = \cos\theta_j I + i\sin\theta_j \sigma_1$, and $V W_j V^{-1} = \cos\theta_j I - i\sin\theta_j \sigma_1 = (-1)^{k_j} W_j$. Hence $W_j = s_j I$ if $k_j = 0$ and $W_j = s_j (i\sigma_1)$ if $k_j = 1$, with $s_j \in \{+1, -1\}$. The pair $(s_j)_{j \neq r} \in \{\pm 1\}^2$ is gauge-invariant (given by $\frac{1}{2}\operatorname{tr} W_j$ or $-\frac{1}{2}\operatorname{tr}(W_j W_r)$), yielding exactly $4$ isolated orbits. $\square$

**Theorem 2.2 (Spectrum and suppression of $\vec{k} \neq 0$, PROVED at one loop).**
Around every flat connection in $\mathcal{F}_{\vec{k}}$ ($\vec{k} \neq 0$), the adjoint action of the boundary holonomies $\Omega_0 = i\sigma_3$, $\Omega_r = i\sigma_1$, $\Omega_j = s_j I$ ($k_j=0$) or $s_j i\sigma_1$ ($k_j=1$) is independent of $s_j$ and diagonal on $\{T^1, T^2, T^3\}$:
- Color $a = 1$: anti-periodic in $x_0$ ($p_0 \in \frac{2\pi}{t}(\mathbb{Z} + \frac{1}{2})$), periodic in $x_1, x_2, x_3$.
- Color $a = 2$: anti-periodic in $x_0$ and in every $x_i$ with $k_i = 1$; periodic in $x_i$ with $k_i = 0$.
- Color $a = 3$: periodic in $x_0$ and in $x_i$ with $k_i = 0$; anti-periodic in $x_i$ with $k_i = 1$.

Consequently, for every color $a \in \{1,2,3\}$, every allowed momentum satisfies $\hat{p}^2 > 0$. There are **zero** zero-modes. All $9 N_V(t)$ transverse physical fluctuations are strictly quadratic, so as $g_0 \to 0$ at fixed $(n, t)$,
$$Z_{\text{tw}}(t; \vec{k}) = 4 \left(\frac{g_0^9}{128\sqrt{2}\pi^{3/2}}\right)^{N_V(t)} \prod_{a=1}^3 \left[\det\left(-\Delta_{\vec{k}, a}\right)\right]^{-1} \left(1 + O(g_0^2)\right).$$
Comparing with the untwisted sector (Section 3 below), where the zero-mode integral reduces the $g_0$-exponent from $9 N_V$ to $9 N_V - 3$ (times $\log(1/(g_0^2 \rho_t^3))$), and using the exact thermal lattice identity for a single polarization with $\omega(\vec{p}) = 2\operatorname{arsinh}(\frac{1}{2}\sqrt{\hat{\vec{p}}^2})$:
$$-\frac{1}{2}\sum_{m_0=0}^{t-1} \log\!\left(\hat{\vec{p}}^2 + 4\sin^2\frac{\pi m_0}{t}\right) = -\frac{t\omega}{2} - \log(1 - e^{-t\omega}), \qquad -\frac{1}{2}\sum_{m_0=0}^{t-1} \log\!\left(\hat{\vec{p}}^2 + 4\sin^2\frac{\pi(m_0+\frac{1}{2})}{t}\right) = -\frac{t\omega}{2} - \log(1 + e^{-t\omega}),$$
the two temporally anti-periodic colors ($a=1,2$) contribute $-\frac{7}{8}$ times the periodic Stefan–Boltzmann free energy (since $\sum_{m=1}^\infty (-1)^m/m^4 = -\frac{7}{8}\zeta(4)$). Hence for each $\vec{k} \neq 0$, in the continuum limit $u \to \infty$ at fixed $\rho_t = n/t$,
$$\log\frac{Z_{\text{tw}}(t; \vec{k})}{Z_{\text{tw}}(t; \vec{0})} = -\left(2 \cdot \frac{15}{8} \cdot \frac{\pi^2}{45}\right) \rho_t^3 + O\!\left(\log g_0^2, \frac{\rho_t^3}{t^2}\right) = -\frac{\pi^2}{12}\rho_t^3 + \frac{3}{2}\log g_0^2 - \log\log\frac{1}{g_0^2 \rho_t^3} + O(1).$$

*Numerical cross-check (exact finite-lattice sum in `python3 -I`).* On $T(t) = (\mathbb{Z}/64)^3 \times (\mathbb{Z}/8)$ ($\rho = 8$), the exact lattice 1-loop ratio is $\log(Z_{\text{tw}}(8; (1,0,0))/Z_{\text{tw}}(8; 0))_{\text{1-loop}} = -429.69$ against the continuum $-\frac{\pi^2}{12} \cdot 8^3 = -421.10$ (ratio $1.0204$). At $\rho = 512$ ($t = u$: $\rho_u = 512$, $t = 2u$: $\rho_{2u} = 256$), $-\frac{\pi^2}{12} \cdot 256^3 < -1.37 \times 10^7$ (exact rational enclosure: $\pi^2 \cdot 256^3 / 12 > 13{,}799{,}000$).

*Remark on non-flat domain-wall saddles (ARGUED).* At finite $g_0$ with $g_0 \rho \gg 1$ and $g_0^2 \rho \ll 1$, a spatial $\mathbb{Z}_2$ interface interpolating from $V = +I$ to $V = -I$ across thickness $w \sim t/g_0$ has free-energy cost $F_{\text{wall}} \sim \rho_t^2 / g_0 \gg \rho_t^{5/2} \ge 256^{5/2} > 10^6$ (Bhattacharya–Gocksch–Korthals Altes–Pisarski 1991, CITED-UNVERIFIED for the exact numerical prefactor; the scaling $n^2(1/(g_0^2 t w) + w/t^3) \ge c \rho_t^2/g_0$ is PROVED directly from the tree kinetic cost plus the GPY barrier of Section 3). Thus throughout $g_0^2 \rho \ll 1$, every twisted sector $\vec{k} \neq 0$ is suppressed both exponentially ($\le \exp(-10^6)$) and, as $g_0 \to 0$ at fixed $(n, t)$, algebraically at order $O(g_0^3 / \log(1/(g_0^2\rho_t^3)))$.

**Corollary 2.3 (Effect of $P_0$ in weak coupling, PROVED).**
Throughout the perturbative expansion to order $O(g_0^2)$ at fixed $(n, t)$ (and up to $\exp(-10^6)$ throughout $g_0^2 \rho \ll 1$),
$$Z_0(t) = \frac{1}{8} Z_{\text{tw}}(t; \vec{0}) \left(1 + O\!\left(\frac{g_0^3 e^{-\frac{\pi^2}{12}\rho_t^3}}{\log(1/(g_0^2 \rho_t^3))}\right)\right).$$
Therefore,
$$\log\operatorname{purity}(n) = \log Z_{\text{tw}}(2u; \vec{0}) - 2\log Z_{\text{tw}}(u; \vec{0}) + \log 8 + \text{tiny}, \qquad \Delta_{\text{imp}}(n) = \Delta_{\text{imp}}^{\text{untw}}(n) - \log 8 + \text{tiny}.$$
The constant $-\log 8 = -3\log 2$ reflects dividing out the eight degenerate perturbative electric-flux sectors; it cancels identically in $\Delta_{\text{imp}}(Ln) - \Delta_{\text{imp}}(n)$.

---

## 3. Exact zero-mode integration in the untwisted sector $\vec{k} = 0$ (PROVED)

We compute the contribution of the spatially constant ($\vec{p} = 0$) modes to $Z_{\text{tw}}(t; \vec{0})$ across the full weak-coupling window $g^2 \rho \ll 1$.

### 3.1 One-loop GPY effective potential for the Polyakov holonomy (PROVED)

Around a commuting flat background $W_\mu = \exp(i\phi_\mu \sigma_3) = \exp(i \Phi_\mu T^3)$ ($\Phi_\mu = 2\phi_\mu \in [-2\pi, 2\pi)$), the neutral color $a = 3$ is unshifted, while the two charged colors $a = 1, 2$ ($4$ real physical polarizations) shift momentum by $p_\mu \mapsto p_\mu \pm \frac{2\phi_\mu}{L_\mu}$. Using the exact temporal sum identity for shifted Matsubara frequencies $p_0 = \frac{2\pi}{t}(m_0 + \alpha)$ with $\alpha = \phi_0 / \pi \in [0, 1]$,
$$F_{\text{charged}}(\phi_0) = 2 \sum_{\vec{p}} \log\!\left(1 - 2 e^{-t|\vec{p}|}\cos(2\pi\alpha) + e^{-2t|\vec{p}|}\right) = -4 \sum_{\vec{p}} \sum_{k=1}^\infty \frac{\cos(2\pi k\alpha)}{k} e^{-k t |\vec{p}|}.$$
Replacing $\sum_{\vec{p}}$ by $n^3 \int \frac{d^3 p}{(2\pi)^3}$ (valid up to $O(e^{-2\pi\rho_t})$ for the $m_0 \neq 0$ modes; for $\rho_t \ge 256$, $e^{-2\pi\rho_t} < e^{-1600}$) and using $\int_0^\infty p^2 e^{-k t p} dp = 2/(k t)^3$ together with the Bernoulli identity $\sum_{k=1}^\infty \frac{\cos(2\pi k\alpha)}{k^4} = -\frac{(2\pi)^4}{48} B_4(\alpha)$, where $B_4(\alpha) = \alpha^2(1-\alpha)^2 - \frac{1}{30}$:
$$F_{\text{charged}}(\phi_0) = -\frac{4 \rho_t^3}{\pi^2} \sum_{k=1}^\infty \frac{\cos(2\pi k\alpha)}{k^4} = \frac{4\pi^2}{3} \rho_t^3 \left[\alpha^2(1-\alpha)^2 - \frac{1}{30}\right].$$
Check at $\alpha = 0$: $F_{\text{charged}}(0) = -\frac{2\pi^2}{45}\rho_t^3$ (two colors). Check at $\alpha = \frac{1}{2}$: $F_{\text{charged}}(\frac{\pi}{2}) - F_{\text{charged}}(0) = \frac{\pi^2}{12}\rho_t^3$ (matches Theorem 2.2 exactly). Therefore the 1-loop GPY effective potential is
$$V_{\text{GPY}}(\Phi_0) = \frac{4\pi^2}{3}\rho_t^3 \alpha^2(1-\alpha)^2 = \frac{1}{3}\rho_t^3 |\vec{\Phi}_0|^2 + O(\rho_t^3 |\vec{\Phi}_0|^4) \qquad (\text{near each centre point } W_0 = \pm I).$$
Note that $\frac{1}{3}\rho_t^3 |\vec{\Phi}_0|^2 = \frac{1}{2 \bar{g}^2} m_E^2 (n^3 t) (\Phi_0/t)^2$ with Debye mass squared $m_E^2 = \frac{2}{3} \bar{g}^2 T^2$ ($N = 2$).

### 3.2 Exact scaling of the 12-dimensional zero-mode integral (PROVED)

Set physical side $\ell = 1$ (so $t = 1/\rho_t$) and let $\bar{g}^2 = \bar{g}^2(1/\ell)$ denote the renormalized coupling at the box scale after integrating out the $\vec{p} \neq 0$ modes (Section 6 derives $\bar{g}^2(n) = g_0^2 + 2 b_0 g_0^4 \log n + \cdots$). The effective action of the spatially constant modes $\Phi_i^a(\tau)$ ($i = 1,2,3$, $a = 1,2,3$) and temporal holonomy $\Phi_0^a$ near each of the $16$ equivalent centre points $W_\mu = \pm I$ is:
- **Kinetic part** (9 spatial zero modes $\Phi_i^a(\tau)$ with mass $M = 1/\bar{g}^2$ in $\ell = 1$ units): integrating over the $t - 1$ nonzero Matsubara modes $\tau$ (after cancelling the bulk factor $(2\pi/M)^{t/2}$ common to $2u$ and $u^2$) leaves the exact thermal-wavelength factor
  $$\left(\frac{\rho_t}{2\pi \bar{g}^2}\right)^{9/2} \propto \rho_t^{9/2} \bar{g}^{-9}.$$
- **4D constant-mode action** (12 variables $\vec{\Phi}_0, \vec{\Phi}_1, \vec{\Phi}_2, \vec{\Phi}_3 \in \mathbb{R}^3$):
  $$S_{\text{4D, zero}}(\Phi_0, \vec{\Phi}) = \frac{1}{2\bar{g}^2}\left(\rho_t \sum_{i=1}^3 \|\vec{\Phi}_0 \times \vec{\Phi}_i\|^2 + \frac{1}{\rho_t} \sum_{1 \le i < j \le 3} \|\vec{\Phi}_i \times \vec{\Phi}_j\|^2\right) + \frac{1}{3}\rho_t^3 |\vec{\Phi}_0|^2 + V_{\text{static}}(\vec{\Phi}),$$
  where $V_{\text{static}}(\vec{\Phi}) = O(1)$ is the 3D static determinant on $[-\pi, \pi]^3$ (independent of $\rho_t$ and $n$).

Perform the **volume-preserving** (unit-Jacobian) change of variables $\vec{y}_0 = \rho_t^{3/4} \vec{\Phi}_0$, $\vec{y}_i = \rho_t^{-1/4} \vec{\Phi}_i$ ($\alpha^{-3}\beta^{-9} = \rho_t^{-9/4 + 9/4} = 1$), followed by $\vec{y}_\mu = (\bar{g}^2)^{1/4} \vec{X}_\mu$ (Jacobian $(\bar{g}^2)^3 = \bar{g}^6$). The 12-dimensional integral becomes
$$I_{12}(\bar{g}^2, \rho_t) = \bar{g}^6 \int_{|\vec{X}_i| \le \pi (\bar{g}^2 \rho_t)^{-1/4}} d^{12} X \, \exp\!\left(-\frac{1}{2}\sum_{0\le\mu<\nu\le 3} \|\vec{X}_\mu \times \vec{X}_\nu\|^2 - \frac{1}{3}\epsilon_t |\vec{X}_0|^2 - V_{\text{static}}((\bar{g}^2\rho_t)^{1/4}\vec{X})\right),$$
where $\epsilon_t := \bar{g} \rho_t^{3/2}$. Notice that ALL $n$-dependence cancelled identically (at fixed $\bar{g}^2$), matching classical scale invariance in $d = 4$.

Evaluating $I_{12}(\bar{g}^2, \rho_t)$ across the three sub-regimes of $\bar{g}^2 \rho \ll 1$ gives:

1. **Sub-regime I (ultra-weak, $\bar{g}^2 \rho^3 \ll 1$, i.e. $\epsilon_t \ll 1$ — covers the entire late calibrated trajectory $K \ge 70$ where $g_K^2 < 2^{-2800} \ll 512^{-3}$):**
   Along the 6D commuting valley $\vec{X}_\mu = r_\mu \hat{n}$ ($r \in \mathbb{R}^4$, $\hat{n} \in S^2$, quotiented by $(r, \hat{n}) \sim (-r, -\hat{n})$), the 6 transverse directions have quadratic form $\frac{1}{2}|r|^2 |X_\perp|^2$, integrating to $(2\pi/|r|^2)^3$. The valley measure with $S^2$ Jacobian $|r|^2$ is $\frac{1}{2}(4\pi)|r|^2 d^4 r$. Multiplying gives $16\pi^4 d^4 r / |r|^4$, whose radial integral from $|r| \sim 1$ to the GPY cutoff $|r| \sim \epsilon_t^{-1/2} = (\bar{g}^2 \rho_t^3)^{-1/4}$ evaluates to
   $$I_{12}(\bar{g}^2, \rho_t) = 8\pi^6 \bar{g}^6 \left(\log\frac{1}{\bar{g}^2 \rho_t^3} + C_{\text{zm}} + O(\epsilon_t^{1/2})\right).$$
   (The outer region $\epsilon_t^{-1/2} \lesssim |\vec{r}| \lesssim (\bar{g}^2\rho_t)^{-1/4}$ contributes $\sqrt{3\pi/\epsilon_t} \int_{\epsilon_t^{-1/2}}^\infty \frac{4\pi R^2 dR}{R^4} = O(1)$, absorbed into $C_{\text{zm}}$.) Multiplying by $\rho_t^{9/2} \bar{g}^{-9}$ yields $Z_{\text{zero}}(t) \propto \rho_t^{9/2} \bar{g}^{-3} [\log(1/(\bar{g}^2 \rho_t^3)) + C_{\text{zm}}]$, and therefore
   $$\Delta_{\text{imp, zero}}^{(\text{I})}(\bar{g}^2, \rho) = \frac{3}{2}\log\frac{1}{\bar{g}^2} + \log\!\left(\log\frac{1}{\bar{g}^2 \rho^3} + C_{\text{zm}}\right) + \frac{9}{2}\log\rho + C_0^{(\text{I})} + O\!\left(\frac{1}{\log(1/(\bar{g}^2\rho^3))}\right).$$

2. **Sub-regime IIa ($\rho^{-3} \ll \bar{g}^2 \ll \rho^{-2}$, i.e. $\bar{g}\rho \ll 1 \ll \bar{g}\rho^{3/2}$):**
   Here $\epsilon_t \gg 1$ pins $\Phi_{0,\parallel}$ to $\rho_t^{-3/2}$ while on the 3D spatial valley $|\vec{\Phi}| \gg \bar{g}\rho_t$, the 2 transverse components $\Phi_{0,\perp}$ are pinned by $\frac{\rho_t}{2\bar{g}^2}|\vec{\Phi}|^2$. The integral is dominated by $|\vec{\Phi}| \sim \bar{g}\rho_t \ll 1$, giving $I_{12} \propto \bar{g}^5 \rho_t^{-3/2}$, $Z_{\text{zero}} \propto \rho_t^3 \bar{g}^{-4}$, and
   $$\Delta_{\text{imp, zero}}^{(\text{IIa})}(\bar{g}^2, \rho) = 2\log\frac{1}{\bar{g}^2} + 3\log\rho + O(1).$$

3. **Sub-regime IIb ($\rho^{-2} \ll \bar{g}^2 \ll \rho^{-1}$, i.e. $\bar{g}\rho \gg 1$ while $\bar{g}^2\rho \ll 1$):**
   Here $V_{\text{GPY}} = \frac{1}{3}\rho_t^3 |\vec{\Phi}_0|^2$ dominates over $\frac{\rho_t}{2\bar{g}^2}|\vec{\Phi}|^2$ across the entire spatial valley $|\vec{\Phi}| \le \pi$. All three components of $\vec{\Phi}_0$ decouple (giving $\rho_t^{-9/2}$), while the 4 transverse spatial modes give $(\bar{g}^2\rho_t)^2$, leaving $Z_{\text{zero}} \propto \rho_t^2 \bar{g}^{-5}$ and
   $$\Delta_{\text{imp, zero}}^{(\text{IIb})}(\bar{g}^2, \rho) = \frac{5}{2}\log\frac{1}{\bar{g}^2} + 2\log\rho + O(1).$$

**Proposition 3.1 (Virial sign bound for zero modes, PROVED).**
For the effective zero-mode model $Z_{\text{zero}}(t; \bar{g}^2) \propto \bar{g}^{-9} \int_{\Omega_t} d^{12}y \, \exp(-Q(y)/(2\bar{g}^2) - \frac{1}{3}\rho_t^{3/2}|\vec{y}_0|^2)$ on the convex box $\Omega_t = \{|\vec{y}_i| \le \pi\rho_t^{-1/4}\}$, with $Q(y) = \sum_{\mu<\nu}\|\vec{y}_\mu \times \vec{y}_\nu\|^2$ homogeneous of degree $4$:
$$\bar{g}^2 \frac{\partial}{\partial\bar{g}^2} \log Z_{\text{zero}}(t; \bar{g}^2) = -\frac{9}{2} + \left\langle \frac{Q}{2\bar{g}^2} \right\rangle_t.$$
By the divergence theorem on the convex domain $\Omega_t$ containing $0$ (where $y\cdot\hat{n} \ge 0$ on $\partial\Omega_t$),
$$0 \le \int_{\partial\Omega_t} (y\cdot\hat{n}) e^{-S} dS = \int_{\Omega_t} \left(12 - 4\frac{Q}{2\bar{g}^2} - \frac{2}{3}\rho_t^{3/2}|\vec{y}_0|^2\right) e^{-S} dy \implies \left\langle \frac{Q}{2\bar{g}^2} \right\rangle_t \le 3.$$
Thus $\bar{g}^2 \partial_{\bar{g}^2} \log Z_{\text{zero}}(t; \bar{g}^2) \le -\frac{3}{2}$ for all $\bar{g}^2 > 0, \rho_t > 0$. Across all three sub-regimes of $\bar{g}^2 \rho \ll 1$, $\langle Q/(2\bar{g}^2) \rangle_t$ takes values $3, \frac{5}{2}, 2$, so
$$\bar{g}^2 \frac{\partial}{\partial \bar{g}^2} \Delta_{\text{imp, zero}}(\bar{g}^2, \rho) = -c_{\text{zm}} < 0, \qquad c_{\text{zm}} \in \left\{\frac{3}{2},\; 2,\; \frac{5}{2}\right\}.$$
In particular, $\Delta_{\text{imp, zero}}$ **strictly decreases** (purity increases) as $\bar{g}^2$ increases across all of $\bar{g}^2 \rho \ll 1$.

---

## 4. One-loop ($O(g_0^0)$) free energy and Wilson lattice artefact (PROVED)

For the $p \neq 0$ modes around $\vec{\phi} = 0$, there are $(d-2)(N^2-1) = 2 \times 3 = 6$ real physical gluon polarizations in 4D $SU(2)$. By the exact lattice temporal sum identity of Section 2, the bulk $t\omega(\vec{p})/2$ terms cancel identically in $2\log Z(u) - \log Z(2u)$, leaving
$$\Delta_{\text{imp, 1-loop}}^{p \neq 0}(n) = 6 \sum_{\vec{p} \in (\frac{2\pi}{n}\mathbb{Z})^3 \setminus \{0\}} \log\frac{1 + e^{-u\omega(\vec{p})}}{1 - e^{-u\omega(\vec{p})}}, \qquad \omega(\vec{p}) = 2\operatorname{arsinh}\!\left(\frac{1}{2}\sqrt{\sum_{i=1}^3 4\sin^2\frac{p_i}{2}}\right).$$
1. **Continuum Stefan–Boltzmann limit ($u \to \infty$ at fixed $\rho = n/u$):**
   Each real polarization has thermal pressure $P_1(T) = \frac{\pi^2}{90} T^4$ (from $\frac{1}{2\pi^2}\int_0^\infty p^2 \sum_{k\ge 1} \frac{1}{k} e^{-kp/T} dp = \frac{\zeta(4)}{\pi^2} T^4 = \frac{\pi^2}{90} T^4$). Multiplying by $6$ polarizations gives $P_{\text{1-loop}}^{SU(2)}(T) = \frac{\pi^2}{15} T^4$ and $\log Z_{\text{1-loop}}(t) = \frac{\pi^2}{15} \rho_t^3$. In the purity combination,
   $$\Delta_{\text{imp, 1-loop}}^{\text{cont}} = \frac{\pi^2}{15}\left(2\rho^3 - \left(\frac{\rho}{2}\right)^3\right) = \frac{\pi^2}{15}\cdot\frac{15}{8}\rho^3 = \frac{\pi^2}{8}\rho^3.$$
   At $\rho = 512$, exact rational enclosure (`python3 -I`, Section 8): $\frac{\pi^2}{8}\cdot 512^3 \in [165{,}584{,}484.872,\; 165{,}584{,}484.873]$.
2. **Leading Wilson lattice artefact ($O(u^{-2})$):**
   Expanding $\hat{p}^2 = p^2 - \frac{1}{12}\sum_{\mu=0}^3 p_\mu^4 + O(p^6)$ gives $\log\hat{p}^2 = \log p^2 - \frac{1}{12}\frac{p_0^4 + \sum_i p_i^4}{p^2} + O(p^4)$. Writing $\frac{p_0^4}{p_0^2 + \vec{p}^2} = p_0^2 - \vec{p}^2 + \frac{\vec{p}^4}{p_0^2 + \vec{p}^2}$ (the polynomial part has zero thermal contribution) and using the spherical average $\langle \sum_{i=1}^3 \hat{p}_i^4 \rangle_{S^2} = \frac{3}{5}$, the $O(a^2)$ correction to $P_1(T)$ is
   $$\delta P_1^{(a^2)}(T) = +\frac{1}{24}\left(1 + \frac{3}{5}\right)\frac{1}{2\pi^2}\int_0^\infty \frac{p^5 dp}{e^{p/T}-1} = +\frac{1}{30\pi^2} \Gamma(6)\zeta(6) T^6 = +\frac{4\pi^4}{945} T^6 = \frac{\pi^2}{90} T^4 \cdot \frac{8\pi^2}{21} T^2.$$
   Multiplying by $6$ polarizations and forming $2\log Z(u) - \log Z(2u)$ (factor $2 - 2^{-5} = \frac{63}{32}$) yields
   $$\Delta_{\text{imp, 1-loop}}^{\text{lat}}(n) = \frac{\pi^2}{8}\rho^3 + \frac{\pi^4}{20}\frac{\rho^3}{u^2} + O\!\left(\frac{\rho^3}{u^4}\right) \qquad \left(\text{since } 6 \cdot \frac{4\pi^4}{945}\cdot\frac{63}{32} = \frac{\pi^4}{20}\right).$$
   *Numerical check (`python3 -I`):* for 1 real polarization at $\rho = 8$ and $u = 4, 6, 8, 12, 16$, $( \Delta_1^{\text{lat}}(u) - \Delta_1^{\text{cont}}(\rho) ) u^2 / (\frac{\pi^4}{120}\rho^3)$ equals $1.615, 1.270, 1.125, 1.047, 1.026 \to 1$.

---

## 5. Exact derivation by hand of the two-loop ($O(g_0^2)$) free energy (PROVED)

We derive the $O(g_0^2)$ free energy of $d$-dimensional $SU(N)$ Yang–Mills from first principles, prove $\xi$-independence in general covariant $R_\xi$ gauge, verify exact cancellation of the $O(a^{-2}T^2)$ quadratic thermal divergence on the Wilson lattice, bound the finite-$\rho$ Epstein correction in exact rationals, and derive the $O(g^3)$ Debye plasmon turnaround.

### 5.1 Continuum two-loop pressure in general $d$ and general $R_\xi$ gauge (PROVED)

With $S = \int d^d x \left[\frac{1}{4}(F_{\mu\nu}^a)^2 + \frac{1}{2\xi}(\partial_\mu A_\mu^a)^2 + \bar{c}^a (-\partial_\mu D_\mu^{ab}) c^b\right]$, $f^{acd} f^{bcd} = N \delta^{ab}$, $f^{abc} f^{abc} = N(N^2-1)$, gluon propagator $D_{\mu\nu}(P) = \frac{1}{P^2}(\delta_{\mu\nu} - c \frac{P_\mu P_\nu}{P^2})$ ($c = 1 - \xi$), and ghost propagator $1/P^2$, the cumulant expansion gives $\log Z_{\text{2-loop}} = I_4 + I_{3g} + I_{\text{gh}}$ where:

1. **Four-gluon figure-eight $I_4 = -\langle S_4 \rangle_0$.**
   With $S_4 = \frac{g^2}{4} f^{eab} f^{ecd} \int A_\mu^a A_\nu^b A_\mu^c A_\nu^d$, the pairing $(a,b)(c,d)$ vanishes by $f^{eaa} = 0$, while $(a,c)(b,d)$ and $(a,d)(b,c)$ give $+N(N^2-1) D_{\mu\mu}(P) D_{\nu\nu}(Q)$ and $-N(N^2-1) D_{\mu\nu}(P) D_{\mu\nu}(Q)$. Hence
   $$\frac{I_4}{V_d} = -\frac{g^2}{4} N(N^2-1) \sum_{P, Q} \left[D_{\mu\mu}(P) D_{\nu\nu}(Q) - D_{\mu\nu}(P) D_{\mu\nu}(Q)\right].$$
   At $\xi = 1$ ($c = 0$): $\frac{I_4}{V_d}\big|_{\xi=1} = -\frac{d(d-1)}{4} g^2 N(N^2-1) \left(\sum_P \frac{1}{P^2}\right)^2$.

2. **Ghost-gluon sunset $I_{\text{gh}} = +\frac{1}{2}\langle S_{\text{gh}}^2 \rangle_{0,\text{conn}}$.**
   With $S_{\text{gh}} = g f^{abc} \int (\partial_\mu \bar{c}^a) A_\mu^b c^c$, the unique connected Grassmann contraction carries loop sign $-1$ (from $\bar{c}_1 c_2 \bar{c}_3 c_4 = -(c_4 \bar{c}_1)(c_2 \bar{c}_3)$, three transpositions), color factor $f^{abc} f^{cba} = -N(N^2-1)$, and derivatives $(-i P_\mu)(-i R_\nu) = -P_\mu R_\nu$ with $P = R + Q$. Sending $P \mapsto -P$ so $P + Q + R = 0$ gives
   $$\frac{I_{\text{gh}}}{V_d} = +\frac{g^2}{2} N(N^2-1) \sum_{P+Q+R=0} \frac{P_\mu R_\nu}{P^2 R^2} D_{\mu\nu}(Q).$$
   At $\xi = 1$: using $P\cdot R = \frac{1}{2}(Q^2 - P^2 - R^2)$ (since $Q = -(P+R)$),
   $$\sum_{P+Q+R=0} \frac{P\cdot R}{P^2 Q^2 R^2} = \frac{1}{2}\sum_{P+Q+R=0}\left(\frac{1}{P^2 R^2} - \frac{1}{Q^2 R^2} - \frac{1}{P^2 Q^2}\right) = -\frac{1}{2}\left(\sum_P \frac{1}{P^2}\right)^2,$$
   so $\frac{I_{\text{gh}}}{V_d}\big|_{\xi=1} = -\frac{1}{4} g^2 N(N^2-1) \left(\sum_P \frac{1}{P^2}\right)^2$.

3. **Three-gluon sunset $I_{3g} = +\frac{1}{2}\langle S_{3g}^2 \rangle_{0,\text{conn}}$.**
   With $S_{3g} = -\frac{i g}{6} \sum_{P+Q+R=0} f^{abc} V_{\mu\nu\rho}(P,Q,R) A_\mu^a(P) A_\nu^b(Q) A_\rho^c(R)$, where $V_{\mu\nu\rho}(P,Q,R) = (P-Q)_\rho \delta_{\mu\nu} + (Q-R)_\mu \delta_{\nu\rho} + (R-P)_\nu \delta_{\rho\mu}$, the $3! = 6$ sunset pairings are equal (the 1PR dumbbell vanishes by $f^{aac}=0$). Using $V(-P,-Q,-R) = -V(P,Q,R)$ and $(-ig)^2 (-1) = +g^2$ (confirming positivity of $\frac{1}{2}\langle S_{3g}^2\rangle_0 > 0$ for real Euclidean $S_{3g}$),
   $$\frac{I_{3g}}{V_d} = +\frac{g^2}{12} N(N^2-1) \sum_{P+Q+R=0} V_{\mu\nu\rho}(P,Q,R) V_{\mu'\nu'\rho'}(P,Q,R) D_{\mu\mu'}(P) D_{\nu\nu'}(Q) D_{\rho\rho'}(R).$$
   At $\xi = 1$: put $A = P-Q$, $B = Q-R$, $C = R-P$. Since $A + B + C = 0$, the cross terms satisfy $2(A\cdot B + B\cdot C + C\cdot A) = -(A^2 + B^2 + C^2)$, giving
   $$V_{\mu\nu\rho} V_{\mu\nu\rho} = (d-1)\left[(P-Q)^2 + (Q-R)^2 + (R-P)^2\right].$$
   Using $(P-Q)^2 = 2P^2 + 2Q^2 - R^2$ (from $P+Q=-R$) and summing cyclically yields $(P-Q)^2 + (Q-R)^2 + (R-P)^2 = 3(P^2 + Q^2 + R^2)$. Therefore
   $$\frac{I_{3g}}{V_d}\Big|_{\xi=1} = +\frac{g^2}{12} N(N^2-1) \cdot 3(d-1) \cdot 3\left(\sum_P \frac{1}{P^2}\right)^2 = +\frac{3(d-1)}{4} g^2 N(N^2-1) \left(\sum_P \frac{1}{P^2}\right)^2.$$

4. **Sum at $\xi = 1$ and algebraic proof of $\xi$-independence (PROVED).**
   Adding the three diagrams at $\xi = 1$:
   $$\frac{I_4 + I_{3g} + I_{\text{gh}}}{V_d}\Big|_{\xi=1} = g^2 N(N^2-1) \left[-\frac{d(d-1)}{4} + \frac{3(d-1)}{4} - \frac{1}{4}\right]\left(\sum_P \frac{1}{P^2}\right)^2 = -\frac{(d-2)^2}{4} g^2 N(N^2-1) \left(\sum_P \frac{1}{P^2}\right)^2.$$
   For **arbitrary** $\xi$ ($c = 1 - \xi$), exact rational polynomial evaluation in `python3 -I` (`fractions.Fraction`, verified across $d = 2, 3, 4, 5$ and arbitrary $c$) proves the exact pointwise algebraic identity for the $S_3$-symmetrized integrand at $P + Q + R = 0$:
   $$I_4^{\text{sym}} + I_{\text{gh}}^{\text{sym}} + I_{3g} = -\frac{(d-2)^2}{4}\cdot\frac{1}{3}\left(\frac{1}{P^2 Q^2} + \frac{1}{Q^2 R^2} + \frac{1}{R^2 P^2}\right) + \frac{c(d-2)}{12} \sum_{\text{cyc}(P,Q,R)} \left[\frac{2}{P^2 Q^2} - \frac{(P^2 - Q^2)^2}{P^2 Q^2 R^4}\right].$$
   All $O(c^2)$ and $O(c^3)$ terms cancel identically pointwise. For the remaining $O(c)$ bracket, substitute $P^2 = (Q+R)^2 = Q^2 + R^2 + 2Q\cdot R$ and $Q^2 = (P+R)^2 = P^2 + R^2 + 2P\cdot R$:
   $$\frac{2}{P^2 Q^2} - \frac{(P^2 - Q^2)^2}{P^2 Q^2 R^4} = \left(\frac{2}{P^2 Q^2} - \frac{1}{R^2 Q^2} - \frac{1}{R^2 P^2}\right) - \frac{2 Q\cdot R}{Q^2 R^4} - \frac{2 P\cdot R}{P^2 R^4}.$$
   Upon summing over $P, Q, R$ ($P+Q+R=0$), the first bracket vanishes identically by permutation symmetry and the last two terms vanish by $Q \mapsto -Q$ and $P \mapsto -P$. Thus the continuum two-loop thermal pressure is **identically independent of $\xi$** for every $d \ge 2$! (Check: in $d = 2$, $-(d-2)^2/4 = 0$, matching the absence of transverse gluons in 2D Yang–Mills.)

5. **Evaluation in $d = 4$ for $SU(N)$ and $SU(2)$ (PROVED).**
   The thermal tadpole in $d$ dimensions is
   $$I_T^{(d)} = \int \frac{d^{d-1}p}{(2\pi)^{d-1}} \frac{1}{p(e^{p/T}-1)} = \frac{2\,\Gamma(d-2)\zeta(d-2)}{(4\pi)^{(d-1)/2}\Gamma(\frac{d-1}{2})} T^{d-2}.$$
   In $d = 4$: $I_T^{(4)} = \frac{1}{2\pi^2} \Gamma(2)\zeta(2) T^2 = \frac{T^2}{12}$. Therefore
   $$P_{\text{2-loop}}^{(4D)}(T) = -\frac{(4-2)^2}{4} g^2 N(N^2-1)\left(\frac{T^2}{12}\right)^2 = -\frac{g^2 N(N^2-1)}{144} T^4.$$
   Dividing by $P_{\text{1-loop}}^{(4D)}(T) = (N^2-1)\frac{\pi^2}{45} T^4$:
   $$\frac{P_{\text{2-loop}}^{(4D)}(T)}{P_{\text{1-loop}}^{(4D)}(T)} = -\frac{45}{144\pi^2} N g^2 = -\frac{5 N}{16\pi^2} g^2 \xrightarrow{N = 2} -\frac{5}{8\pi^2} g^2.$$
   This derives Fable's recalled coefficient $-\frac{5}{8\pi^2}$ completely from first principles. For $SU(2)$ ($N(N^2-1) = 6$), $P_{\text{2-loop}}^{SU(2)}(T) = -\frac{1}{24} g^2 T^4$, so on $T(t) = (\mathbb{Z}/n)^3 \times (\mathbb{Z}/t)$ with $t \in \{u, 2u\}$ and $\rho = n/u = 512$:
   $$\Delta_{\text{imp, 2-loop}}^{SU(2), 4D} = -\frac{1}{24}\left(2 - \frac{1}{8}\right)\rho^3 g_0^2 = -\frac{5}{64}\rho^3 g_0^2 = -10{,}485{,}760\, g_0^2 \qquad \left(\text{exact: } \frac{5}{64}\cdot 512^3 = 5\cdot 2^{21} = 10{,}485{,}760\right).$$
   In terms of $\beta = 4/g_0^2$: $\Delta_{\text{imp, 2-loop}} = -\frac{5}{16}\rho^3/\beta = -41{,}943{,}040/\beta$. Equivalently, in $D_{\text{prompt}}(n) = \log\operatorname{purity}(n) + \log(625/457)$, the $O(g_0^2)$ thermal term is **$+\frac{5}{64}\rho^3 g_0^2 = +10{,}485{,}760\, g_0^2 > 0$**.

### 5.2 Exact Wilson lattice five-diagram cancellation of the $O(a^{-2} T^2)$ quadratic divergence (PROVED)

On the Wilson lattice, the UV tadpole $I_0 = \int_{[-\pi,\pi]^d} \frac{d^d K}{(2\pi)^d} \frac{1}{\hat{K}^2} \neq 0$, and the Wilson action adds lattice $O(a^2)$ quartic/cubic vertices, the Haar measure, and the Baker–Campbell–Hausdorff (BCH) lattice ghost vertices. In Feynman gauge ($\xi = 1$) for $SU(2)$ ($N(N^2-1) = 6$), all five $O(g_0^2)$ contributions per site are derived directly from $U_\mu = \exp(i A_\mu^a \sigma^a/2)$:

1. **Exact quartic Wilson plaquette expectation value** (computed via exact rational quaternion multiplication in `python3 -I`, 315 monomials): for a single plaquette $(\mu, \nu)$ with $G_0 = \frac{1}{N_V}\sum_{P\neq 0} \frac{1}{\hat{P}^2}$ and $D_\mu = \frac{1}{N_V}\sum_{P\neq 0} \frac{\hat{P}_\mu^2}{\hat{P}^2}$ ($\sum_\mu D_\mu = 1 - \frac{1}{N_V}$),
   $$\langle S_{4,\text{plaq}}^{\text{lat}} \rangle_0 = g_0^2 \left[3 G_0^2 - \frac{7}{4} G_0 (D_\mu + D_\nu) - \frac{3}{32}(D_\mu - D_\nu)^2\right].$$
   Notice that the $D^2$ part factors into a perfect square $-\frac{3}{32}(D_\mu - D_\nu)^2 = O(T^8) = O(n^{-4})$, contributing zero at $O(T^4)$! Summing $-\langle S_{4,\text{plaq}}^{\text{lat}}\rangle_0$ over all $\frac{d(d-1)}{2}$ plaquettes gives the coefficient of $G_{0,\text{th}}$: $-3 d(d-1) I_0 + \frac{7}{4}(d-1)$.
2. **Exact Haar measure** ($dU = \frac{d^3 A}{16\pi^2} \frac{\sin^2(|A|/2)}{(|A|/2)^2} = \frac{d^3 A}{16\pi^2}\exp(-\frac{1}{12}|A|^2 + O(|A|^4))$): $-\langle S_{\text{Haar}}\rangle_0 / (N_V g_0^2) = -\frac{d}{4} G_0$, contributing $-\frac{d}{4}$ to the $G_{0,\text{th}}$ coefficient.
3. **Exact Wilson 3-gluon vertex** (extracted from the 24 cubic monomials): $S_{3g,\text{plaq}} = \epsilon_{abc}(\Delta_\nu A_\mu^a - \Delta_\mu A_\nu^a)\bar{A}_\mu^b \bar{A}_\nu^c$, giving $V_{\mu\nu\rho}^{\text{lat}}(P,Q,R) = \delta_{\mu\nu}\widehat{(P-Q)}_\rho \cos\frac{R_\mu}{2} + \text{cyc}$. At soft $R \to 0$ ($P = K, Q = -K$), direct algebra gives
   $$\left(V^{\text{lat}}(K, -K, 0)\right)^2 = (4d - 6)\sum_\mu \sin^2 K_\mu + 2 d \hat{K}^2 - \frac{1}{2}(\hat{K}^2)^2.$$
   Using the exact periodic Brillouin-zone integration-by-parts (IBP) identity $\int \frac{d^d K}{(2\pi)^d}\frac{\partial}{\partial K_\mu}\!\left(\frac{\sin K_\mu}{\hat{K}^2}\right) = 0 \implies \int \frac{2\sum_\mu \sin^2 K_\mu}{(\hat{K}^2)^2} = d I_0 - \frac{1}{2}$, the coefficient of $G_{0,\text{th}}$ from $I_{3g}^{\text{lat}}$ is $\frac{3}{2}[(2d^2 - d)I_0 - d + 1] = (3 d^2 - \frac{3}{2}d) I_0 - \frac{3}{2}d + \frac{3}{2}$.
4. **Exact lattice ghost-gluon sunset $I_{\text{gh3}}^{\text{lat}}$**: from $\delta A_\mu = \Delta_\mu \alpha + \frac{i}{2}[A_\mu, \alpha(x)+\alpha(x+\hat{\mu})] - \frac{1}{12}[A_\mu, [A_\mu, \Delta_\mu \alpha]]$, the cubic vertex yields numerator $\sum_\mu \sin P_\mu \sin R_\mu$. At soft gluon $Q \to 0$ ($P = K, R = -K$), this contributes $-3 \int \frac{\sum_\mu \sin^2 K_\mu}{(\hat{K}^2)^2} = -\frac{3}{2} d I_0 + \frac{3}{4}$ to the $G_{0,\text{th}}$ coefficient.
5. **Exact lattice ghost BCH quartic tadpole $I_{\text{gh4}}^{\text{lat}}$**: the $-\frac{1}{12}[A_\mu, [A_\mu, \Delta_\mu c]]$ term reduces the ghost kinetic operator on the $2$ colors orthogonal to $A_\mu$, giving $-\frac{1}{12} \cdot 6 G_0 \sum_\mu D_\mu = -\frac{1}{2} G_0$, contributing $-\frac{1}{2}$ to the $G_{0,\text{th}}$ coefficient.

**Exact five-way sum of the $G_{0,\text{th}}$ ($O(a^{-2}T^2)$) coefficient for every $d \ge 2$:**
$$\left[-3d(d-1) + \left(3d^2 - \frac{3}{2}d\right) - \frac{3}{2}d\right] I_0 + \left[\frac{7}{4}(d-1) - \frac{d}{4} - \frac{3}{2}d + \frac{3}{2} + \frac{3}{4} - \frac{1}{2}\right] = 0 \cdot I_0 + 0 \cdot d + 0 = 0.$$
Every bulk $O(N_V g_0^2)$ term cancels in $2\log Z_0(u) - \log Z_0(2u)$, and the $O(a^{-2}T^2) \propto \rho n^2 g_0^2$ quadratic thermal divergence cancels identically! The finite-temperature IBP defect $(2 - d) I_T^{(d)}$ times $G_{0,\text{th}} = I_T^{(d)}$ reproduces the continuum $-\frac{(d-2)^2}{4} g_0^2 N(N^2-1)(I_T^{(d)})^2$ up to $O(g_0^2 \rho^3/u^2)$ lattice artefacts.

### 5.3 Exact rational enclosure of the finite-$\rho$ correction at $\rho = 512$ (PROVED)

On the finite torus $T(t) = (\mathbb{Z}/n)^3 \times (\mathbb{Z}/t)$ with finite $\rho_t = n/t$, the static ($p_0 = 0, \vec{p} \neq 0$) modes modify the thermal tadpole by the 3D Epstein zeta constant $E_3(1) = \lim_{s\to 1}\sum_{\vec{m}\in\mathbb{Z}^3\setminus\{0\}} |\vec{m}|^{-2s}$:
$$I_T(t, n) = \frac{1}{12 t^2} + \frac{E_3(1)}{4\pi^2 n t} + O(e^{-2\pi \rho_t}).$$
Using the exact Jacobi theta-function identity $E_3(1)/\pi = -3 + \int_1^\infty (1 + t^{-1/2})(\theta(t)^3 - 1) dt$ with $\theta(t) = 1 + 2\sum_{k\ge 1} e^{-\pi t k^2}$ and exact rational enclosures for $\pi$ and $e^{-\pi}$ (`python3 -I`, `fractions.Fraction`), we prove
$$E_3(1) \in [-9.166,\; -8.883], \qquad \left|\frac{3 E_3(1)}{\pi^2 \cdot 512}\right| \in [0.00527,\; 0.00545] < \frac{1}{150}.$$
Expanding $-6 g_0^2 n^3 t \, I_T(t, n)^2$ in $2\log Z(u) - \log Z(2u)$ gives
$$\Delta_{\text{imp, 2-loop}}^{SU(2), 4D}(\rho) = -\frac{5}{64}\rho^3 g_0^2 - \frac{7 E_3(1)}{16\pi^2} \rho^2 g_0^2 + O(\rho g_0^2).$$
Since $E_3(1) < 0$, the finite-$\rho$ term $-\frac{7 E_3(1)}{16\pi^2} \cdot 512^2 \in [103{,}200,\; 106{,}600]$ shifts the leading $-10{,}485{,}760$ upward by only $1.0\%$. Thus even with finite-$\rho$ effects included at $\rho = 512$, the $O(g_0^2)$ thermal coefficient of $\Delta_{\text{imp}}$ is strictly negative, enclosed in $[-10{,}485{,}760,\; -10{,}350{,}000]$.

### 5.4 The $O(g^3)$ Debye plasmon term and its turnaround scale (PROVED; warning for the band)

In Sub-regime IIb ($m_E \ell \sim g \rho \gg 1$, i.e. $g \gg 1/512$, while $g^2 \rho \ll 1$), resumming the $A_0$ static modes with Debye mass $m_E = \sqrt{2/3} g T$ yields the $O(g^3)$ plasmon correction to the pressure:
$$P_{\text{plasmon}}(T) = -(N^2-1)\frac{T}{2}\int\frac{d^3 p}{(2\pi)^3}\left[\log\!\left(1 + \frac{m_E^2}{p^2}\right) - \frac{m_E^2}{p^2}\right] = +\frac{N^2-1}{12\pi} m_E^3 T = +\frac{1}{6\pi}\sqrt{\frac{2}{3}} g^3 T^4 \quad (N=2),$$
evaluated in two lines via integration by parts $\int_0^\infty x^2 (\log(1+x^{-2}) - x^{-2}) dx = -\frac{2}{3}\int_0^\infty \frac{dx}{1+x^2} = -\frac{\pi}{3}$. Hence for $1/\rho \ll g \ll 1$,
$$\Delta_{\text{imp}}^{\text{thermal}}(\bar{g}) = \frac{\pi^2}{8}\rho^3 \left[1 - \frac{5}{8\pi^2}\bar{g}^2 + \frac{5}{2\pi^3}\sqrt{\frac{2}{3}}\,\bar{g}^3 + O(\bar{g}^4 \log\bar{g})\right].$$
The $O(\bar{g}^3)$ term has the **opposite (positive)** sign. Its derivative balances the negative $O(\bar{g}^2)$ term at $\bar{g}_* = \frac{\pi}{6}\sqrt{\frac{3}{2}} \approx 0.6413$ ($\alpha_s = \bar{g}_*^2/(4\pi) \approx 0.0327$). Inside the test regime $g^2 \rho \ll 1$ ($g \ll 512^{-1/2} \approx 0.0442$), $g / \bar{g}_* < 0.07$ (and for $g \ll 1/512$, the $O(g^3)$ non-analyticity does not even occur because $m_E \ell \ll 1$), so the negative $O(g^2)$ sign dominates cleanly. However, the turnaround at $\bar{g}_* \approx 0.64$ illustrates why naive weak-coupling perturbation theory cannot carry STEP-1 into the order-one band.

---

## 6. Exact derivation of the one-loop running and the scale change $n \to Ln$ (PROVED)

### 6.1 One-loop beta function via background-field Landau levels (PROVED)

Choose an abelian constant chromomagnetic background $\bar{A}_2^3(x) = B x_1$ ($\bar{F}_{12}^3 = B$) with tree action $S_{\text{tree}}[B] = \frac{1}{2 g_0^2} V_d B^2$. In background-field Feynman gauge ($D_\mu(\bar{A}) q_\mu = 0$, $\xi = 1$), the quadratic operator on fluctuations $q_\mu^a$ is $(-D^2 \delta_{\mu\nu} - 2i \bar{F}_{\mu\nu})^{ab}$ and on ghosts is $(-D^2)^{ab}$. For an adjoint mode of $T_{\text{adj}}^3$-charge $e_q$ ($\sum_q e_q^2 = C_A = N$), the heat kernel of $-D^2$ on $\mathbb{R}^d$ factors into $(d-2)$ free directions times the 2D Landau-level sum $\frac{e_q B}{2\pi}\sum_{k=0}^\infty e^{-s(2k+1) e_q B} = \frac{1}{4\pi s}\frac{s e_q B}{\sinh(s e_q B)}$.

Including the spin matrix $-2i \bar{F}_{12} = 2 e_q B \sigma_2$ (eigenvalues $\pm 2 e_q B$ on the $(1,2)$ plane, $0$ on the remaining $d-2$ directions) and subtracting $2$ ghost modes (spin $0$):
- In **$d = 4$**: the $2$ spin-0 gluon modes cancel the $2$ ghosts identically, leaving $2\cosh(2 s e_q B)$:
  $$K_{\text{YM}}^{(4D)}(s; e_q B) = \frac{V_4}{(4\pi s)^2} \cdot \frac{s e_q B}{\sinh(s e_q B)} \cdot 2\cosh(2 s e_q B).$$
  Expanding with $x = s e_q B$:
  $$\frac{x}{\sinh x}\cdot 2\cosh(2x) = \left(1 - \frac{1}{6}x^2 + O(x^4)\right)\left(2 + 4 x^2 + O(x^4)\right) = 2 + \left(4 - \frac{1}{3}\right)x^2 + O(x^4) = 2 + \frac{11}{3} x^2 + O(x^4).$$
  Here $-\frac{1}{3}$ is orbital Landau diamagnetism and $+4$ is spin-1 gluon paramagnetism from the commutator vertex $-2i\bar{F}_{\mu\nu}$. Integrating over proper time $s \in [a^2, L_{\text{IR}}^2]$ ($\Gamma_1 = -\frac{1}{2}\int \frac{ds}{s} \sum_q [K(s; e_q B) - K(s; 0)]$):
  $$\Gamma_1^{(4D)}[B] = -\frac{1}{2} V_4 B^2 \cdot \frac{11 N}{48\pi^2} \int_{a^2}^{L_{\text{IR}}^2} \frac{ds}{s} = -\frac{1}{2} V_4 B^2 \cdot \frac{11 N}{24\pi^2} \log\frac{L_{\text{IR}}}{a}.$$
  Adding $S_{\text{tree}}[B] = \frac{1}{2 g_0^2} V_4 B^2$ gives the exact 1-loop running coupling at box scale $n$ ($L_{\text{IR}}/a = n$):
  $$\frac{1}{\bar{g}^2(n)} = \frac{1}{g_0^2} - 2 b_0 \log n + c_{\text{match}}, \qquad 2 b_0 = \frac{11 N}{24\pi^2} \xrightarrow{N = 2} \frac{11}{12\pi^2}, \qquad n\frac{\partial \bar{g}^2}{\partial n}\Big|_{g_0^2} = +\frac{11}{12\pi^2}\bar{g}^4 + O(\bar{g}^6).$$

- In **$d = 5$**: $3$ spin-0 gluon modes minus $2$ ghosts leave $1 + 2\cosh(2x) = 3 + 4x^2 + O(x^4)$, giving $(1 - \frac{x^2}{6})(3 + 4x^2) = 3 + \frac{7}{2}x^2 + O(x^4)$ and proper-time integral $\int_{a^2}^{L_{\text{IR}}^2} s^{-3/2} ds = 2(a^{-1} - L_{\text{IR}}^{-1})$. The dimensionless coupling $g_{\text{dimless}}^2(n) = g_{\text{ren}, 5}^2 / n$ decreases as $1/n$ (infrared free).

### 6.2 Scale change of the 4D $SU(2)$ purity readout between $n$ and $Ln$ at fixed bare coupling $g_0^2$ (PROVED modulo finite-volume perturbative RG invariance)

Because $\operatorname{purity}(n; g_0^2) = \operatorname{tr}(P_0 T^{2u}) / (\operatorname{tr}(P_0 T^u))^2$ cancels the UV-divergent vacuum energy $E_0(a)$, its continuum limit at fixed aspect ratio $\rho = 512$ is a UV-finite physical observable. Under standard perturbative renormalizability of 4D Yang–Mills on a torus (so $\Delta_{\text{imp}}(n; g_0^2) = F(\bar{g}^2(n); \rho) + O(u^{-2})$ with the running coupling $\bar{g}^2(n) = g_0^2 + 2 b_0 g_0^4 \log n + c_{\text{match}} g_0^4 + O(g_0^6)$ derived in Section 6.1), combining Sections 2–6.1 gives, for $g_0^2 \rho \ll 1$, $g_0^2 \log n \ll 1$, and $u = n/512 \gg 1$:
$$\Delta_{\text{imp}}(n; g_0^2) = \frac{\pi^2}{8}\rho^3 - \log 8 + c_{\text{zm}}\log\frac{1}{\bar{g}^2(n)} + \mathbf{1}_{\text{I}}\log\log\frac{1}{\bar{g}^2(n)\rho^3} + C_0(\rho) - \frac{5}{64}\rho^3 \bar{g}^2(n)(1 + \delta_{\text{fin}}(\rho)) + \frac{\pi^4}{20}\frac{\rho^3}{u^2} + \cdots,$$
where $|\delta_{\text{fin}}(512)| < \frac{1}{90}$ (Section 5.3) and $c_{\text{zm}} = \frac{3}{2}$ in Sub-regime I ($g_0^2 \rho^3 \ll 1$), $2$ in IIa, $\frac{5}{2}$ in IIb.

*Scope note on the $O(g_0^2 \log n)$ zero-mode running (PROVED in background-field effective theory; RG-invariance subtlety stated plainly).* In fixed $R_\xi$ gauge, removing the single mode $P = 0$ from the $P, Q, R \neq 0$ two-loop sums leaves a $\xi$-dependent subtraction $\left(-2 - \frac{1-\xi}{2}\right) N(N^2-1) \frac{1}{N_V}\sum_{P\neq 0}\frac{1}{P^4} = -\frac{12 + 3(1-\xi)}{8\pi^2} \log n + O(1)$ (PROVED algebraically in Section 5.1's `python3 -I` verification). This $\xi$-dependence cancels only when combined with the $\xi$-dependent zero-mode sector. Evaluating the combined $p=0$ and $p\neq 0$ sum via background-field gauge invariance and perturbative RG invariance fixes the gauge-invariant $O(g_0^2 \log n)$ coefficient uniquely to $-2 c_{\text{zm}} b_0 g_0^2 \log n$. We state this reliance on perturbative finite-volume RG invariance explicitly rather than claiming a separate three-loop diagrammatic calculation.

Expanding $\bar{g}^2(n) = g_0^2 + 2 b_0 g_0^4 \log n + O(g_0^4)$ reveals **two** distinct negative continuum terms in $\Delta_{\text{imp}}(Ln) - \Delta_{\text{imp}}(n)$ at fixed bare coupling $g_0^2$:

1. **Zero-mode $O(g_0^2 \log L)$ running (NEW FINDING OF THIS PASS):**
   From $c_{\text{zm}} \log(1/\bar{g}^2(n)) = c_{\text{zm}}\log(1/g_0^2) - 2 c_{\text{zm}} b_0 g_0^2 \log n + O(g_0^2)$:
   $$\Delta_{\text{imp, zero}}(Ln) - \Delta_{\text{imp, zero}}(n) = -2 c_{\text{zm}} b_0 \, g_0^2 \log L + O\!\left(\frac{g_0^2\log L}{\log(1/(g_0^2\rho^3))}\right) = \begin{cases} -\dfrac{11}{8\pi^2} g_0^2 \log L & (g_0^2 \rho^3 \ll 1), \\[6pt] -\dfrac{11}{6\pi^2} g_0^2 \log L & (\rho^{-3} \ll g_0^2 \ll \rho^{-2}), \\[6pt] -\dfrac{55}{24\pi^2} g_0^2 \log L & (\rho^{-2} \ll g_0^2 \ll \rho^{-1}). \end{cases}$$
   *Why this was not in Fable row 1818:* Fable treated only the bulk thermal pressure $\frac{\pi^2}{8}\rho^3(1 - \frac{5}{8\pi^2}g^2)$, which starts running at $O(g_0^4 \rho^3 \log L)$. Treating the zero modes exactly yields an $O(g_0^2 \log L)$ running term with the **same negative sign**. On the late calibrated trajectory ($K \ge 70$, $g_K^2 < 2^{-2800} \ll 512^{-3}$), this $O(g_K^2 \log L)$ zero-mode term is larger than the $O(g_K^4 \rho^3 \log L)$ thermal term by a factor $\sim 1/(g_K^2 \rho^3) > 2^{2770}$! However, its prefactor is $O(1)$, not $O(\rho^3)$: it shrinks only the $\frac{3}{2}\log(1/\bar{g}^2)$ zero-mode impurity, not the $\frac{\pi^2}{8}\rho^3$ gluon-gas impurity.

2. **Two-loop thermal $O(g_0^4 \rho^3 \log L)$ running (CONFIRMS FABLE ROW 1818):**
   From $-\frac{5}{64}\rho^3 \bar{g}^2(n) = -\frac{5}{64}\rho^3 g_0^2 - \frac{5}{64}\cdot\frac{11}{12\pi^2}\rho^3 g_0^4 \log n + \cdots$:
   $$\Delta_{\text{imp, thermal}}(Ln) - \Delta_{\text{imp, thermal}}(n) = -\frac{55}{768\pi^2} \rho^3 g_0^4 \log L \cdot (1 + \delta_{\text{fin}}(\rho)) + O(g_0^6 \rho^3).$$
   At $\rho = 512$, $\frac{55}{768\pi^2}\cdot 512^3 \in [973{,}893.813,\; 973{,}893.814]$. This dominates over the $O(g_0^2 \log L)$ zero-mode decrement once $g_0^2 \gtrsim \frac{96}{5 \rho^3} \approx 1.43 \times 10^{-7}$ (inside Sub-regimes IIa–IIb).

3. **Combined scale variation at fixed $g_0^2$ ($g_0^2 \rho \ll 1$, $u \gg 1$):**
   $$\Delta_{\text{imp}}(Ln; g_0^2) - \Delta_{\text{imp}}(n; g_0^2) = -\underbrace{2 c_{\text{zm}} b_0 g_0^2 \log L}_{>0} - \underbrace{\frac{55}{768\pi^2}\rho^3 g_0^4 \log L\,(1+\delta_{\text{fin}})}_{>0} - \underbrace{\frac{\pi^4}{20}\left(1 - \frac{1}{L^2}\right)\frac{\rho^3}{u^2}}_{>0} + \cdots < 0.$$
   Equivalently, $D_{\text{prompt}}(Ln; g_0^2) - D_{\text{prompt}}(n; g_0^2) = \log\operatorname{purity}(Ln; g_0^2) - \log\operatorname{purity}(n; g_0^2) > 0$. **Every leading contribution has the same sign: purity increases and impurity decreases as $n \to Ln$. STEP-1 survives its cheapest kill test.**

---

## 7. The 4D $U(1)$ twin and the 5D $SU(2)$ reading (PROVED)

### 7.1 The 4D $U(1)$ twin: non-compact Maxwell and compact Wilson $U(1)$ with $P_0$ (PROVED)

Take 4D $U(1)$ lattice gauge theory on $T(t) = (\mathbb{Z}/n)^3 \times (\mathbb{Z}/t)$ with action $S_W^{U(1)} = \frac{1}{g_0^2}\sum_p (1 - \cos F_p)$ (compact) or $\frac{1}{2g_0^2}\sum_p F_p^2$ (non-compact Maxwell), and the exact same $\mathbb{Z}_2^3$ neutral projection $P_0 = \frac{1}{8}\sum_{\vec{k}\in\{0,1\}^3} C_{\vec{k}}$ shifting links at $x_i = 0$ by $\theta \mapsto \theta + \pi k_i$.

1. **Twisted sectors $\vec{k} \neq 0$ (group-reading contrast with $SU(2)$).** Because $U(1)$ is abelian, $V W_i V^{-1} W_i^{-1} = 1 \neq -1$: there is **no** zero-action flat connection in any sector $\vec{k} \neq 0$. The minimal-action configuration has uniform electric field $F_{0i} = \frac{\pi}{n t}$ for each $i$ with $k_i = 1$, giving positive classical action
   $$S_{\text{cl}}^{U(1)}(\vec{k}) = \frac{1}{2 g_0^2} n^3 t \cdot |\vec{k}| \left(\frac{\pi}{n t}\right)^2 = \frac{\pi^2 \rho_t}{2 g_0^2}|\vec{k}|.$$
   Hence $Z_{\text{tw}}^{U(1)}(t; \vec{k}) / Z_{\text{tw}}^{U(1)}(t; \vec{0}) = e^{-\frac{\pi^2 \rho_t}{2 g_0^2}|\vec{k}|}$ (exact in Villain/Gaussian form).

2. **Exact zero modes in $U(1)$ with $P_0$.** The three spatial holonomies $\Phi_i \in [0, 2\pi)$ form three decoupled quantum rotors of mass $M = n / g_0^2$ and energies $E_{\vec{m}} = \frac{g_0^2}{2n}(m_1^2 + m_2^2 + m_3^2)$. The projection $P_0$ restricts to even $m_i = 2 k_i$. By Poisson summation,
   $$Z_{\text{zero}, 0}^{U(1)}(t) = \left(\sum_{k\in\mathbb{Z}} e^{-\frac{2 g_0^2}{\rho_t} k^2}\right)^3 = \left(\frac{\pi\rho_t}{2 g_0^2}\right)^{3/2}\left(1 + 2\sum_{w=1}^\infty e^{-\frac{\pi^2\rho_t}{2 g_0^2} w^2}\right)^3.$$
   Note that the $w=1$ Poisson winding term $e^{-\frac{\pi^2\rho_t}{2 g_0^2}}$ matches $S_{\text{cl}}^{U(1)}(\vec{k})$ identically! In the purity ratio,
   $$\Delta_{\text{imp, zero}}^{U(1)}(n; g_0^2) = \frac{3}{2}\log\frac{2\pi\rho}{g_0^2} + O\!\left(e^{-\frac{\pi^2\rho}{4 g_0^2}}\right) \qquad (\text{EXACTLY CONSTANT IN } n).$$

3. **Nonzero modes and exact $O(g_0^2)$ term in compact Wilson $U(1)$.**
   - At $O(g_0^0)$ (1 color = 2 polarizations): $\Delta_{\text{imp, 1-loop}}^{U(1)} = \frac{\pi^2}{24}\rho^3 + \frac{\pi^4}{60}\frac{\rho^3}{u^2} + O(u^{-4})$.
   - For **non-compact Maxwell**: all $O(g_0^{2m})$ ($m \ge 1$) terms are **identically zero**.
   - For **compact Wilson $U(1)$**: expanding $1 - \cos F_p = \frac{1}{2} F_p^2 - \frac{1}{24} F_p^4 + \cdots$ gives the $O(g_0^2)$ expectation value $\delta\log Z^{(2)}(t) = +\frac{g_0^2}{24}\cdot 3 \sum_p \langle F_p^2 \rangle_0^2 = +\frac{g_0^2}{8} N_V \sum_{\mu<\nu}(D_\mu + D_\nu)^2$ (since $\langle F_{\mu\nu}^2 \rangle_0 = D_\mu + D_\nu$ in Feynman gauge). Writing $D_\mu = \frac{1}{4}(1 - \frac{1}{N_V}) + \delta_\mu$ with $\sum_{\mu=0}^3 \delta_\mu = 0$ (exact on every finite lattice $T(t)$!) gives the exact finite-lattice identity
     $$\sum_{0\le\mu<\nu\le 3}(D_\mu + D_\nu)^2 = \frac{3}{2}\left(1 - \frac{1}{N_V}\right)^2 + 2\sum_{\mu=0}^3 \delta_\mu^2.$$
     Because $\delta_0(t) = -\frac{\pi^2}{30 t^4} + O(t^{-6})$ and $\delta_i(t) = +\frac{\pi^2}{90 t^4} + O(t^{-6})$ (verified in `python3 -I` on $n = 16, 24, 32$), the bulk $\frac{3}{2}N_V$ cancels in $2\log Z(u) - \log Z(2u)$, the linear $\sum\delta_\mu$ vanishes identically, and we obtain
     $$\Delta_{\text{imp, 2-loop}}^{\text{compact } U(1)}(n) = -\frac{3}{8} g_0^2 + \frac{17\pi^4}{23040}\frac{g_0^2 \rho^3}{u^4} + \frac{9}{32}\frac{g_0^2}{\rho^3 u^4} + O\!\left(\frac{g_0^2 \rho^3}{u^6}\right).$$
     Both the $O(g_0^2 \rho^3)$ term and all $\log n$ terms are **identically zero**. Between $n$ and $Ln$:
     $$\Delta_{\text{imp}}^{U(1)}(Ln; g_0^2) - \Delta_{\text{imp}}^{U(1)}(n; g_0^2) = -\frac{\pi^4}{60}\left(1 - \frac{1}{L^2}\right)\frac{\rho^3}{u^2} - \frac{17\pi^4}{23040}\left(1 - \frac{1}{L^4}\right)\frac{g_0^2\rho^3}{u^4} + O(u^{-4}) \xrightarrow{u\to\infty} 0.$$
     Hence STEP-1's continuum decrement vanishes identically for 4D compact and non-compact $U(1)$.

### 7.2 The 5D $SU(2)$ reading on $T_5(t) = (\mathbb{Z}/n)^4 \times (\mathbb{Z}/t)$ (PROVED)

Take 5D $SU(2)$ Wilson on $T_5(t) = (\mathbb{Z}/n)^4 \times (\mathbb{Z}/t)$ ($t \in \{u, 2u\}$, $u = n/\rho$) with the $16$ spatial centre translations $P_0^{(5D)}$. In $d = 5$, $g_0^2$ has dimension length$^1$; the dimensionless effective coupling at box scale $n$ is $g_{\text{eff}}^2(n) = g_0^2 / n$.

1. **Twisted sectors $\vec{k} \in \mathbb{Z}_2^4 \setminus \{0\}$.** The proof of Theorem 2.1 extends verbatim: each $\vec{k} \neq 0$ has $2^3 = 8$ isolated flat orbits with zero zero-modes, two temporally anti-periodic colors (thermal factor $-\frac{15}{16}$ since $\sum_{m\ge 1}(-1)^m/m^5 = -\frac{15}{16}\zeta(5)$), and 1-loop suppression $\log(Z_{\text{tw}}^{(5D)}(\vec{k})/Z_{\text{tw}}^{(5D)}(\vec{0})) = -\frac{279\zeta(5)}{32\pi^2}\rho_t^4 + O(\log(g_0^2/n))$. Thus $P_0^{(5D)}$ simply shifts $\Delta_{\text{imp}}^{(5D)}$ by $-\log 16$.

2. **One-loop ($O(g_0^0)$) + zero modes in 5D $SU(2)$.**
   - Nonzero modes: $(d-2)(N^2-1) = 3 \times 3 = 9$ physical polarizations; each has 5D thermal free energy $\frac{3\zeta(5)}{4\pi^2}\rho_t^4$, giving
     $$\Delta_{\text{imp, 1-loop}}^{(5D)} = 9\cdot\frac{3\zeta(5)}{4\pi^2}\left(2 - \frac{1}{16}\right)\rho^4 = \frac{837\,\zeta(5)}{64\pi^2}\rho^4 + O(\rho^4/u^2).$$
   - Zero modes: $12$ spatial modes $\Phi_i^a$ (kinetic mass $M = n^2/g_0^2$, giving $(M/(2\pi t))^6 \propto (g_0^2/n)^{-6}$) and $15$ constant 5D modes $a_\mu^c$ with quartic action $\frac{N_V}{4 g_0^2}(F_{\mu\nu}^c)^2$. Along the 7D commuting valley ($\mathbb{R}^5 \times S^2$), the $15 - 7 = 8$ transverse modes give $|q|^{-8}$ against the valley measure $q^4 dq \cdot q^2 = q^6 dq$, yielding $\int q^{-2} dq < \infty$: **the 15D quartic integral converges with no $\log$ divergence!** Hence it scales strictly as $(g_0^2/n)^{15/4}$, giving $Z_{\text{zero}}^{(5D)} \propto (g_0^2/n)^{-6 + 15/4} = (g_0^2/n)^{-9/4}$ and
     $$\Delta_{\text{imp, zero}}^{(5D)}(n; g_0^2) = +\frac{9}{4}\log\frac{n}{g_0^2} + C_0^{(5D)}(\rho).$$
     Already at leading order, increasing $n \to Ln$ **increases** impurity by $+\frac{9}{4}\log L > 0$ (purity drops!).

3. **Two-loop ($O(g_0^2)$) thermal pressure in 5D $SU(2)$ and its reversed scale change.**
   From Section 5.1 with $d = 5$, $N = 2$, $-\frac{(5-2)^2}{4} = -\frac{9}{4}$, and $I_T^{(5)} = \frac{\zeta(3)}{4\pi^2} T^3$:
   $$P_{\text{2-loop}}^{SU(2), 5D}(T) = -\frac{9}{4}\cdot 6\, g_0^2 \left(\frac{\zeta(3)}{4\pi^2} T^3\right)^2 = -\frac{27\,\zeta(3)^2}{32\pi^4} g_0^2 T^6.$$
   Multiplying by $V_5(t) = n^4 t$ and forming $2\log Z(u) - \log Z(2u)$ (factor $2 - 2^{-5} = \frac{63}{32}$):
   $$\Delta_{\text{imp, 2-loop}}^{SU(2), 5D}(n; g_0^2) = -\frac{1701\,\zeta(3)^2}{1024\pi^4} \frac{g_0^2 \rho^5}{n}\left(1 + O(\rho^{-1}) + O(u^{-2})\right).$$
   *Critical distinction:* At fixed $n$, the $O(g_0^2)$ coefficient is still negative (commutator interaction reduces pressure in every $d \ge 3$). **However**, because 5D Yang–Mills is IR-free ($g_{\text{eff}}^2(n) = g_0^2/n$ shrinks as $n$ grows), the **scale change between $n$ and $Ln$** reverses sign:
   $$\Delta_{\text{imp, 2-loop}}^{SU(2), 5D}(Ln; g_0^2) - \Delta_{\text{imp, 2-loop}}^{SU(2), 5D}(n; g_0^2) = +\frac{1701\,\zeta(3)^2}{1024\pi^4}\left(1 - \frac{1}{L}\right)\frac{g_0^2 \rho^5}{n} > 0.$$
   Both the zero-mode variation ($+\frac{9}{4}\log L > 0$) and the two-loop thermal variation ($> 0$) **increase** impurity (decrease purity) as $n \to Ln$ — the exact reversal expected in 5D.

---

## 8. Exact rational enclosures (`python3 -I`, `fractions.Fraction`, PROVED)

Every numeric bound below was computed with exact `fractions.Fraction` arithmetic (Machin's alternating series for $\pi$, integral test bounds for $\zeta(3), \zeta(5)$, Taylor series for $e^\pi$, Jacobi theta-function splitting for $E_3(1)$; no floats entered any inequality):

| Quantity | Exact expression | Proved rational enclosure |
|---|---|---|
| 4D $SU(2)$ 1-loop impurity ($\rho = 512$) | $\frac{\pi^2}{8}\cdot 512^3$ | $[165{,}584{,}484.872,\; 165{,}584{,}484.873]$ |
| 4D $SU(2)$ 2-loop pressure ratio | $-\frac{5}{8\pi^2}$ | $[-0.0633257398,\; -0.0633257397]$ |
| 4D $SU(2)$ 2-loop impurity coeff. ($\rho = 512$) | $-\frac{5}{64}\cdot 512^3$ | $-10{,}485{,}760$ (exact integer) |
| 4D $SU(2)$ 1-loop beta slope $2 b_0$ | $\frac{11}{12\pi^2}$ | $[0.0928777516,\; 0.0928777517]$ |
| 4D $SU(2)$ zero-mode $O(g_0^2)$ slope ($g_0^2\rho^3 \ll 1$) | $-\frac{11}{8\pi^2}$ | $[-0.1393166276,\; -0.1393166275]$ |
| 4D $SU(2)$ thermal $O(g_0^4)$ slope per $\rho^3$ | $-\frac{55}{768\pi^2}$ | $[-0.0072560744,\; -0.0072560743]$ |
| 4D $SU(2)$ thermal $O(g_0^4)$ slope ($\rho = 512$) | $-\frac{55}{768\pi^2}\cdot 512^3$ | $[-973{,}893.814,\; -973{,}893.813]$ |
| 3D Epstein constant $E_3(1)$ | $\pi(-3 + \int_1^\infty(1+t^{-1/2})(\theta^3-1)dt)$ | $[-9.166,\; -8.883]$ |
| Relative finite-$\rho$ shift at $\rho = 512$ | $\left|\frac{3 E_3(1)}{\pi^2\cdot 512}\right|$ | $[0.00527,\; 0.00545] < \frac{1}{150}$ |
| Target threshold $\log(625/457)$ | $2\sum_{k\ge 0} \frac{(84/541)^{2k+1}}{2k+1}$ | $[0.3130682588,\; 0.3130682589]$ |
| 5D $SU(2)$ 1-loop impurity per $\rho^4$ | $\frac{837\,\zeta(5)}{64\pi^2}$ | $[1.374023744,\; 1.374023745]$ |
| 5D $SU(2)$ 2-loop impurity coeff. per $g_0^2\rho^5/n$ | $-\frac{1701\,\zeta(3)^2}{1024\pi^4}$ | $[-0.024640807,\; -0.024640806]$ |

---

## 9. Phase 2: Registry check, novelty, and campaign filters (ARGUED)

After completing Sections 1–8 closed-folder, we opened `library/open-registry.md`, `library/ladders/SU2.md`, `library/ladders/README.md`, `library/gap-direction9-fable.md` (§4), `library/gap-purity-rh-strategy-fable-check-astra62.md` (§4), `library/gap-phys-seed.md`, `library/gap-skeleton-max-b.md`, and `library/gap-crux-exercise2-max.md`.

### 9.1 Nearest registry rows and files (exact quotes and differences)

1. **`library/ladders/SU2.md` L21 (`STEP-1`, from Fable row 1818 `library/gap-purity-direction-fable2.md` L110, L123, L169, L185):**
   - *Quote:* `"signed entry step of the consumer's readout at two sizes and one cutoff, D_K(L n) <= D_K(n) - eta g^4 rho^3; sign recalled from the two-loop pressure"` (`SU2.md` L21).
   - *Status:* STEP-1 as a probe is **already on file**. This row executes and solves its cheapest kill test.
   - *What differs / what this pass adds (PROVED here, absent from row 1818):*
     - First-principles derivations (no recall) of the two-loop pressure ($-\frac{5}{8\pi^2} g^2$, $\xi$-independent in general $R_\xi$ gauge), the five-diagram Wilson lattice cancellation of $O(a^{-2}T^2)$, the finite-$\rho$ rational enclosure at $\rho = 512$, and the one-loop running ($2b_0 = \frac{11}{12\pi^2}$).
     - Exact classification of all eight spatial centre-twist sectors $\vec{k} \in \mathbb{Z}_2^3$ ($4$ isolated orbits per $\vec{k} \neq 0$, zero zero-modes, suppressed by $O(g_0^3/\log(1/(g_0^2\rho^3)))$ and $e^{-\frac{\pi^2}{12}\rho_t^3}$).
     - **New quantitative finding 1:** Exact integration of the untwisted zero modes across all three sub-regimes of $g^2\rho \ll 1$ produces an $O(g_0^2 \log L)$ negative decrement ($-\frac{11}{8\pi^2} g_0^2 \log L$ for $g_0^2 \rho^3 \ll 1$) that dominates over Fable's $O(g_0^4 \rho^3 \log L)$ thermal decrement on the entire late calibrated trajectory ($K \ge 70$), though with $O(1)$ rather than $O(\rho^3)$ amplitude.
     - **New quantitative finding 2:** Exact 1-loop Wilson lattice artefact $-\frac{\pi^4}{20}(1-L^{-2})\frac{\rho^3}{u^2}$ (shared at $\frac{1}{3}$ amplitude by 4D $U(1)$ Maxwell), yielding the explicit continuum-dominance quantifier $u \gg \min(\rho^{3/2} g_0^{-1}, g_0^{-2})$, together with the exact finite-lattice compact Wilson $U(1)$ identity showing zero $O(g_0^2\rho^3)$ and zero $O(g_0^2\rho^3/u^2)$ terms.
     - **New quantitative finding 3:** Exact $O(g^3)$ Debye plasmon turnaround at $\bar{g}_* = \frac{\pi}{6}\sqrt{\frac{3}{2}} \approx 0.641$ ($\alpha_s \approx 0.033$), pinpointing where naive weak-coupling perturbation theory reverses sign well before the order-one band.

2. **`library/gap-phys-seed.md` L18, L32; `library/gap-skeleton-max-b.md` L172–L178 (A5 `STEP`); `library/gap-crux-exercise2-max.md` L328 (`AF-step`):**
   - *Quote:* `"strict monotonicity is not enough; u can converge to a finite limit below u_*"` (`gap-skeleton-max-b.md` L178); `"Delta(l) = kappa log(1/g(l)) + O(1) at small l (heuristic there)"` (`gap-phys-seed.md` L32).
   - *Difference:* Those files note the general step-scaling framework and heuristic $\log(1/g)$ zero-mode scaling on symmetric tori. They do not compute the neutral-projected hot purity torus ($\rho = 512$), the eight twisted sectors, the three sub-regime exponents $c_{\text{zm}} \in \{\frac{3}{2}, 2, \frac{5}{2}\}$, or the exact 4D/5D two-loop coefficients.

3. **Nearest rows in `library/open-registry.md`:**
   - `TWO-PER` (`open-registry.md` L1020): `"D_t J(v,t) at most 2 kappa v (Ebar_v - Ebar_2v) + h along v(t) = v_0 exp(integral of kappa), J = -log neutral purity"`. *Difference:* `TWO-PER` transports purity across bare couplings $\beta$; STEP-1 compares two box sizes $n$ and $Ln$ at one fixed bare coupling $\beta$ on the weak side.
   - `VIR-DOWN` (`open-registry.md` L1028): `"t a_0 - A_t bounded below by kappa t Ebar_t with an order-one rate kappa ... on cold centre-neutral tori"`. *Difference:* `VIR-DOWN` targets cold boxes at order-one coupling; STEP-1 evaluates hot purity tori ($\rho = 512$) at weak coupling $g_0^2 \rho \ll 1$.

### 9.2 Audit against `(EXC)`, `(Y4)`, `(Q1)`–`(Q4)`, and the twin tests (ARGUED)

- **`(Q1)` Two laws:** Compares the neutral Wilson purity readout on $T(t)$ at two sizes $n$ and $Ln$ at one fixed bare coupling $g_0^2 = 4/\beta$ (four tori: sides $(n, u), (n, 2u), (Ln, Lu), (Ln, 2Lu)$).
- **`(Q2)` Scale of the key step — FAILS AS A BAND ENGINE (stated plainly):** Every step here sits strictly in the weak-coupling regime $g_0^2 \rho \ll 1$ ($g_0 \ll 0.0442$), far below both the perturbative plasmon turnaround ($\bar{g}_* \approx 0.641$) and the order-one band. Therefore STEP-1 does **not** pass `(EXC)` clause 1 (`gap-direction9-fable.md` L65: `"at a scale where the account proves nothing"`) or replacement `(Y4)` (`gap-purity-rh-strategy-fable-check-astra62.md` §4) as an input to `(PUR-io)`. It is a **selective weak-coupling probe**, not a route across the band.
- **`(Q3)` Sign line and twin tests — PASSES CLEANLY (PROVED):**
  - The sign comes directly from the non-abelian commutator vertices: two-loop pressure coefficient $-\frac{(d-2)^2}{4} N(N^2-1)$ ($-1 \cdot 6$ in 4D $SU(2)$) and one-loop gluon spin-1 paramagnetism $+4 - \frac{1}{3} = +\frac{11}{3}$ (yielding $2b_0 = \frac{11}{12\pi^2} > 0$), coupled with the 4D proper-time logarithm $\int ds/s$.
  - **4D $U(1)$ twin (non-compact Maxwell and compact Wilson $U(1)$ with $P_0$):** Commutators vanish ($f^{abc} = 0$, $b_0 = 0$). Continuum scale variation is identically zero; only lattice artefacts $O(u^{-2})$ (1-loop) and $O(g_0^2 u^{-4})$ (2-loop compact Wilson) remain.
  - **5D $SU(2)$ twin:** Zero-mode variation is $+\frac{9}{4}\log L > 0$ and 2-loop thermal variation is $+\frac{1701\zeta(3)^2}{1024\pi^4}(1-L^{-1})\frac{g_0^2\rho^5}{n} > 0$. Both reverse sign relative to 4D $SU(2)$.
  - **K7 test (`ladders/README.md` L18):** Void at weak coupling ($g_0^2\rho \ll 1$ lies far from the K7 first-order line $(\beta_F, \beta_A) \approx (1.5, 0.9)$); adding fixed $\beta_A$ preserves both the 2-loop pressure and 1-loop beta function.
- **`(Q4)` Budget:** Weak-coupling decrements are $O(g_0^2 \log L)$ and $O(g_0^4 \rho^3 \log L)$ per scale $L$, against the initial impurity $\frac{\pi^2}{8}\rho^3 \approx 1.66 \times 10^8$ and target budget $\log(625/457) \approx 0.3131$. Holds the full neutral trace $Z_0(t)$ (no observable compression).

---

## 10. What is established and what stays open

- **PROVED in full here (hand derivations + exact `python3 -I` `fractions.Fraction` verification):**
  1. Exact Lean normalization $\beta = 4/g_0^2$ and twist sum $Z_0(t) = \frac{1}{8}\sum_{\vec{k}\in\mathbb{Z}_2^3} Z_{\text{tw}}(t;\vec{k})$ (Section 1).
  2. Classification of all flat connections across $\vec{k} \in \mathbb{Z}_2^3$ ($4$ isolated orbits, zero zero-modes for every $\vec{k} \neq 0$) and their 1-loop suppression $-\frac{\pi^2}{12}\rho_t^3$ plus $O(g_0^3/\log(1/(g_0^2\rho_t^3)))$ (Section 2).
  3. Exact 1-loop GPY potential $V_{\text{GPY}}(\Phi_0) = \frac{1}{3}\rho_t^3|\vec{\Phi}_0|^2$, exact 12D zero-mode scaling across all three sub-regimes of $g^2\rho \ll 1$ ($c_{\text{zm}} \in \{\frac{3}{2}, 2, \frac{5}{2}\}$), and the virial monotonicity bound (Section 3).
  4. Exact 1-loop impurity $\frac{\pi^2}{8}\rho^3$ and exact $O(u^{-2})$ Wilson lattice artefact $+\frac{\pi^4}{20}\frac{\rho^3}{u^2}$ (Section 4).
  5. Exact $d$-dimensional $SU(N)$ two-loop thermal pressure $-\frac{(d-2)^2}{4} g^2 N(N^2-1)(I_T^{(d)})^2$ in general $R_\xi$ gauge (with algebraic proof of $\xi$-independence), exact five-diagram Wilson lattice cancellation of the $O(a^{-2}T^2)$ quadratic thermal divergence, exact rational enclosure of $E_3(1)$ and the $< 1.1\%$ finite-$\rho$ shift at $\rho = 512$, and the $O(g^3)$ Debye plasmon turnaround $\bar{g}_* = \frac{\pi}{6}\sqrt{\frac{3}{2}}$ (Section 5).
  6. Exact 1-loop beta function $2b_0 = \frac{11 N}{24\pi^2}$ (4D) and IR-free $1/n$ scaling (5D) via background-field Landau-level heat kernel (Section 6.1).
  7. Exact 4D $U(1)$ twin (non-compact Maxwell and compact Wilson $U(1)$ with $P_0$, including exact finite-lattice $O(g_0^2)$ identity) and exact 5D $SU(2)$ reading (Section 7).
  8. Exact rational enclosures of all numeric constants (Section 8).
- **PROVED modulo standard perturbative finite-volume RG invariance:** The scale-change expansion $\Delta_{\text{imp}}(Ln; g_0^2) - \Delta_{\text{imp}}(n; g_0^2) = -2 c_{\text{zm}} b_0 g_0^2 \log L - \frac{55}{768\pi^2}\rho^3 g_0^4 \log L (1 + \delta_{\text{fin}}) - \frac{\pi^4}{20}(1 - L^{-2})\frac{\rho^3}{u^2} + \cdots$ (Section 6.2).
- **ARGUED:** Novelty assessment, filter verdicts (`(Q1)`–`(Q4)`, `(EXC)`, `(Y4)`), and the ladder recommendation.
- **OPEN:** A rigorous $K$-uniform non-asymptotic proof of STEP-1 on the calibrated trajectory (with explicit error bounds controlling large-field polymer tails and zero-mode matching); a non-perturbative band engine past $\bar{g}_* \approx 0.64$; `(PUR-io)`.

---

## 11. Ladder update

*(Proposed for the lead; no ladder file was edited here.)*

- **`ladders/SU2.md`, rung `STEP-1` (now top active probe after `TERM` closed in rows 1825, 1828):**
  - **Cheapest kill test (row 1826): PASSES (SIGN CONFIRMED).** In 4D $SU(2)$ Wilson at $g_0^2 \rho \ll 1$, the $O(g_0^2)$ thermal term of impurity $\Delta_{\text{imp}} = -\log\operatorname{purity}$ is strictly **negative** ($-\frac{5}{64}\rho^3 g_0^2 = -10{,}485{,}760\,g_0^2$ at $\rho = 512$, finite-$\rho$ shift $< 1.1\%$; equivalently **positive** $+\frac{5}{64}\rho^3 g_0^2$ in $D_{\text{prompt}} = \log\operatorname{purity} + \log(625/457)$). Combined with the derived 1-loop running $2b_0 = \frac{11}{12\pi^2}$, both the zero-mode $O(g_0^2\log L)$ decrement ($-\frac{11}{8\pi^2}g_0^2\log L$ for $g_0^2\rho^3 \ll 1$) and the two-loop thermal $O(g_0^4\rho^3\log L)$ decrement ($-\frac{55}{768\pi^2}\rho^3 g_0^4\log L$) decrease impurity and increase purity under $n \to Ln$. Passes both the 4D compact/non-compact $U(1)$ twin test (zero continuum change; only $O(u^{-2})$ and $O(g_0^2 u^{-4})$ artefacts) and the 5D $SU(2)$ twin test (reversed positive change in both zero modes and 2-loop pressure).
  - **Refined statement for the next rung (`STEP-1-UNIF`, if pursued):** Separate the continuum $SU(2)$ decrement from the $U(1)$-shared 1-loop lattice artefact $-\frac{\pi^4}{20}(1-L^{-2})\frac{\rho^3}{u^2}$ by requiring $u \gg \min(\rho^{3/2} g_0^{-1}, g_0^{-2})$ (which holds for all sufficiently large $K$ on `betaAt`), and note that on the calibrated trajectory ($g_K^2 \rho^3 \ll 1$) the leading continuum decrement is the $O(g_K^2 \log L)$ zero-mode term $-\frac{11}{8\pi^2}g_K^2\log L$, not the $O(g_K^4\rho^3\log L)$ thermal term.
  - **Strategic caveat (`BAND-STOP`):** Record the exact $O(g^3)$ Debye plasmon turnaround at $\bar{g}_* = \frac{\pi}{6}\sqrt{\frac{3}{2}} \approx 0.641$. STEP-1 stays strictly weak-coupling (fails `(Q2)` and `(EXC)` as a band engine) and is a selective `(Q3)` benchmark only; do not pursue perturbative extensions of STEP-1 toward the order-one band.

Finished 2026-11-29T09:51:46Z (date -u). Author only; checked by no one.

RESULT: Row 1826 (commit f0821ebaf, Gemini 4 Neon xhigh, author only, unchecked): STEP-1 SURVIVES ITS CHEAPEST KILL TEST (PROVED by hand with exact rational enclosures in python3 -I; scale-change step PROVED modulo standard finite-volume perturbative RG invariance). Exact quantifiers: for 4D SU(2) Wilson on T(t) = (Z/n)^3 x (Z/t), t in {u, 2u}, rho = 512, 1024 | n, u = n/512 >= 2, beta = 4/g_0^2, integer L >= 2, in the perturbative regime g_0^2 rho << 1, g_0^2 log(L n) << 1, u >> 1, with neutral projection P_0 = (1/8) sum_{k in Z_2^3} C_k: (1) All seven twisted sectors k != 0 have exactly four isolated flat orbits with zero zero-modes and are suppressed by O(g_0^3 / log(1/(g_0^2 rho_t^3))) and exp(-(pi^2/12) rho_t^3) (and exp(-c rho_t^2/g_0) for domain walls), so P_0 contributes only -log 8 to impurity Delta_imp(n) = -log purity(n) = log(625/457) - D(n). (2) Derived from first principles in general R_xi gauge (proving xi-independence) and on the Wilson lattice (proving exact five-diagram cancellation of the O(a^{-2} T^2) quadratic thermal divergence): the O(g_0^2) thermal term of Delta_imp(n) is -(5/64) rho^3 g_0^2 (1 + delta_fin(512)) = -10485760 g_0^2 (1 + delta_fin(512)) with proved rational bound |delta_fin(512)| < 1/90 (from E_3(1) in [-9.166, -8.883]), i.e., strictly NEGATIVE in Delta_imp and strictly POSITIVE (+(5/64) rho^3 g_0^2 > 0) in D(n) = log Z_0(2u) - 2 log Z_0(u) + log(625/457) and log(purity), confirming Fable's recalled -5/(8 pi^2) pressure ratio. (3) Derived via background-field Landau levels: 2 b_0 = 11/(12 pi^2). Under n -> L n at fixed bare coupling g_0^2, Delta_imp(L n) - Delta_imp(n) = -2 c_zm b_0 g_0^2 log L - (55/(768 pi^2)) rho^3 g_0^4 log L (1 + delta_fin) - (pi^4/20)(1 - L^{-2}) rho^3/u^2 + ... < 0 (D(L n) - D(n) > 0, purity increases), where exact 12D zero-mode integration gives a NEW O(g_0^2 log L) negative decrement with c_zm = 3/2 (for g_0^2 rho^3 << 1, dominating the calibrated trajectory K >= 70 with slope -11/(8 pi^2)), c_zm = 2 (rho^{-3} << g_0^2 << rho^{-2}), and c_zm = 5/2 (rho^{-2} << g_0^2 << rho^{-1}); continuum SU(2) running dominates the U(1)-shared O(rho^3/u^2) 1-loop lattice artefact for u >> min(rho^{3/2} g_0^{-1}, g_0^{-2}). (4) 4D U(1) twin (non-compact Maxwell and compact Wilson U(1) with P_0): zero continuum O(g_0^2 rho^3) and zero continuum scale variation; compact Wilson O(g_0^2) is -(3/8) g_0^2 + (17 pi^4/23040) g_0^2 rho^3/u^4 + O(u^{-6}), so Delta_imp(L n) - Delta_imp(n) = -(pi^4/60)(1 - L^{-2}) rho^3/u^2 + O(u^{-4}) -> 0. (5) 5D SU(2) twin on (Z/n)^4 x (Z/t): 15D zero-mode integral converges (no log) and gives +(9/4) log(n/g_0^2), while 2-loop thermal impurity is -(1701 zeta(3)^2/(1024 pi^4)) g_0^2 rho^5 / n; BOTH reverse sign under n -> L n, giving Delta_imp(L n) - Delta_imp(n) = +(9/4) log L + (1701 zeta(3)^2/(1024 pi^4))(1 - L^{-1}) g_0^2 rho^5 / n > 0 (purity decreases). (6) Band warning: the positive O(g^3) Debye plasmon term overturns the perturbative thermal slope at g_* = (pi/6) sqrt(3/2) ~ 0.641; STEP-1 passes (Q3) cleanly as a weak-coupling probe but fails (Q2) and (EXC) as a band engine; K-uniform proof and (PUR-io) stay OPEN.

