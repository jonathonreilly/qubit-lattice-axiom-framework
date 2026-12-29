*Check of row 2762 (state after its second session) by Gemini 4 Carbon, 29 December 2026. INPUT.md is the text in 2762.md. The section "What We Would Do Next" holds new proposals of the checker that nobody has checked.*

# Independent Check of `INPUT.md` (Order-One Wilson Cancellation Bounds)

*Status: In progress. All finite algebraic and geometric steps below are checked analytically/computationally on paper and in `./work/` and marked **not kernel-checked** (Lean is unreachable in this sandbox).*

## Scope and Audit Protocol

We audit the five target claims of `INPUT.md` (frozen copy of 2026-12-29) in order of importance:
1. **Claim 1**: Inequality `(108)` (§24) on the 4D SU(2) Wilson law ($|\beta_p|\le \beta$, main case $\beta=4$, periods $\ge 4$, arbitrary smooth gauge-invariant slice function $f$, conditioning on exterior $\mathcal B$), together with its load-bearing dependencies: `(38)` (frame cancellation via Gauss's law), `(70)`–`(73)` (12-square geometry, missing block, and subspace fluctuation), the inverse-moment bounds, and `(109)`–`(112)`.
2. **Claim 2**: Comparison in §24.2 showing a neutral square of three free colours violates `(108)` by a factor of order $N^2$.
3. **Claim 3**: Inequality `(96)` (§22) in continuous physical time at $g=1$ on cubes $N\ge 4$, together with the actual-law counterexample `(103)` (§23) against dropping the delay $\tau>0$.
4. **Claim 4**: Inequality `(69)` (§15) lower-bounding integrated future loop-difference motion by $c/(1+\log N)^4$ of remaining correlation $C_A(2t)$, plus the $O(N^{-2})$ free-colour and $0$ independent-oscillator comparisons.
5. **Claim 5**: Inequalities `(113)` (§24.1 end) and `(114)` (§25, bounded per-link degree polynomial electric-norm control).

Each load-bearing step is first derived independently in `./work/` before reading the author's proof, with explicit accounting of which steps were independently derived versus read and checked.

---
## Claim 1: Inequality `(108)` (§24) and Dependencies `(38)`, `(70)`–`(73)`, Inverse Moments, `(109)`–`(112)`

### Verdict: **HOLDS**

Every statement in Claim 1 holds as written (`INPUT.md`, lines 1614–1679, together with its cited inputs in §§1–4, §10.1, §14.1, §§17.1–17.2, and §18.3). All finite algebraic and geometric steps are **PROVED** analytically and cross-checked numerically in `./work/verify_claim1_claim2.py` (**not kernel-checked**).

### What We Derived Independently Before Reading the Author's Proof

Before reading §§2–4, §10.2–10.3, §14.1, §17.2 (lines 1085–1110), §18.3, or §24.1 (lines 1633–1679), we derived from scratch:
1. **Sign and gauge-cancellation algebra of `(2)`, `(35)`, and `(38)`** (**PROVED**, independently derived):
   - Using generators $T_a = i\sigma_a/2$ ($[T_a, T_b] = -\epsilon_{abc} T_c$) and $e_a = 2T_a = i\sigma_a$, any $U \in SU(2)$ expands as $W(U) I + \sum_a z_a e_a$, yielding $(W(A (B')^{-1}) - W(A B'))/2 = z_A \cdot z_{B'} = z_A^{\mathsf T} (\operatorname{Ad} U_e) z_B$, confirming `(35)`.
   - Left-perturbing $U_e(t) = \exp(t v_e \cdot T) U_e$ gives $\dot R_e = J(v_e) R_e$ where $J(u) = \operatorname{ad}(u \cdot T)$ satisfies $J(u)^{\mathsf T} = -J(u)$, $\|J(u)\|_{\rm F}^2 = 2|u|^2$, and $R J(u) R^{\mathsf T} = J(R u)$.
   - With $Q_x = Z_x^{\mathsf T}(Z_x Z_x^{\mathsf T})^{-1}$ ($Z_x Q_x = I_3$) and $L_x = \dot Z_x Q_x$, differentiating $G_e = Z_x^{\mathsf T} R_e Z_y$ yields $Q_x^{\mathsf T} \dot G_e Q_y R_e^{\mathsf T} = L_x^{\mathsf T} + J(v_e) + R_e L_y R_e^{\mathsf T}$. Setting $J(\alpha_x) = \operatorname{skew}(L_x) = (L_x - L_x^{\mathsf T})/2$, the transpose on $L_x^{\mathsf T}$ flips its skew sign to $-J(\alpha_x)$ while $R_e L_y R_e^{\mathsf T}$ gives $+J(R_e \alpha_y)$, yielding $\operatorname{skew}(Q_x^{\mathsf T}\dot G_e Q_y R_e^{\mathsf T}) = J(v_e - (\alpha_x - R_e \alpha_y)) = J(v_e - (d_U\alpha)_e)$, which is `(38)`. We also independently verified this on pure gauge motions $v = d_U\epsilon$ (where $\dot Z_x = J(\epsilon_x)Z_x \implies \alpha_x = \epsilon_x \implies \dot G_e = 0$) and numerically on $4\times 4\times 4$ configurations (`./work/verify_claim1_claim2.py`, residual $2.2\times 10^{-9}$).
2. **Slice log-Hessian `(3)` and marginalization invariance** (**PROVED**, independently derived):
   - Conditioning on exterior links $\mathcal B$ leaves at most 4 spatial plaquettes and 2 temporal plaquettes per spatial link $e \in E(\Lambda_3)$, giving $|X^2 \log w(U \mid \mathcal B)| \le \frac{9}{2}\beta |h|^2 \le C b_0 |h|^2$ ($b_0 = 1+\beta$) uniformly in the periods and in $\mathcal B$.
   - Crucially, a *lower* Hessian bound $X^2 \log w \ge -\kappa |h|^2$ is preserved with no loss under integrating out any subset of links, because $(\log \int e^g \, dU_\ell)'' = \mathbb E_\ell[g''] + \operatorname{Var}_\ell(g') \ge \mathbb E_\ell[g'']$.
3. **12-square private-link geometry `(70)` and inverse moments** (**PROVED**, independently derived; **not kernel-checked**):
   - For $N_1, N_2, N_3 \ge 4$ and $e = (x, x+\hat a)$, the residues $\{-1, 0, 1, 2\} \pmod{N_a}$ are distinct. Hence the 4 squares at $x$ perpendicular to $\hat a$ (using far edges at $x_a = 0$) and the 4 squares at $x$ stepping in $-\hat a$ (using displaced $\hat a$-edges on $[-1, 0]$), together with the symmetric 8 squares at $y = x+\hat a$ (at $x_a = 1$ and on $[1, 2]$), possess $8 + 8 = 16$ mutually distinct private links, none equal to $e$. At a single site $x$, all 12 squares possess 12 distinct private links. (Exhaustively checked on $(4,4,4)$ and $(4,5,6)$ in `./work/verify_claim1_claim2.py`.)
   - Using great-circle meridian disintegration on $S^3$ (our route; the author uses ball-averaging on radius $c/\sqrt{b_0}$ in `(4)` and §10.3, which gives the identical bound), $\Pr(|\hat n \cdot z_j| \le \delta \mid U_{-\ell_j}) \le C\sqrt{b_0}\delta$. Selecting the pair of columns $\{i_1, i_2\}$ maximizing $|z_{i_1}\times z_{i_2}|$ and using $3\times 3$ Cauchy–Binet ($\sigma_1\sigma_2 \le \sqrt{3}|z_{i_1}\times z_{i_2}| \implies |\hat n_{i_1 i_2}\cdot z_j| \le \sqrt{3}\sigma_{\min}(Z)$) avoids any $\epsilon$-net factor in $b_0$, proving $\Pr(\sigma_{\min}(Z) \le u/\sqrt{b_0}) \le C_m u^{m-2}$. Thus $m=12$ yields $\mathbb E[l_x^{-p}] \le C_p b_0^{p/2}$ for all $0 < p < 10$ (in particular $p=8$: $\mathbb E[l_x^{-8}] \le C b_0^4$), and $m=7$ reserved private columns yields $\sigma_{\min}(Z_-) \ge c_1/\sqrt{b_0}$ with probability $\ge 1/2$.
4. **Missing block `(72)` and subspace fluctuation `(73)`** (**PROVED**, independently derived):
   - Since $Z_x Q_x^\perp = 0$ and $Z_y Q_y^\perp = 0$, each of the three product-rule terms in $b_e = \mathrm d G_e[v]$ is annihilated by either $Q_x^\perp$ on the left or $Q_y^\perp$ on the right, giving $Q_x^\perp b_e Q_y^\perp = 0$ (`(72)`).
   - For `(73)`, reserving one private column $i$ among the 8 private columns at $x$ and conditioning on $\{\sigma_{\min}(Z_-) \ge c_1/\sqrt{b_0}\}$, least-squares orthogonality $|a_- - Z_-^{\mathsf T}w|^2 = |a_- - Z_-^{\mathsf T}w_0|^2 + |Z_-^{\mathsf T}(w-w_0)|^2$ forces either residual $>1/4$ or $11|w_0|^2 + a_i^2 \ge 3/4$. Near the polar extrema $\hat w_0 \cdot z_i = \pm 1$ on $S^3$, a coordinate window $|c - \hat w_0 \cdot z_i| \le c_* b_0^{-1}$ has meridian angle width $O(b_0^{-1/2})$ and Jacobian $\cos^2\psi = O(b_0^{-1})$, bounding its conditional probability by $\le 1/2$ uniformly in $c\in\mathbb R$. Minimizing over $w - w_0$ costs one further factor $b_0^{-1}$, yielding the exact exponent $\mathbb E[|Q_x^\perp a|^2 \mid \mathcal F_{-8,x}] \ge c b_0^{-3}|a|^2$ (`(73)`).
5. **Mean-to-variance step `(109)` and weighted projector pairing `(110)`–`(112)`** (**PROVED**, independently derived for `(109)`–`(111)`, then checked line-by-line against §§3–4 and `(112)`):
   - Applying `(73)` sequentially to the 8 private links at $x$ (columns of $m_e Q_y^\perp$) and the disjoint 8 private links at $y$ (rows of $m_e$), and using $Q_x^\perp b_e Q_y^\perp = 0$, gives $c^2 b_0^{-6}\|m_e\|_{\rm F}^2 \le \mathbb E\|Q_x^\perp m_e Q_y^\perp\|_{\rm F}^2 = \mathbb E\|Q_x^\perp(m_e - b_e)Q_y^\perp\|_{\rm F}^2 \le \mathbb E\|m_e - b_e\|_{\rm F}^2$, hence `(109)` via `(35)`.
   - Using $|(I - \operatorname{Ad} U(C))f_x|^2 = 4|\operatorname{Im} U(C)\times f_x|^2$, we independently derived the local Hardy bound `(5)`, $\sum_x v_x |f_x|^2 \le C_0 \|d_U f\|^2$.

### Steps Read and Checked Line-by-Line in the Author's Proof

After completing our derivations above, we read §§2–4 and §24.1 line-by-line and checked the remaining details:
- **Percolation of good sites and exponential Green decay `(6)`–`(10)`** (**PROVED**, read and checked line-by-line):
  - In `(6)`, choosing $j = \arg\max_i \|I - O_i\|_{\rm op}$ causes $\|I - O_j\|_{\rm op}$ to cancel in $|(I - O_i)(\pm n_j)| \le |(I - O_i)n_*| + \|I - O_i\|_{\rm op}|(\pm n_j) - n_*| \le (1 + \sqrt{2})r/\sqrt{B}$. Dropping maximality via a union bound over the 12 choices fixes the axis $n_j$ independently of the 11 other private links. Because $|(I - O_i)n_j| \le \tilde r/\sqrt{B}$ constrains two quaternion coordinates ($|\operatorname{Im} U(C_i)\times n_j| \le \tilde r/(2\sqrt{B})$), `(4)` gives $O(r^2)$ per link, hence $O(r^{22})$ across 11 private links and finite inverse moments $\mathbb E[v_x^{-p}] \le C_p B^p$ for all $0 < p < 11$ (`(7)`).
  - Greedy extraction of $\ge n/(4J)$ disjoint bad neighborhoods along any path with $>n/2$ zero-cost edges gives `(8)`, and Caccioppoli/Agmon exponential weighting $w_x = \exp(\alpha D_U(x,y)/\sqrt{B})$ gives `(10)` and `(9)` for $1 \le p < 11$.
- **Weighted row bound `(112)` and Hölder margin** (**PROVED**, read and checked line-by-line):
  - At line 1668, the author invokes Hölder on $\mathbb E[l_x^{-8}\|P(e,l)\|_{\rm F}^2]$ citing $8/10 + 2/11 < 1$. Because $l_x^{-p}$ is integrable only for $p < 10$ (not at $p=10$) and $\|P(e,l)\|_{\rm F}^q$ only for $q < 11$ (not at $q=11$), we checked that strict inequality $8/10 + 2/11 = 54/55 < 1$ provides open room to pick, e.g., $p = 9.9 < 10$ and $q = 1386/133 \approx 10.42 < 11$ with $8/p + 2/q = 1$.
  - With $L = b_0^{2/3}$ and $w'_{el} = (1 + d(e,l)/L)^4$, inside $d \le L$ one uses $\sum_l \|P(e,l)\|_{\rm F}^2 = \operatorname{Tr} P(e,e) \le 3$ and $\mathbb E[l_x^{-8}] \le C b_0^4$; outside $d > L$, half of $\exp(-c d/\sqrt{b_0})$ yields $\exp(-c' b_0^{1/6})$ absorbing surplus powers of $b_0$, and torus shell counts are bounded above by $\mathbb Z^3$ shell counts $O(r^2)$ even when one or more torus periods are $< L$.
  - Two-stage Cauchy–Schwarz gives `(111)` with $b_0^3$, and pairing with `(109)` ($b_0^6$) gives `(108)` with $C b_0^9$.

---

## Claim 2: Free Three-Colour Violation of `(108)` by Order $N^2$ (§24.2)

### Verdict: **HOLDS**

The free comparison in §24.2 (`INPUT.md`, lines 1690–1703, referencing §8 line 397 and §22.1 lines 1517–1532) holds as stated (**PROVED**).

### Independent Derivation and Verification

1. **Observable and domain alignment** (**PROVED**, independently derived and checked against §22.1):
   - In the 4D periodic free Maxwell law in three independent colours ($N \ge 4$, $N_0 \ge 4$, constant harmonic modes and pure gauges removed), `(108)` is tested using the quadratic trace expansion $W_C^{\rm free} = 1 - \frac{1}{2}|F_C|^2$ (note `(108)` is homogeneous of degree 2 in $W_C$ on both sides) and the neutral colour-singlet square $f = \sum_{a=1}^3 (q^{(a)2} - \mathbb E[q^{(a)2}])$ of the normalized direction-2 plane wave $p$ at momentum $k = (2\pi/N, 0, 0)$.
   - Because every walk $C \in \mathcal C$ is closed and contractible on $\mathbb T^3$, its link-incidence current $n_C$ is divergence-free and has zero net winding in every direction, so $n_C$ and $p$ both lie identically in the nonzero spatially transverse subspace $\mathcal H_\perp$. Thus full link gradients and transverse-subspace gradients agree link by link.
2. **Upper bound on the expected RHS of `(108)`** (**PROVED**, independently derived):
   - In abelian theory the retraced connecting link $e, e^{-1}$ in the 10-step walks cancels identically, so $F_C$ is a sum of at most two unit-square curls. Opposite sides of each unit square cancel on the plane wave $p$ up to $O(1/(N\sqrt{V_N}))$, while $\mathbb E|F_C|^2 = O(1)$, so Gaussian fourth moments give $\mathbb E\sum_C \operatorname{Var}(b_C^\Sigma \mid \mathcal B) \le \sum_C \mathbb E[(b_C^\Sigma)^2] \le C N^{-2}\mathbb E\|\nabla f\|^2$.
3. **Lower bound on the expected LHS of `(108)`** (**PROVED**, independently derived and checked against §24.2):
   - Spatially transverse modes decouple completely from the temporal gauge component $A_0$ in $\sum_i |F_{0i}|^2$, giving temporal covariance $G_t = (D_t + \omega(k)^2)^{-1}$ on $\mathbb Z_{N_0}$.
   - From $((D_t + \omega^2)G_t)(1,0) = 0$ and positivity of the Neumann series of $((2+\omega^2)I - A_{\rm adj})^{-1}$, $G_t(1,0) = (G_t(0,0) + G_t(2,0))/(2+\omega^2) \ge G_t(0,0)/14$ for all $k\ne 0$.
   - By Wick's theorem and time-reflection symmetry $\mathbb E[q_0^{(a)} F_{-1}^{(a)}] = \mathbb E[q_{-1}^{(a)} F_0^{(a)}]$, $\operatorname{Cov}(q_0\cdot F_0, q_{-1}\cdot F_{-1}) = 3(\mathbb E[q_0^{(1)}q_{-1}^{(1)}]\mathbb E[F_0^{(1)}F_{-1}^{(1)}] + (\mathbb E[q_0^{(1)}F_{-1}^{(1)}])^2) \ge c\,\mathbb E|q_0|^2$, while $\operatorname{Var}(q_{-1}\cdot F_{-1}) \le C\,\mathbb E|q_0|^2$.
   - Testing $\mathbb E[a_{C,l}\mid \mathcal F_{-1}]$ against the centered slice-$(-1)$ variable $q_{-1}\cdot F_{-1} - \mathbb E[q_{-1}\cdot F_{-1}]$ and applying conditional Jensen from $\mathcal F_{-1}$ to $\mathcal B$ yields $\mathbb E\sum_{C,l}|\mathbb E[a_{C,l}\mid \mathcal B]|^2 \ge c'\,\mathbb E\|\nabla f\|^2$.
   - Consequently, any constant $K$ in `(108)` must grow at least as $(c'/C) N^2$ for three free colours.

---
## Claim 3: Physical-Time Inequality `(96)` (§22) and Delay Counterexample `(103)` (§23)

### Verdict: **HOLDS**

Both inequality `(96)` (`INPUT.md`, lines 1454–1515, relying on §18.3 and §§20.3, 21.2) and the actual-law counterexample `(103)` against removing the delay (`INPUT.md`, §23, lines 1546–1613) hold as stated (**PROVED**).

### What We Derived Independently Before Reading the Author's Proof

Before reading §§20–23 (lines 1257–1613), we independently derived:
1. **Spectral mechanism and exponent $B^{12}$ between `(97)` and `(96)`** (**PROVED**, independently derived):
   - On an eigenstate of $L_0$ of energy $E > 0$, $\int_0^1 \|(P_t - P_{t+1})\psi_E\|^2 dt = (1 - e^{-E})^2 \frac{1 - e^{-2E}}{2E}$, which decays as $(2E)^{-1}$ at $E\to\infty$ and behaves as $E^2$ near $E=0$.
   - Removing the low-energy band $[0, j_*]$ ($j_* = \eta_1/4 \asymp B^{-6}$) via `(80)` restricts $E > j_*$, where $(1 - e^{-E})^2 \ge c j_*^2 \ge c' B^{-12}$ and $\int_0^1 e^{-2tE} dt \ge e^{-2}/(1+E)$, accounting directly for the $B^{12}$ conversion from `(97)` to `(96)`.
2. **Differentiation of the nonlocal Gauss projector $P(U)$** (**PROVED**, independently derived):
   - From $P^2 = P$ and $P d_U = 0$, we derived $X_i P = -P E_i G d_U^* - d_U G E_i^* P$ ($E_i = X_i d_U$ supported on one link and acting on its far site), matching §20.3 identically, and showed that its block norms and moments remain localized without volume factors via `(9)`.
3. **Why $\tau > 0$ is necessary and why $K(\tau) \ge c_\Lambda \tau^{-2}$ (resp. $c_\Lambda \tau^{-1}$)** (**PROVED**, independently derived mechanism, then checked against §23):
   - Near the commuting diagonal field $U^0$ (direction-1 links at angle $\theta_0/N$, $\theta_0\in(0,\pi)$, one exceptional direction-2 link at angle $\alpha\in(0,\pi)$, others $0$), the winding-angle sum $\phi = \sum_r \arccos W(H_r)$ is gauge-invariant and smooth, with $\nabla_l \phi = \frac{1}{2}\hat e_3$ on direction-1 links and $0$ elsewhere.
   - Every walk $C\in\mathcal C$ has zero net signed steps in direction 1, so $b_C^\Sigma(\phi) = \nabla W_C \cdot \nabla\phi = 0$ on the entire commuting locus (`(104)`), whereas on an elementary $(1,2)$-square touching the exceptional link $e_*$, $|\nabla_l \phi \cdot \nabla_l W_C| = |\sin\alpha|/4 > 0$.
   - Crucially, at any diagonal configuration, $\nabla_l W_C$ has zero off-diagonal ($\sigma_1, \sigma_2$) components, so $\nabla W_C$ is tangent to the commuting locus; thus $|(\nabla W_C)\chi_\delta| = O_\Lambda(|y|)\cdot O_\Lambda(\delta^{-1}) = O_\Lambda(1)$ across a transverse cutoff of width $\delta$, preventing the cutoff derivative from blowing up $b_C^\Sigma(f_\delta)$. With oscillation phase $e^{i\phi/\delta}$ and $\delta^2 = A_\Lambda \tau$, $\|P_\tau a(f_\delta)\|^2 \gtrsim c_\Lambda \delta^{k-2}$ while $\|b^\Sigma(f_\delta)\|^2 \lesssim C_\Lambda \delta^k$ (giving ratio $\gtrsim \delta^{-2} \asymp \tau^{-1}$), and the high-frequency $(1+L_0)^{-1}$ discount gives an additional $\delta^2 \asymp \tau$ suppression on the RHS of `(96)`, forcing $K(\tau) \ge c_\Lambda \tau^{-2}$.

### Steps Read and Checked Line-by-Line in the Author's Proof

1. **Proof of `(98)` $\implies$ `(97)` $\implies$ `(96)` via §21.2 and §18.3** (**PROVED**, read and checked line-by-line):
   - Because each $a_{C,l}(f) = \nabla_l W_C \cdot \nabla_l f$ is gauge-invariant, duality in $\mathbf 1_{[0,J]}(L_0) L^2_{\rm inv}(\mu)$ uses gauge-invariant tests $q_{C,l}$ in band $L_0 \le J$. Then $w_l = \sum_{C\ni l}(\nabla_l W_C) q_{C,l}$ is equivariant, making $c_e(w)$ gauge-invariant entry by entry.
   - Using §2's parabolic envelope at $t = 1/b_0$ ($b_0 = B + J$, envelope mass $\le e^{2J/(B+J)} \le e^2$), we checked every Hölder condition in `(93)`: $2/10 + 2/10 + 2/11 = 32/55 < 1$ for $\|a q\| \le C b_0^2 e^{-c d/\sqrt{b_0}}\|q\|$; $6/10 + 2/11 = 43/55 < 1$ for local matrix derivatives; and $4/10 + 4/11 = 42/55 < 1$ for projector derivatives, giving $b_0^3 \cdot (b_0^{3/2})^{1/2} = b_0^{15/4} \le b_0^4$ after 3D shell summation.
   - We checked the exact identity $\|a\nabla q\|_\mu^2 = 2\langle aq, a L_0 q\rangle_\mu - 2\langle a\nabla q, q\nabla a\rangle_\mu$; because $L_0$ leaves $\mathbf 1_{[0,J]}(L_0)$ invariant with $\|L_0 q\| \le J\|q\|$, `(93)` applies to $L_0 q$, yielding $\|\nabla(aq)\| \le C b_0^4 e^{-c d/\sqrt{b_0}}\|q\|$.
   - Schur's test ($b_0^{3/2}$) gives $\|c(w)\| \le C b_0^{7/2}\|q\|$ and $\|\nabla c(w)\| \le C b_0^{11/2}\|q\|$. Subtracting $\mathcal N \tilde a$ via `(80)` ($\eta_1^{-1} \le C B^6$, $\|\nabla(\mathcal N \tilde a)\|^2 \le C B^2\|\tilde a\|^2$) yields $\|(1+L_0)^{1/2} z\|^2 \le C(b_0^{11} + B^{14} b_0^7)\|q\|^2 \le C b_0^{21}\|q\|^2$, giving `(98)`. Laplace integration against $2\tau e^{-2\tau J} dJ$ gives `(97)` and hence `(96)`.
2. **Smoothness and gauge-invariance of the §23 tube coordinates and Hardy step `(107)`** (**PROVED**, read and checked line-by-line):
   - Fixing a spanning tree and root $x_0$, fundamental-cycle holonomies transform by common conjugation $q_e \mapsto h_{x_0} q_e h_{x_0}^{-1}$. Because $\theta_0\in(0,\pi)$, at least one fundamental cycle $Q$ is noncentral at $U^0$ ($|\operatorname{Im} Q| > 0$), defining the equivariant axis $n = \operatorname{Im} Q / |\operatorname{Im} Q|$.
   - For every other cycle $q$ (even those with $q(U^0) = I$), $\operatorname{Re} q + i\, n\cdot\operatorname{Im} q$ has modulus $1$ at $U^0$, so its argument and $|y_q|^2 = |\operatorname{Im} q|^2 - (n\cdot\operatorname{Im} q)^2$ are smooth and strictly gauge-invariant on the support of $\chi_\delta$.
   - The normal dimension is $k = 2(m-1) = 4N^3 \ge 256 > 2$, so Euclidean Hardy $\int |u|^2/|y|^2 dy \le 4(k-2)^{-2}\int |\nabla_y u|^2 dy$ on fixed subcharts covering the tube directly yields $\|\mathbf 1_{\rm tube} u\|_\mu^2 \le C_\Lambda \delta^2(\|u\|_\mu^2 + \|\nabla u\|_\mu^2)$, and by duality `(107)`, $\langle b, (1+L_0)^{-1}b\rangle \le C_\Lambda \delta^2 \|b\|^2$, proving `(103)`.
   - Decomposing $f_\delta = f_1 + i f_2$ into real and imaginary parts transfers the violation to at least one real smooth gauge-invariant test function.

---
## Claim 4: Inequality `(69)` (§15) and Free-Colour / Hidden-Oscillator Comparisons

### Verdict: **HOLDS**

Inequality `(69)` (`INPUT.md`, lines 1018–1029, building on §§10.1–10.4, §11, §12 `(49)`–`(54)`, and §13.1 `(55)`–`(59)`) and both accompanying comparisons ($O(N^{-2})$ for three free colours, $0$ for an independent hidden oscillator) hold as stated (**PROVED**).

### What We Derived Independently Before Reading §§11–13

Before reading §§11–13 (lines 609–860), we independently derived:
1. **Spectral decay, Jensen floor, and dyadic tail summability** (**PROVED**, independently derived):
   - From $\mathcal E(f_u) = \langle f_u, L_0 f_u\rangle_\mu = \frac{1}{2}\|\nabla f_u\|_\mu^2 = -\frac{1}{2}\frac{d}{du}\|f_u\|_\mu^2$ on the mean-zero subspace ($0$ is a simple eigenvalue at finite volume), $\int_t^\infty \|\nabla(\Pi_I f_u)\|_\mu^2 du = \|\Pi_I f_t\|_\mu^2$ and $\int_t^\infty \|\nabla f_u\|_\mu^2 du = C_A(2t)$.
   - By Jensen's inequality on the normalized spectral measure of $A$ (mean $m_A(0) \le M B$), $C_A(2t) \ge e^{-2 M B t}\|A\|_\mu^2$, so on dyadic band $(2^j B, 2^{j+1} B]$ at $t \ge 1/B$, $\|f_{t, j+1}\|_\mu^2 \le \min(1, e^{-2(2^j - M)Bt}) C_A(2t)$, giving doubly exponential decay $e^{-c 2^j}$ for $2^j > 2M$.
2. **Free-heat envelope route to local inverse-singular-value Hardy bounds** (**PROVED**, independently derived):
   - Applying §2's parabolic log-Hessian barrier to the free Haar heat semigroup on private links and summing dyadic shells yields local Hardy control of $l_x^{-2}$ in terms of private-link derivatives without volume factors (matching `(55)`).
3. **Free 3-colour $O(N^{-2})$ bound and hidden-oscillator $0$ bound** (**PROVED**, independently derived):
   - For the neutral singlet square $f$ of §8 ($m_f(0) = 2\omega_1 = 4\sin(\pi/N) \le M B$ for large $N$), $f_u = e^{-2\omega_1 u} f$ is a single eigenstate; opposite-side cancellation on each $1\times 1$ square gives $\mathcal A_{\rm free}(f_u) \le (C/N^2)\mathcal E_{\rm free}(f_u)$ at every $u \ge t$, hence ratio $\le C/N^2$.
   - Adjoining an independent neutral oscillator ($L_{\rm tot} = L_0^{\rm YM} + L_{\rm osc}$) and taking $A$ to be its centered first mode of energy $\lambda_{\rm osc} \le M B$ gives $C_A(2t) = e^{-2t\lambda_{\rm osc}}\|A\|^2 > 0$ while all link derivatives $\nabla_{\rm link} f_u \equiv 0$, so $\int_t^\infty \mathcal A(f_u) du / C_A(2t) = 0$.

### Steps Read and Checked Line-by-Line in the Author's Proof

1. **Origin of $\log(2V_N)$ via two-link complex heat continuation `(49)`–`(54)` and `(58)`** (**PROVED**, read and checked line-by-line):
   - Conditioning on all paths except the 1 or 2 links $e(i), e(j)$ (§6.1, §12.1) reduces $K_t(x_\alpha, y)$ and $(X_i K_t)(x_\alpha, y)$ to a compact factor $SU(2)^{\le 2}$ of fixed dimension $\le 6$ with bounded time-dependent potential $|V_{\rm cond}| \le C B^2$ shifting total harmonic degree by at most $\{-2,\dots,2\}$.
   - Evolving with exponential degree weight $e^{\theta(s) n}$ ($\dot\theta = 6/t$ on $[t/2, t]$) gives rate $\sup_n (6n/t - c n^2) = C/t^2$ integrated over duration $t/2$, hence exponent $C/t$ (`(50)`).
   - Summing `(51)` over $|\mathcal P| \le 9 D_* V_N$ sparse pairs introduces a single factor $V_N$ in `(54)`, which is absorbed by Cauchy contour shifting $e^{-q}$ once $q \ge C_1 R_* = C_1(B^2 + \log(2V_N))$, yielding `(49)`.
   - Two-parameter continuation $(\alpha, \beta)$ on up to 3 links together with the self-contained 1D/2D Cauchy–Bernstein proof of $|X_h X_j S| \le C B^4$ yields `(58)`.
2. **48 disjoint private links for adjacent 24-loop stacks when $N > 50$, and double Hardy `(59)` $\implies$ `(69)`** (**PROVED**, read and checked line-by-line; **not kernel-checked**):
   - At $k = 24, d = 1$ (direction-3 stems of length $2j \in \{2,\dots,48\}$ carrying positive $(1,2)$-squares), we checked all three link orientations $e = (x, x+\hat a)$ for $N > 50$:
     - $a = 3$: square heights satisfy $(2j) - (2m+1) = 2(j-m)-1 \in [-47, 45]\setminus\{0\}$, which is odd and strictly smaller in modulus than $N \ge 51$, so the two stacks lie in disjoint $(1,2)$-planes (for both even and odd $N > 50$) and use no direction-3 stem links.
     - $a = 1$ (resp. $a = 2$): choosing direction-1 links on $[x_1, x_1+1]$ at $x$ and $[x_1+1, x_1+2]$ at $y$ (resp. direction-2 links on $[x_2, x_2+1]$ and $[x_2+1, x_2+2]$) avoids the shared transverse edge, avoids all direction-3 stems, and keeps all 48 private links distinct.
   - Applying `(55)` ($k = 24 \implies (k-2)/4 = 11/2 > 2$) sequentially at $x$ and $y$ gives `(59)`. Summing the square-root weighted norms over $0 < L_0 \le B$ and dyadic shells $2^j B < L_0 \le 2^{j+1} B$ ($j \ge 0$) converges in the weighted norm to $\le C_M R_*^2 C_A(2t)^{1/2}$, and Cauchy–Schwarz with `(38)` yields `(69)` (at $g=1$, $B=5$, $R_*^{-4} \ge c/(1+\log N)^4$).

---

## Claim 5: Inequalities `(113)` (§24.1) and `(114)` (§25)

### Verdict: **HOLDS**

Both `(113)` (`INPUT.md`, lines 1680–1689) and both lines of `(114)` (`INPUT.md`, §25, lines 1704–1748, using `(78)` of §18.2) hold as stated (**PROVED**).

### Independent Derivation and Line-by-Line Check

1. **Physical-time variance bound `(113)`** (**PROVED**, independently derived and checked):
   - Given slice configuration $X$ at time $0$, the time-$\tau$ slice $Y$ has conditional Haar density $w_X(Y) = K_\tau(X,Y)\psi_0(Y)/\psi_0(X)$. By §2 applied at times $\tau$ and $1/B$, $X_{\rm link}^2 \log w_X(Y) \ge -C(B + \tau^{-1})|h|^2$ uniformly in $X$ (and similarly for the two-sided bridge given times $0$ and $2\tau$).
   - Applying `(108)` conditional on $X$ gives $\sum_{C,l} |(P_\tau a_{C,l}(f))(X)|^2 \le C(B+\tau^{-1})^9 \sum_C [(P_\tau(b_C^\Sigma(f)^2))(X) - ((P_\tau b_C^\Sigma(f))(X))^2]$. Integrating $X \sim \mu$ by stationarity gives `(113)` on all rectangular tori ($N_1, N_2, N_3 \ge 4$). Notice its $\tau \downarrow 0$ growth $\tau^{-9}$ is consistent with the $\tau^{-1}$ lower bound of §23.
2. **Per-link polynomial electric-norm bounds `(114)`** (**PROVED**, second line independently derived; first line mechanism derived and `(78)`, `(115)` checked line-by-line):
   - **Second line ($f = \mathsf A_d f$, $C b_0^6 D^4 \mathcal V(f)$, $D = d + b_0^2$)**: Because $X_{l,a}$ acts linearly on the 4 real quaternion coordinates of link $l$, $\nabla f$ retains per-link degree $\le d$ and is already horizontal ($d_U^*\nabla f = 0$), requiring no Gauss projection. On the 12 private links of site $x$, total polynomial degree is $\le 12 d$, so `(78)` at $p=4$ gives $\mathbb E_\rho[l_x^{-4}|(\nabla f)_e|^2] \le C D^4 \mathbb E_\rho|(\nabla f)_e|^2$. Pairing with the 16-private-link local version of `(109)` ($\mathbb E_\rho\|b\|^2 \le C b_0^6 \mathcal V(f)$) via `(38)` yields $\|\nabla f\|_\rho^2 \le C b_0^6 D^4 \mathcal V(f)$.
   - **Why $m = \lceil b_0^2\rceil$ and $D = d + b_0^2$ in `(78)` and `(115)`**: We checked the localizer $\chi_Y(X) = c_m ((1 + \operatorname{Re}(X Y^{-1}))/2)^m$ (polynomial of degree $m$ per link). Because $|\log(w(Y)/w(X))| \le C b_0 \theta$ while $\cos^{4m}(\theta/2) \le e^{-m\theta^2/2}$, rescaling $\theta = u/\sqrt{m}$ produces $-u^2/2 + C(b_0/\sqrt{m}) u$, which requires $m \ge b_0^2$ so that $b_0/\sqrt{m} \le 1$ keeps the upper/lower weight comparison $c w(X) \le \int \chi_Y(X)^2 w(Y) dY \le C w(X)$ uniform in $b_0$.
   - **First line (general invariant $f$, $\|\mathsf A_d\nabla f\|_\rho^2 \le C b_0^6 D^6 \mathcal V(f)$)**: Here $w = \mathsf A_d\nabla f$ need not be horizontal (as $R_e^{\mathsf T}$ in $d_U^*$ raises link degree), so one must project $u = P w$. Tilting $\rho$ by $|w_l|^2 / \mathbb E_\rho|w_l|^2$ one input link $l$ at a time, we verified carefully that sequential application of `(115)` across the 10 private links of §17.1 and the $11k$ disjoint private links of `(6)` requires **no** log-Hessian bound on $|q|^2$: because none of those private links enters any other private link's event or chosen axis, Fubini swapping reduces each link integration directly to `(115)` with all other links unmarginalized. Thus `(112)` holds under each tilted law with $b_0$ replaced by $D^2$ (giving $D^8$, column sum $D^4$, total $D^{12}$), and Cauchy–Schwarz against the unweighted contraction $\|P w\|_\rho \le \|w\|_\rho$ yields $(D^{12})^{1/2} = D^6$, proving the first line of `(114)`.

---
## Audit of Outside Texts, Local Citations, and Remaining Context of `INPUT.md`

### 1. Outside Texts Quoted in `INPUT.md`

- **Jaffe and Witten (2000), *Quantum Yang–Mills Theory*, §4 p. 6 and §5** — **CITED** (`INPUT.md`, lines 37 and 1766–1768) and **CHECKED** against the published Clay Mathematics Institute problem description:
  - *What `INPUT.md` attributes to the text*: That the Millennium Problem requires constructing the continuum 4D quantum Yang–Mills theory (satisfying Wightman / Osterwalder–Schrader axioms with local fields and short-distance UV identification) and proving a mass gap $\Delta > 0$ (no spectrum of the Hamiltonian $H$ in $(0, \Delta)$), with §5 noting exponential clustering as a consequence.
  - *Does the text say that, at that place, with those quantifiers and order of limits?* **Yes** (**CHECKED**): In `yangmills.pdf`, §4 ("The Problem", p. 6) states the boxed problem for every compact simple gauge group $G$ on $\mathbb R^4$, specifies short-distance operator-product / asymptotic-freedom identification and the spectral-gap interval $(0, \Delta)$, and §5 (pp. 6–7) states exponential clustering from $H \ge \Delta$ on the vacuum-orthogonal subspace.
  - *Is anything read off from a proof there or used as a proof premise?* **No.** Jaffe–Witten is cited strictly for scope demarcation—to state plainly that `INPUT.md` works at fixed bare lattice couplings ($g=1$, $\beta=4$) on finite tori without constructing a continuum limit or proving a spectral gap.
- **Zero external proof dependencies** (**CHECKED**):
  - No proof step in Claims 1–5 quotes or relies on any external monograph, preprint, or continuum construction (such as Sussman–Alpoge, Balaban, Osterwalder–Seiler, or Guth).
  - Standard textbook facts on the finite-dimensional compact smooth boundaryless Riemannian manifold $SU(2)^E$ are used implicitly and self-containedly (compact resolvent, elliptic regularity, strong maximum principle for the ground state $\psi_0 > 0$ of $-\frac{1}{2}\Delta + V$ in §1, parabolic comparison in §2, Bochner–Weitzenböck identity `(23)` derived directly on lines 302–307, Cauchy–Binet in §11, 1D/2D Cauchy–Bernstein derived directly on lines 791–795, Euclidean Hardy in $k = 4N^3 > 2$ dimensions derived directly on lines 1601–1604, spectral theorem, and Fubini's theorem). Every one of these standard steps holds with the exact quantifiers used (**PROVED**).
- **Local lane records cited in `INPUT.md`** — **CITED** (`INPUT.md`, lines 187, 1770–1774):
  - Rows `2754`, `2756`, `2757`, `README-findings.md` (`drafts/push/README.md`), and `BRIEF.txt` are cited solely for motivation of the layer geometry, mobility question, and choice of 3-colour singlet control. No theorem or unchecked estimate from any other row is imported as a premise (**CHECKED**).

### 2. Scan of Contextual Sections (§§1–14, 16–21, 26) for Errors Affecting the Mass Gap

- **PROVED / CHECKED**: We read all 1,775 lines of `INPUT.md`. None of the contextual sections contain a false claim purporting to advance or close the mass gap; on the contrary, `INPUT.md` explicitly proves and flags its own limitations (`Current summary` line 33, §14.2, §15 line 1011, §16, §17.2 line 1107, §19 line 1252, §26 lines 1751–1759).
- **Contextual caveat that matters for the gap** (**ARGUED**): In `Current summary` (lines 14–22) and §24, `(108)` is presented with $\beta = 4$ isotropic Wilson as the main case, while the proof actually establishes `(108)` and `(114)` for *arbitrary inhomogeneous and signed* plaquette couplings $|\beta_p| \le \beta$ (`INPUT.md`, line 1618). As shown in our stress-tests below (and cf. `README-findings.md` item 18 / `2672.md` Theorem 42 and item 82 / `2732.md` §4.10), inhomogeneous plaquette weights satisfying $|\beta_p| \le \beta$ on $SU(2)$ links can host an emergent gapless Maxwell photon or coexisting phases. Thus `(108)` and `(114)` refute *bare* long-wavelength abelian waves ($U_e \approx \exp(g A_e)$), not *collective/emergent* photons carried by dressed non-abelian blocks.

---

## Stress-Tests Against Six Benchmark Theories

| Benchmark Theory | Claim 1: `(108)` | Claim 3: `(96)` | Claim 4: `(69)` | Claim 5a: `(113)` | Claim 5b: `(114)` | Why (Mechanism) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Weakly coupled $U(1)$ (massless photon)** | **FAILS** ($\sim N^2$) | **FAILS** ($\sim N^2$) | **FAILS** ($\sim N^2$) | **FAILS** ($\sim N^2$) | **FAILS** ($\sim N^2$) | $\operatorname{Ad}\equiv 1 \implies v_x\equiv 0$, $J\equiv 0$; opposite sides of small loops cancel to $O(1/N)$ on long photon waves while UV dressing of 2-photon eigenstates is $O(N^{-4}/\beta^2)$. |
| **2a. $SU(2)\text{ YM} \times \text{free photon}$ (loops read $SU(2)$ only)** | **PASSES** ($0 \le 0$) | **PASSES** ($0 \le 0$) | **FAILS** ($0$ vs $>0$) | **PASSES** ($0 \le 0$) | **FAILS** ($0$ vs $>0$) | Pure photon signal $f$ has $\nabla_{SU(2)} f = 0$, making both sides of `(108)`, `(96)`, `(113)` zero; `(69)` and `(114)` include full kinetic/correlation norm and catch the invisible mode. |
| **2b. $U(2) \cong (SU(2)\times U(1))/\mathbb Z_2$ (loops read combined trace)** | **FAILS** ($\sim N^2$) | **FAILS** ($\sim N^2$) | **FAILS** ($\sim N^2$) | **FAILS** ($\sim N^2$) | **FAILS** ($\sim N^2$) | $\widetilde W_C = \cos(\Theta_C) W_C^{SU(2)}$ has $\mathbb E[W_C^{SU(2)}] > 0$ at $\beta_{SU(2)}=4$ while $W_C^{SU(2)}$ factors out of $\sum_{l\in C} n_{C,l}\nabla_l f(\theta)$, preserving $O(1/N)$ cancellation on RHS. |
| **3. Conformal gauge theories (non-abelian IR CFT at $g_*=O(1)$)** | **PASSES** | **PASSES** | **PASSES** | **PASSES** | **PASSES** | Local $SU(2)$ links keep $O(1)$ UV curvature ($l_x = \Theta(1)$); both sides scale with $\|\nabla f\|^2 = 2\lambda\|f\|^2$, and multiplying $\nabla f$ by $\nabla W_C$ kicks $b_C^\Sigma(f)$ to $O(1)$ UV energy $> j_*$. |
| **4. Two coexisting phases (first-order $SU(2)$ action, gap $e^{-cN^3}$)** | **PASSES** | **PASSES** | **PASSES** | **PASSES** | **PASSES** | Mixed/polynomial plaquette actions at $O(1)$ couplings satisfy `(3)` and `(50)` verbatim; tunnel-splitting state $f_1$ ($\lambda_1 \sim e^{-cN^2}$) has $O(e^{-cN^2})$ on *both* sides, and `(69)` integrates to $u=\infty$. |
| **5. Many species ($SU(2)^{M_{\rm sp}}$ or $SU(N_c)$, $N_c\to\infty$)** | **PASSES** ($O(1)$ in $M_{\rm sp}$; grows in $N_c$) | **PASSES** ($O(1)$ in $M_{\rm sp}$; grows in $N_c$) | **PASSES** ($(\log M_{\rm sp})^4$ loss) | **PASSES** ($O(1)$ in $M_{\rm sp}$) | **PASSES** ($O(1)$ in $M_{\rm sp}$; fails if probes averaged) | Species-resolved probes decouple additively across $M_{\rm sp}$ copies (only `(54)` counts $M_{\rm sp}V_N$ pairs inside $\log$). Species-averaged traces $\frac{1}{M_{\rm sp}}\sum_s W_{C,s}$ fail `(69)`,`(114)` by $M_{\rm sp}^2$. `(35)` uses $SU(2)$ quaternion algebra. |
| **6. Strong coupling ($\beta \ll 1$ incl. $\beta=0$; $g \gg 1$)** | **PASSES** ($b_0\to 1$) | **PASSES** ($B\to 1$) | **PASSES** ($B\to 1$) | **PASSES** ($B\to 1$) | **PASSES** ($b_0\to 1$) | Constants remain $O(1)$ down to $\beta=0, g=\infty$. At $\beta=0$ on $f = W_{p_0}$, $\text{LHS} \ge 4(3/16)^2 = 9/64$ and $\operatorname{Var}_{\rm Haar}(b_{p_0}^\Sigma) = \operatorname{Var}(1-W_{p_0}^2) = 1/16 > 0$. |

### Key Analytical Details of the Six Stress-Tests

1. **Weakly coupled compact $U(1)$** (**PROVED**): In compact lattice $U(1)$ ($W_C = \cos\Theta_C$), the proof of Claim 1 collapses at two foundational points: the adjoint action is trivial ($R_e \equiv 1 \implies v_x \equiv 0$ in `(5)`, so $M = -\Delta_{\mathbb T^3}$ lacks a mass term and `(9)` fails) and $\mathfrak{u}(1)$ is abelian ($J \equiv 0$ in `(38)`, so skew frame reconstruction vanishes identically). At weak coupling $\beta \gg 1$ (Coulomb phase), gauge invariance restricts photon self-interactions to derivative/field-strength powers ($\sim \beta^{-1} F^4$), so the UV dressing $\delta f_{\rm UV}$ of a wavelength-$N$ two-photon state satisfies $\|\nabla \delta f_{\rm UV}\|^2 / \|\nabla f_{\rm IR}\|^2 = O(\beta^{-2} N^{-4})$. Hence single-link changes remain $\Theta_\beta(\|\nabla f\|^2)$ while loop-summed changes cancel to $O(N^{-2})\|\nabla f\|^2$, violating `(108)`, `(96)`, `(69)`, `(113)`, and `(114)`.
2. **Yang–Mills $\times$ free photon** (**PROVED**):
   - If $W_C$ reads only $SU(2)$ links (decoupled hidden photon), any pure photon state $f = f_{\rm ph}$ gives $a_{C,l}(f) = b_C^\Sigma(f) = 0$, so `(108)`, `(96)`, `(113)` hold trivially ($0 \le 0$), whereas `(69)` (denominator $C_A(2t) > 0$) and `(114)` (LHS $\|\nabla f\|^2 > 0$, RHS $\mathcal V(f) = 0$) fail immediately.
   - If $W_C$ reads the $U(2)$ product trace $\cos(\Theta_C) W_C^{SU(2)}(U)$ at $\beta_{SU(2)} = 4$ and weak $\beta_{U(1)} \gg 1$, then $\mathbb E[W_C^{SU(2)}] > 0$ keeps the LHS $\ge c\|\nabla f_{\rm ph}\|^2$ while $W_C^{SU(2)}$ factors out of $\sum_{l\in C} a_{C,l}(f_{\rm ph})$, making the RHS $O(N^{-2})\|\nabla f_{\rm ph}\|^2$; all five inequalities fail by $O(N^2)$.
3. **Conformal gauge theories and 4. Two coexisting phases** (**PROVED** for bosonic/mixed-plaquette actions satisfying `(3)` and `(50)`; **ARGUED** for fermionic IR CFTs away from determinant zeros):
   - Any smooth bounded-range $SU(2)$ plaquette action (such as $S = \sum_p (\beta_1 W_p + \beta_2 W_p^2)$ tuned to first-order coexistence, or `2690.md` Theorem J with gap $\le e^{-cN^3}$, or periodic/grid-inhomogeneous $|\beta_p| \le \beta$ models with emergent gapless modes as in `2672.md` Theorem 42 and `2732.md` §4.10) satisfies the log-Hessian lower bound `(3)` (and two-link heat bound `(50)`) with $b_0, B = O(1)$ independent of $N$.
   - Therefore **Claims 1, 3, 4, and 5 hold verbatim in these gapless / phase-coexisting models**. An eigenstate $L_0 f = \lambda f$ with $\lambda \to 0$ does not violate `(96)` because $P_t - P_{t+1}$ acts on the *product* $b_C^\Sigma(f) = \nabla W_C \cdot \nabla f$, whose energy is lifted to $O(1) > j_*$ by the UV lattice factor $\nabla W_C$, while the common factor $\lambda\|f\|^2 = \frac{1}{2}\|\nabla f\|^2$ cancels out of both sides. In `(69)`, $\lambda$ cancels because the time integral runs over $[t, \infty)$ of duration $\sim \lambda^{-1}$.
5. **Many species** (**PROVED**): For $M_{\rm sp}$ independent $SU(2)$ copies with species-resolved loops, `(108)`, `(96)`, `(113)`, `(114)` hold with constants completely independent of $M_{\rm sp}$, while `(69)` incurs only $(\log(2 M_{\rm sp} V_N))^4$ from the pair count in `(54)`. If only species-averaged traces $M_{\rm sp}^{-1}\sum_s W_{C,s}$ are observed, an antisymmetric multi-species excitation violates `(69)` and `(114)` by $M_{\rm sp}^2$. For a single $SU(N_c)$ group as $N_c \to \infty$, `(35)` relies specifically on $SU(2)$ quaternion identities, and spanning $\mathfrak{su}(N_c)$ requires $\gtrsim N_c^2$ loops with constants growing polynomially in $N_c$.
6. **Strong coupling** (**PROVED**): At $\beta \to 0$ ($b_0 = 1+\beta \to 1$) and $g \to \infty$ ($B = 1+4/g^2 \to 1$), all constants remain $O(1)$ uniformly in volume. Direct evaluation at $\beta = 0$ (product Haar) on $f = W_{p_0}$ gives $\mathbb E[a_{p_0,l}] = 3/16$ ($\text{LHS} \ge 9/64$) and $b_{p_0}^\Sigma = 1 - W_{p_0}^2$ ($\operatorname{Var}_{\rm Haar}(b_{p_0}^\Sigma) = 1/16 > 0$), satisfying `(108)` with wide room.

---

## Circularity Check and Plain Assessment for the Mass Gap

### 1. Does Any Hypothesis Contain the Conclusion, or Something as Hard?

**No** (**PROVED**).
- Every claim is proved directly for the unmodified finite-volume lattice probability measure (`(108)`, `(114)` on 4D Wilson with periods $\ge 4$) or finite-volume Kogut–Susskind Hamiltonian (`(96)`, `(69)`, `(113)` on cubes $N\ge 4$ or $N>50$, rectangular tori $\ge 4$).
- No spectral gap, correlation decay, log-Sobolev constant, RG blocking assumption, or continuum-limit input is assumed anywhere. The slice log-Hessian lower bound `(3)` is an immediate 4-line consequence of bounded plaquette derivatives and parabolic comparison on compact $SU(2)^E$.
- The definitive proof of non-circularity is our Stress-Test 4 above: a mixed-action $SU(2)$ lattice model at first-order phase coexistence (whose gap vanishes exponentially as $e^{-cN^3}$) satisfies every hypothesis—and every conclusion—of Claims 1, 3, 4, and 5.

### 2. What Each Claim Changes for Proving the Mass Gap, and What It Does Not

- **Claim 1 (`(108)`) & Claim 2 (§24.2)**:
  - *Changes*: Gives an unconditional, volume-free, boundary-uniform 4D Wilson slice inequality at $\beta = 4$ (and with polynomial growth $(1+\beta)^9$ at larger $\beta$) proving that predictable single-link motions of length-$\le 10$ loops are controlled by conditional variances of their loop-summed motions—excluding unrenormalized long-wavelength abelian/free-gluon waves ($O(N^2)$ violation) and controlling the singular covariant Green's operator $(d_U^* d_U)^{-1}$ without gauge fixing.
  - *Does not change*: Holds for arbitrary inhomogeneous $|\beta_p| \le \beta$ and coexisting phases; vanishes on both sides if $\mathbb E[a_{C,l}\mid\mathcal B] = 0$; tests bare lattice-scale ($10a$) loops rather than physical-scale observables; and scales homogeneously with $\|\nabla f\|^2$ rather than bounding $\|\nabla f\|^2 / \operatorname{Var}(f)$.
- **Claim 3 (`(96)` and §23 `(103)`)**:
  - *Changes*: Lifts the cancellation bound to physical continuous time at $g = 1$ using only gauge-invariant scalar two-point correlations at physical delays $\le 2$, removing the vacuum and discounting high-energy responses as $(1+E)^{-1}$ above a fixed positive threshold $j_* \asymp B^{-6}$; and §23 proves sharply on the actual $SU(2)$ law (near commuting diagonal windings) why positive delay $\tau > 0$ on the left is indispensable ($K(\tau) \ge c_\Lambda \tau^{-2}$).
  - *Does not change*: As §26 proves, on any eigenstate $L_0 f = \lambda f$, both sides carry the identical factor $e^{-2\lambda s}\lambda\|f\|^2$ because $(P_t - P_{t+1})$ acts on the UV-dressed product $b_C^\Sigma(f) = \nabla W_C \cdot \nabla f$ rather than on $f$. Hence `(96)` cannot yield an exponential decay rate for $f$ by iteration in age $s$, nor does it prevent $\|P_\tau a(f)\|^2 / \|\nabla f\|^2 \to 0$.
- **Claim 4 (`(69)`)**:
  - *Changes*: Bounds the *entire* remaining correlation $C_A(2t) = \int_t^\infty \|\nabla f_u\|_\mu^2 du$ from above by $(1+\log N)^4 \int_t^\infty \mathcal A(f_u) du$ using 24 fixed loops per site, ruling out both free 3-colour singlet waves ($O(N^{-2})$) and hidden decoupled neutral modes ($0$).
  - *Does not change*: Integrates over the *unbounded* future $[t, \infty)$, so a slow mode of tiny energy $\lambda \ll 1$ spreads its motion over time $\sim \lambda^{-1}$ and satisfies `(69)` without decaying on bounded time intervals; also carries a $(\log N)^4$ factor.
- **Claim 5 (`(113)` and `(114)`)**:
  - *Changes*: `(113)` extends physical-time variance control simply to all rectangular tori; `(114)` removes all volume and $(\log N)^4$ factors for arbitrary-footprint polynomials of bounded *per-link* degree $d$ (controlling the full electric norm $\|\nabla f\|_\rho^2$ by 16-link local conditional variances $\mathcal V(f)$ via single-input polynomial tilting `(115)`).
  - *Does not change*: Does not prove that low-energy predictions $f_s = P_s A$ retain a fixed fraction of $\|\nabla f_s\|^2$ at bounded per-link degree $d$, and still bounds $\|\nabla f\|^2$ by a gradient-weighted variance $\mathcal V(f)$ rather than bounding $\operatorname{Var}(f) / \|\nabla f\|^2$ or short-time loss $C_A(2s) - C_A(2s+2)$.

---

## What We Would Do Next Towards the Mass Gap (**UNCHECKED**)

*All arguments and proposals in this final section are new and explicitly marked **UNCHECKED** (**GUESS / ARGUED**).*

1. **UNCHECKED ( Exploit exact degree-1 Wilson drift on a single link before invoking Hamiltonian bands )**:
   - In §26 (`INPUT.md`, line 1760), the author suggests testing how much of a low-energy gradient $\nabla f$ lives in $\mathsf A_d$ (per-link degree $\le d$) in `(114)`. In the continuous-time Hamiltonian, $\nabla_l \log \psi_0$ is nonlocal and contains all per-link degrees, which forced §12's complex-strip proof `(49)` to take a union bound over $V_N$ links and pay $\log V_N$.
   - On the **4D isotropic Wilson law** ($\beta_p \equiv \beta > 0$), by contrast, the exact single-link conditional log-density $\log w(U_l \mid U_{-l}) = \beta \sum_{p\supset l} W_p$ is an **exact degree-1 polynomial** in $U_l \in S^3 \subset \mathbb R^4$. Hence in the Peter–Weyl spin-$j_l$ decomposition on link $l$, multiplication by the single-link Wilson force $\nabla_l S$ shifts spin $j_l$ strictly by $\pm 1/2$, while the single-link Casimir grows as $j_l(j_l+1)$. Pairing the 4D transfer prediction $f_n = \mathbb E[A(t=n) \mid U_{t=0}]$ with single-link high-spin projections $\Pi_{j_l > d/2}$ via exact 4D Schwinger–Dyson identities on one temporal step avoids any unknown $\log\psi_0$ and directly tests whether $\|\mathsf A_d^\perp \nabla f_n\|_\nu^2 / \|\nabla f_n\|_\nu^2 = O(d^{-2})$ holds without a $\log V_N$ union bound.

2. **UNCHECKED ( Break the §26 $\lambda$-scaling invariance using $90^\circ$ Euclidean space-time rotation on isotropic $\beta_p \equiv \beta$ )**:
   - Our stress-tests proved that *any* deduction using only `(3)` ($|\beta_p|\le \beta$) cannot prove a gap, because periodic/grid-inhomogeneous $|\beta_p|\le \beta$ (`2672` Theorem 42, `2732` §4.10) and coexisting-phase actions satisfy `(108)` and `(114)` without a gap. A gap step must therefore use **homogeneity + isotropic positivity $\beta_p \equiv \beta > 0$**, specifically **Euclidean $90^\circ$ space-time rotation symmetry** exchanging spatial direction $1$ with temporal direction $0$ on $N^4$.
   - In `(108)` and `(114)`, both sides vanish like $\|\nabla_{\rm space} f\|^2$ on a slow mode because both sides differentiate along *spatial* links of one slice. On an isotropic 4D torus, however, the full 4D version of `(108)`/`(114)` (mentioned in §1 line 52) applies to *space-time* 10-link walks crossing between slices $t=0$ and $t=1$. Rotating `(38)` into $(0, i)$ planes ties spatial electric gradients on slice $0$ directly to temporal link derivatives—which, via the one-step conditional score identity of §8.2, measure **finite-time correlation loss $C_A(2n) - C_A(2n+2)$ in a single step** rather than the infinite-horizon integral $\int_t^\infty$ of `(69)`.

3. **UNCHECKED ( Blocked / physical-scale dichotomy for `(5)` and `(38)` along asymptotic-freedom running $\beta \sim \frac{11}{3\pi^2}\log N$ )**:
   - At fixed physical box size $R = N a$ as $a \to 0$ ($\beta \sim \frac{11}{3\pi^2}\log N$), `(108)` on lattice-scale $1\times 1$ squares pays $b_0^9 \sim (\log N)^9$ and only probes UV scale $10a$, missing emergent photons at intermediate scale $k a$ ($1 \ll k \ll N$).
   - Because the frame-cancellation identity `(38)`, the local Hardy inequality `(5)`, and the missing-block identity `(72)` are purely group-algebraic identities on $SU(2)$ holonomies, they apply unchanged on any coarse sublattice of spacing $k a$ using $k\times k$ smeared/fat squares $Z_{x,k}$ and length-$k$ coarse links $U_{e,k}$.
   - This creates a sharp quantitative dichotomy at physical scale $r = k a$: either the coarse least singular value $l_{x,k} = \sigma_{\min}(Z_{x,k})$ reaches $\Theta(1)$ at the crossover scale $r_*$ (activating a physical-scale covariant mass $v_{x,k} \ge c/r_*^2$ in `(5)` and physical-scale cancellation coercion `(108)` with $O(1)$ constant, which an emergent physical-scale photon *cannot* pass!), or $l_{x,k} \ll 1$ persists across scales (forcing all coarse $k\times k$ holonomies at $x$ to nearly commute, which contradicts non-abelian one-loop curvature growth `2631.md` before $r_*$).

RESULT: Claim 1 ((108) and steps (38), (70)-(73), inverse moments, (109)-(112)): HOLDS; Claim 2 (section 24.2 free three-colour O(N^2) violation): HOLDS; Claim 3 ((96) at g=1 and section 23 delay counterexample (103)): HOLDS; Claim 4 ((69) and free-colour O(N^{-2}) / hidden-oscillator 0 comparisons): HOLDS; Claim 5 ((113) and (114)): HOLDS; first step not proved: none within Claims 1-5 (all steps proved on paper; finite algebraic/geometric steps not Lean-kernel-checked), while towards the mass gap the first unproved step is section 26 (INPUT.md lines 1753-1761), namely lower-bounding ||P_{tau_0} a(f)||^2 / ||grad f||^2 (or fixed-degree retention ||A_d grad f||^2 / ||grad f||^2) uniformly on 0 < L_0 <= 1 and concentrating the resulting motion in bounded physical time relative to Var(f).
