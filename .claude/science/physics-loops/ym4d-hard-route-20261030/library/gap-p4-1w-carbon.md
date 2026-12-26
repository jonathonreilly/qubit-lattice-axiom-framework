# Engine Round 4 on the One-Wall Monotone and Neutral-Covering Exit (Row 2083)

- **Queue item:** Q9 (`FINISH.md` row 2083)
- **Model:** Carbon
- **Target:** Clay Millennium Problem (four-dimensional quantum Yang-Mills existence and mass gap for compact simple $G$; consumer `Theorem CUB` in `ym4d-term/GapChain/CubicSeed.lean`, rows 1930/1932, via frozen proof tree `library/gap-crux-skeleton-combined.md`, row 2048, Sections 0a, 0b, 3.8, 4.5, 4.6, 8)
- **Prior credits:** Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account of Balaban's program; Tadeusz Balaban for his renormalization-group papers; Martin Luscher, Rajamani Narayanan, Peter Weisz, and Ulli Wolff for the Schrodinger functional; lane rows 720, 1930, 1932, 2048, 2059, 2060, 2061, 2064, 2067, 2068, 2071, 2072, 2074, 2076, 2077, 2078, 2079.
- **Claim labels:** `PROVED`, `CITED`, `ARGUED`, `GUESSED`.

---

## 0. Problem Scope, Dependencies, and Frozen Constraints (`CITED`)

We work on `FINISH.md` row 2083 (queue item Q9): Round 4 on the one-wall engine monotone, paired with an exit that controls the neutral sector and feeds `Theorem CUB` (`ym4d-term/GapChain/CubicSeed.lean`, rows 1930/1932) through row 2079's polynomial pressure-interval carry (`library/gap-uvfix-astra62.md`).

### 0.1 Binding Constraints from the Frozen Skeleton (`library/gap-crux-skeleton-combined.md`, Row 2048)

1. **Section 0a (check 2059, `CITED`):**
   - **C6 / C12:** Keep `ExpClusters` as the formal target and `Theorem CUB` (`CubicSeed.massGap_of_cubic`) as the cubic entry, with odd $L \ge 13$, $q = L^3 \ge 2197 \ge 256$ (or $q = 256$), seed budget fixed strictly below $\frac{q-1}{81}$ in advance, and an even physical side $n_0 > 0$ fixed at one reference cutoff $K_{j_*}$ before inspecting finer cutoffs $K_j > K_{j_*}$.
   - **C8:** Exceptional groups $G_2, F_4, E_8$ have trivial center; universal steps must be center-free.
   - **C15:** Engine leaf P4 requires a **net** gain $\kappa_{\mathrm{net}} = (\frac{2}{3} + \eta_0) g_1(G)$ per unit logarithmic scale ($\eta_0 > 0$ fixed, every step loss paid), initialized by P3 and converted into a periodic cubic seed at exit by M4.
2. **Section 0b (checks 2074 and 2076, `CITED`):**
   - **S1 (check 2074):** Unanchored opposite-face Schrodinger-functional moves suffer Weyl-conjugate collapse (losing half the curvature at finite coupling), and single-line temporal anchors admit near-Weyl punctured defects costing only $12\beta$. Moving **one outer wall** against an identity wall eliminates both defects cleanly.
   - **S2 (check 2076):** Any stiffness determined solely by normalized flat-wall response data bounds only the nonsinglet wall fraction ($1 - p_{\mathbf{1},\mathbf{1}} \le \frac{2}{c_*} H_{\mathrm{1w}}$; for $\mathrm{SU}(2)$, $1 - p_{00} \le H_{\mathrm{1w}}$). Excited wall singlets exist at every $\beta > 0$, and an independent neutral spectator factor raises $\Phi$ by $(q^4 - q^2) D^2 \log(3/2)$ while keeping $H_{\mathrm{1w}} = 0$. Therefore Form A must **either**:
     - **(Route S2-ii, pure-Wilson neutral-charged relation):** pair $H_{\mathrm{1w}}$ with an action-specific identity/inequality of pure isotropic Wilson theory that controls neutral excited states from wall/slab data, **or**
     - **(Route S2-i, neutral-measuring composite monotone):** replace $H_{\mathrm{1w}}$ by a monotone $\mathcal{M}$ that measures neutral data alongside $H_{\mathrm{1w}}$ while preserving the bare P3 start $\le \beta + O(1)$ and the full Gaussian one-loop slope $\ge g_1(G) \log L$ (or strictly above $\frac{2}{3} g_1(G) \log L$ net).
   - **S3 (check 2074 & row 2079):** Row 2079 (`library/gap-uvfix-astra62.md`) proved unconditionally (`route (b)`) that **one** admitted periodic exit $\Phi_{K_*}(m) \le \tau := \frac{q-1}{81}$ with $N = m h_{K_*} \ge 3$ and $q m \le h_{K_*}^\gamma$ ($0 < \gamma < \frac{1}{2}$), combined with its single-radius polynomial choice input `(10)` (strictly weaker than the fixed-side two-cutoff rate `(J)` of row 2075), freezes $n_0 = q^2 n_*$ in advance and gives $\Phi_{K_j}(q^2 m) \le \frac{61}{64}\tau < \tau$ at **every** $j \ge j_*$. Moreover, any engine net rate $\kappa_{\mathrm{net}} = (\frac{2}{3} + \eta_0) g_1$ ($0 < \eta_0 \le \frac{1}{3}$) produces exit side $n_{*, j} \le 2 + C_\varepsilon L^{(r - 1 + \varepsilon) K_j}$ with $r - 1 = \frac{1 - 3\eta_0}{2 + 3\eta_0} < \frac{1}{2}$, which automatically fits $q m_j \le h_{K_j}^\gamma$ for $r - 1 < \gamma < \frac{1}{2}$ (`row 2079` line 90).
3. **Row 2078 (`library/gap-p4-band-carbon.md`, author-only, check 2082 in parallel):** Introduced $H_{\mathrm{1w}}(\Lambda; \beta) = \frac{1}{V}\partial_E^2|_{E=0} W(-a E T, 0)$, proved $H_{\mathrm{1w}} = 2 H_{\mathrm{2w}}$ (`Theorem 3.1`), $H_{\mathrm{1w}}(a, S; \beta) \le b$ (`P3`), the exact stationary-cut $L$-slab sewing identity $H_{\mathrm{1w}}(d a, S) - H_{\mathrm{1w}}(L d a, S) = \frac{d}{n A}\bigl(u_d(\mathbf{1}) - L \mathbb{E}_{P_{d, (L-1)d}}[u_d]\bigr)$ (`Theorem 3.2`), zero-wall-loss Frullani scaling (`Theorem 4.1`), and the four-step spectral purity bound $\Phi_\beta(N; q) \le \sum_{r=0}^3 q^{4-r} \Theta_\beta(N; \Sigma_r)$ (`Theorem 5.1`), leaving open `Lemma P4-1W-BAND` and the neutral-sector exit `H-M4-1W`.


---

## 1. Exact Kernel-Fidelity Identity and Pure-Wilson Slice-Pinning Exit Covering the Neutral Sector (Route S2-ii)

We follow the group conventions of row 2078 §1.1 (`CITED`, rows 2060, 2064, 2072): $G$ is any compact connected simple Lie group with Lie algebra $\mathfrak{g}$ ($D = \dim \mathfrak{g}$), faithful unitary representation $\rho : G \to \mathrm{U}(d_\rho)$ without trivial summands, invariant inner product $\langle X, Y \rangle = -\frac{1}{d_\rho}\operatorname{Re}\operatorname{Tr}_\rho(X Y)$, normalized real trace $t_\rho(g) = \frac{1}{d_\rho}\operatorname{Re}\operatorname{Tr}_\rho(g) \in [-1, 1]$, unit Cartan generator $H \in \mathfrak{g}$ ($\|H\| = 1$), $c_H := -\operatorname{Tr}_{\mathfrak{g}}((\operatorname{ad} H)^2) > 0$, $c_* := \frac{c_{\mathrm{ad}}}{4 D} > 0$ (`row 2072` eq. (10)), and four-dimensional one-loop stiffness rate
$$
g_1(G) = \frac{11 c_H}{24 \pi^2}, \qquad g_1(\mathrm{SU}(2)) = \frac{11}{3 \pi^2} \quad (d_\rho = 2,\; c_H = 8). \tag{1.1}
$$
At homogeneous plaquette coupling $\beta > 0$, we use shifted plaquette weights $w_\beta(U_p) := \exp\bigl(-\beta(1 - t_\rho(U_p))\bigr) \in [e^{-2\beta}, 1]$ and normalized Haar measure on every link.

### 1.1 General-$G$ `TorusData` Properties and Exact Two-Bound Spectral Inequality for $\Delta_{\mathrm{per}}$ (`PROVED`)

For any periodic spatial three-torus $\Sigma = \mathbb{Z}_{L_1} \times \mathbb{Z}_{L_2} \times \mathbb{Z}_{L_3}$ ($L_1, L_2, L_3 \ge 1$, $|\Sigma| = L_1 L_2 L_3$), let $\Omega_\Sigma := G^{3|\Sigma|}$ be the compact manifold of spatial link configurations with normalized product Haar measure $dU$. Write
$$
M_s(U)^2 := \prod_{p \subset \Sigma} w_\beta(U_p) \in \bigl[e^{-6\beta|\Sigma|}, 1\bigr], \qquad
C(U, W) := \int_{G^{|\Sigma|}} \prod_{x \in \Sigma, \mu \in \{1,2,3\}} w_\beta\bigl(U_{x,\mu} \tau_{x+\hat{\mu}} W_{x,\mu}^{-1} \tau_x^{-1}\bigr) \prod_{x \in \Sigma} d\tau_x. \tag{1.2}
$$
Note that $M_s(\mathbf{1}) = 1$, $C(U, W) = C(W, U) \in [e^{-6\beta|\Sigma|}, 1]$, and $C(U^g, W^h) = C(U, W)$ for all spatial gauge transformations $g, h \in G^{|\Sigma|}$. By Schur orthogonality and tensor-power expansion of $w_\beta$ (`row 2072` §Compact connected simple groups, `CITED` GL3 of Ethan Sussman and Levent Alpoge), the symmetric integral kernel $K_1(U, W) := M_s(U) C(U, W) M_s(W)$ defines a self-adjoint, positive semidefinite, trace-class transfer operator $T_\Sigma$ on $L^2(\Omega_\Sigma)$ vanishing on $\mathcal{H}_{\mathrm{inv}}^\perp$, with eigenvalues $\lambda_0(\Sigma) > \lambda_1(\Sigma) \ge \lambda_2(\Sigma) \ge \dots \ge 0$ ($\lambda_0(\Sigma)$ simple by strict positivity $K_1(U, W) \ge e^{-12\beta|\Sigma|} > 0$). For every integer $d \ge 1$, write
$$
Z_\beta^{\mathrm{per}}(d \times \Sigma) := \int_{\Omega_\Sigma} K_d(U, U)\, dU = \operatorname{Tr}(T_\Sigma^d) = \lambda_0(\Sigma)^d \bigl(1 + \Theta_\beta(d; \Sigma)\bigr), \qquad
\Theta_\beta(d; \Sigma) := \sum_{\alpha \ge 1} \left(\frac{\lambda_\alpha(\Sigma)}{\lambda_0(\Sigma)}\right)^d \ge 0, \tag{1.3}
$$
where $K_d(U, W)$ is the $d$-fold iterated kernel of $K_1$. Define the **periodic time-doubling defect**
$$
\Delta_{\mathrm{per}}(d; \Sigma; \beta) := 2 \log Z_\beta^{\mathrm{per}}(d \times \Sigma) - \log Z_\beta^{\mathrm{per}}(2 d \times \Sigma). \tag{1.4}
$$

**Proposition 1.1 (General-$G$ `TorusData` axioms and exact double spectral bound for $\Delta_{\mathrm{per}}$, `PROVED`).** *Let $G$ be any compact connected simple Lie group and $\beta > 0$.*
1. **(Verification of `TorusData` for every compact simple $G$):** *The untwisted periodic partition functions $W(L_0, L_1, L_2, L_3) := Z_\beta^{\mathrm{per}}(L_0 \times L_1 \times L_2 \times L_3)$ ($L_\mu \ge 3$) satisfy all hypotheses of `TorusData` (`lean/gapchain/GapChain/TheoremS.lean` lines 451–458): strict positivity, axis-permutation symmetry, trace submultiplicativity $W(a+c, \Sigma) \le W(a, \Sigma) W(c, \Sigma)$, discrete log-convexity $W(a+1, \Sigma)^2 \le W(a, \Sigma) W(a+2, \Sigma)$, and linear-area lower bound $\log W(a, b, L_2, L_3) \ge -12 \beta L_2 L_3 a b$.*
2. **(Exact all-range spectral lower bound on $\Delta_{\mathrm{per}}$):** *For every integer $d \ge 1$ and every $\Sigma$, put $\Theta := \Theta_\beta(d; \Sigma) \ge 0$. Then*
   $$
   \Delta_{\mathrm{per}}(d; \Sigma; \beta) = \log\!\left(\frac{(1 + \Theta)^2}{1 + \Theta_\beta(2d; \Sigma)}\right) \ge \max\!\left(\log(1 + \Theta),\; \log\!\left(\frac{(1 + \Theta)^2}{1 + \Theta^2}\right)\right) \ge 0. \tag{1.5}
   $$
3. **(Quantitative neutral-inclusive thresholds):** *For every $d \ge 1$ and $\Sigma$:*
   - *If $\Delta_{\mathrm{per}}(d; \Sigma; \beta) \le \frac{4}{7}$, then $\Theta_\beta(d; \Sigma) < \frac{1}{2}$ (valid across the entire half-line $\Theta \in [0, \infty)$ without an a priori cap on $\Theta$).*
   - *If $\Delta_{\mathrm{per}}(d; \Sigma; \beta) \le \frac{19}{100000}$, then $5041 \, \Theta_\beta(d; \Sigma) \le \frac{95779}{99981} < \frac{24}{25} < 1$.*
   - *If $\Delta_{\mathrm{per}}(d; \Sigma; \beta) \le \frac{1}{10084}$, then $5041 \, \Theta_\beta(d; \Sigma) \le \frac{5041}{10083} < \frac{1}{2}$.*

*Proof.* (1) Positivity and axis symmetry are immediate from $w_\beta(U_p) = w_\beta(U_p^{-1}) > 0$ and product Haar invariance under lattice axis permutations. With $x_\alpha := (\lambda_\alpha / \lambda_0) \in [0, 1]$, $\Theta_\beta(a+c; \Sigma) = \sum_{\alpha \ge 1} x_\alpha^{a+c} \le (\sum_{\alpha \ge 1} x_\alpha^a)(\sum_{\alpha \ge 1} x_\alpha^c) = \Theta_\beta(a; \Sigma)\Theta_\beta(c; \Sigma)$, giving $1 + \Theta_\beta(a+c) \le (1 + \Theta_\beta(a))(1 + \Theta_\beta(c))$ and $W(a+c, \Sigma) \le W(a, \Sigma) W(c, \Sigma)$. By Cauchy-Schwarz in $\ell^2$ applied to $u_\alpha := \lambda_\alpha^{a/2} \ge 0$ and $v_\alpha := \lambda_\alpha^{(a+2)/2} \ge 0$,
$$
W(a+1, \Sigma)^2 = \Bigl(\sum_{\alpha \ge 0} u_\alpha v_\alpha\Bigr)^2 \le \Bigl(\sum_{\alpha \ge 0} u_\alpha^2\Bigr)\Bigl(\sum_{\alpha \ge 0} v_\alpha^2\Bigr) = W(a, \Sigma) W(a+2, \Sigma).
$$
Finally, $a \times b \times L_2 \times L_3$ has $6 a b L_2 L_3$ plaquettes, each with $w_\beta(U_p) \ge e^{-2\beta}$, so $W(a, b, L_2, L_3) \ge e^{-12\beta L_2 L_3 a b}$.

(2) Factoring $\lambda_0(\Sigma)^{2d}$ from numerator and denominator of $Z_\beta^{\mathrm{per}}(d \times \Sigma)^2 / Z_\beta^{\mathrm{per}}(2d \times \Sigma)$ cancels $\lambda_0(\Sigma)$ identically and gives $\exp(\Delta_{\mathrm{per}}) = \frac{(1 + \Theta)^2}{1 + \Theta_\beta(2d; \Sigma)}$. Put $y_\alpha := (\lambda_\alpha(\Sigma)/\lambda_0(\Sigma))^d \in [0, 1]$ for $\alpha \ge 1$. First, $y_\alpha^2 \le y_\alpha$ for every $\alpha \ge 1$, so $\Theta_\beta(2d; \Sigma) = \sum_{\alpha \ge 1} y_\alpha^2 \le \sum_{\alpha \ge 1} y_\alpha = \Theta$, giving $\frac{(1+\Theta)^2}{1 + \Theta_\beta(2d; \Sigma)} \ge \frac{(1+\Theta)^2}{1+\Theta} = 1 + \Theta$. Second, $\sum_{\alpha \ge 1} y_\alpha^2 \le (\sum_{\alpha \ge 1} y_\alpha)^2 = \Theta^2$, giving $\frac{(1+\Theta)^2}{1 + \Theta_\beta(2d; \Sigma)} \ge \frac{(1+\Theta)^2}{1+\Theta^2}$. Combining both gives (1.5).

(3) Suppose $\Theta \ge \frac{1}{2}$. If $\frac{1}{2} \le \Theta \le 1$, then $g(\Theta) := \frac{(1+\Theta)^2}{1+\Theta^2}$ satisfies $g'(\Theta) = \frac{2(1-\Theta^2)}{(1+\Theta^2)^2} \ge 0$, so $\exp(\Delta_{\mathrm{per}}) \ge g(1/2) = \frac{9}{5}$. If $\Theta > 1$, then $\exp(\Delta_{\mathrm{per}}) \ge 1 + \Theta > 2 > \frac{9}{5}$. Since $\frac{9}{5} = \frac{1 + 2/7}{1 - 2/7}$ and $\log\frac{1+t}{1-t} = 2\sum_{k \ge 0}\frac{t^{2k+1}}{2k+1} > 2 t$ for $t \in (0, 1)$, $\log\frac{9}{5} > \frac{4}{7}$. Hence $\Delta_{\mathrm{per}} \le \frac{4}{7} \implies \Theta < \frac{1}{2}$. Next, for any $x \in (0, 1)$, $\log(1 + \Theta) \le \Delta_{\mathrm{per}} \le x$ and $e^x \le (1 - x)^{-1}$ give $\Theta \le \frac{x}{1 - x}$. At $x = \frac{19}{100000}$, $5041 \Theta \le \frac{5041 \times 19}{99981} = \frac{95779}{99981} < \frac{24}{25}$; at $x = \frac{1}{10084}$, $5041 \Theta \le \frac{5041}{10083} < \frac{1}{2}$. $\square$

### 1.2 Exact Reflection-Positive Kernel-Fidelity Identity and One-Wall Slice-Pinning Bound (`PROVED`)

Let $W_d(U, W) := -\log K_d(U, W)$ be the boundary-pinned free energy on $[0, d]_t \times \Sigma$ (so $W_d(\mathbf{1}, \mathbf{1}) = -\log Z_{\mathrm{wall}}^{(d)}(\mathbf{1}, \mathbf{1})$). Let $\mu_d^{\mathrm{diag}}(dU) := \frac{K_d(U, U)\, dU}{Z_\beta^{\mathrm{per}}(d \times \Sigma)}$ be the single-slice marginal of the periodic torus $d \times \Sigma$.

**Theorem 1.2 (Exact kernel-fidelity identity and one-wall slice-pinning bound on $\Delta_{\mathrm{per}}$, `PROVED`).** *Let $G$ be any compact connected simple Lie group, $\beta > 0$, $d \ge 1$, and $\Sigma$ any spatial three-torus.*
1. **(Reflection-positive fidelity and slice-pinning excess):** *For all $U, W \in \Omega_\Sigma$,*
   $$
   0 < \rho_d(U, W) := \frac{K_d(U, W)}{\sqrt{K_d(U, U) \, K_d(W, W)}} \le 1, \qquad
   \mathcal{E}_d(U, W) := -\log \rho_d(U, W) = W_d(U, W) - \frac{1}{2} W_d(U, U) - \frac{1}{2} W_d(W, W) \ge 0. \tag{1.6}
   $$
2. **(Exact bridge from periodic $\Delta_{\mathrm{per}}$ to slab boundary fidelity):**
   $$
   \exp\bigl(-\Delta_{\mathrm{per}}(d; \Sigma; \beta)\bigr) = \mathbb{E}_{(U, W) \sim \mu_d^{\mathrm{diag}} \otimes \mu_d^{\mathrm{diag}}}\bigl[\rho_d(U, W)^2\bigr], \tag{1.7}
   $$
   *and hence both an upper and a one-wall lower bound hold unconditionally:*
   $$
   1 - \exp\bigl(-\Delta_{\mathrm{per}}(d; \Sigma; \beta)\bigr) \le 8 \, \mathbb{E}_{U \sim \mu_d^{\mathrm{diag}}}\bigl[1 - \rho_d(U, \mathbf{1})\bigr] \le 8 \, \mathbb{E}_{U \sim \mu_d^{\mathrm{diag}}}\bigl[\mathcal{E}_d(U, \mathbf{1})\bigr], \tag{1.8}
   $$
   $$
   \Delta_{\mathrm{per}}(d; \Sigma; \beta) \le 2 \, \mathbb{E}_{(U, W) \sim \mu_d^{\mathrm{diag}} \otimes \mu_d^{\mathrm{diag}}}\bigl[\mathcal{E}_d(U, W)\bigr]. \tag{1.9}
   $$
3. **(Why $\mathcal{E}_d(U, \mathbf{1})$ sees neutral states with $\psi_\alpha(\mathbf{1}) = 0$ whereas $H_{\mathrm{1w}}$ does not):** *Every real gauge-invariant eigenfunction $\psi_\alpha \in \mathcal{H}_{\mathrm{inv}}$ ($\lambda_\alpha > 0$) has a smooth representative $\psi_\alpha(U) = \lambda_\alpha^{-1}\int K_1(U, W)\psi_\alpha(W)\, dW$ satisfying $\psi_\alpha(\exp(\operatorname{Ad}_g X)) = \psi_\alpha(\exp X)$, so $\partial_\theta\big|_{\theta=0}\psi_\alpha(e^{\theta H}) = 0$ and $\partial_\theta^2\big|_{\theta=0}\mathcal{E}_d(e^{\theta H}, \mathbf{1}) = 0$. By contrast, even if an excited neutral eigenstate has $\psi_\alpha(\mathbf{1}) = 0$, $\int_{\Omega_\Sigma} \psi_\alpha(U)^2\, dU = 1$ forces $K_d(U, U) > \lambda_0^d \psi_0(U)^2$ on a positive-measure set of slices $U$, making $\rho_d(U, \mathbf{1}) < 1$ and $\mathcal{E}_d(U, \mathbf{1}) > 0$.*

*Proof.* (1) Since $T_\Sigma$ is real, symmetric, positive semidefinite, and trace class, choose a real orthonormal eigenbasis $\{\psi_\alpha\}_{\alpha \ge 0}$ of $\ker(T_\Sigma)^\perp \subset \mathcal{H}_{\mathrm{inv}}$ with continuous representatives $\psi_\alpha(U) = \lambda_\alpha^{-1}\int K_1(U, Z)\psi_\alpha(Z)\, dZ$. At $d = 1$, $K_1(U, W) = M_s(U)M_s(W) \int d\tau \prod_{x,\mu} w_\beta(U_{x,\mu}\tau_{x+\hat{\mu}} W_{x,\mu}^{-1}\tau_x^{-1})$; expanding each factor $w_\beta(g) = \sum_{\pi \in \widehat{G}} \hat{w}_\beta(\pi) d_\pi \chi_\pi(g)$ ($\hat{w}_\beta(\pi) > 0$) expresses $K_1$ as an absolutely and uniformly convergent positive-definite series, and for $d \ge 2$, $K_d(U, W) = \langle K_1(U, \cdot), T_\Sigma^{d-2} K_1(W, \cdot)\rangle_{L^2} = \sum_{\alpha \ge 0} \lambda_\alpha^d \psi_\alpha(U)\psi_\alpha(W)$ by Parseval's identity (likewise at $d = 1$ by Mercer's theorem on the continuous positive-definite kernel $K_1$ on compact $\Omega_\Sigma$). Thus $v_U := (\lambda_\alpha^{d/2}\psi_\alpha(U))_{\alpha \ge 0} \in \ell^2_{\mathbb{R}}$ satisfies $\|v_U\|_{\ell^2}^2 = K_d(U, U) \ge e^{-12\beta|\Sigma| d} > 0$ and $\langle v_U, v_W\rangle_{\ell^2} = K_d(U, W) > 0$. Cauchy-Schwarz gives $0 < \rho_d(U, W) = \langle \hat{v}_U, \hat{v}_W\rangle_{\ell^2} \le 1$ where $\hat{v}_U := v_U / \|v_U\|_{\ell^2}$, proving (1.6).

(2) By symmetry $K_d(U, W) = K_d(W, U)$, $Z_\beta^{\mathrm{per}}(2d \times \Sigma) = \int_{\Omega_\Sigma} K_{2d}(U, U)\, dU = \iint_{\Omega_\Sigma^2} K_d(U, W)^2\, dU\, dW$. Dividing by $Z_\beta^{\mathrm{per}}(d \times \Sigma)^2 = (\int K_d(U, U)\, dU)^2$ gives
$$
\exp\bigl(-\Delta_{\mathrm{per}}(d; \Sigma; \beta)\bigr) = \iint \frac{K_d(U, W)^2}{K_d(U, U)\, K_d(W, W)} \, \mu_d^{\mathrm{diag}}(dU)\, \mu_d^{\mathrm{diag}}(dW) = \mathbb{E}_{\mu_d^{\mathrm{diag}} \otimes \mu_d^{\mathrm{diag}}}\bigl[\rho_d(U, W)^2\bigr],
$$
proving (1.7). Applying Jensen's inequality to $x \mapsto e^{-2x}$ on $\rho_d^2 = e^{-2\mathcal{E}_d}$ immediately yields (1.9). For (1.8), let $\hat{e} := \hat{v}_{\mathbf{1}}$ ($\|\hat{e}\|_{\ell^2} = 1$ since $K_d(\mathbf{1}, \mathbf{1}) > 0$). For any unit vectors $\hat{x}, \hat{y}, \hat{e} \in \ell^2_{\mathbb{R}}$, the triangle inequality and $(a + b)^2 \le 2 a^2 + 2 b^2$ give
$$
1 - \langle \hat{x}, \hat{y}\rangle = \tfrac{1}{2}\|\hat{x} - \hat{y}\|^2 \le \tfrac{1}{2}\bigl(\|\hat{x} - \hat{e}\| + \|\hat{y} - \hat{e}\|\bigr)^2 \le \|\hat{x} - \hat{e}\|^2 + \|\hat{y} - \hat{e}\|^2 = 2(1 - \langle \hat{x}, \hat{e}\rangle) + 2(1 - \langle \hat{y}, \hat{e}\rangle).
$$
Since $1 - \rho^2 \le 2(1 - \rho)$ for $\rho \in [0, 1]$ and $1 - e^{-x} \le x$ for $x \ge 0$, taking expectations over $(U, W) \sim \mu_d^{\mathrm{diag}} \otimes \mu_d^{\mathrm{diag}}$ yields $1 - \mathbb{E}[\rho_d(U, W)^2] \le 2\mathbb{E}[1 - \rho_d(U, W)] \le 8\mathbb{E}_{U}[1 - \rho_d(U, \mathbf{1})] \le 8\mathbb{E}_{U}[\mathcal{E}_d(U, \mathbf{1})]$.

(3) Constant spatial gauge conjugation by $g \in G$ sends $U_\theta = \exp(\theta H) \mapsto \exp(\theta \operatorname{Ad}_g H)$, so $\psi_\alpha(\exp(\theta \operatorname{Ad}_g H)) = \psi_\alpha(\exp(\theta H))$; averaging $\frac{d}{d\theta}\big|_0$ over $g \in G$ gives $d\psi_\alpha(\mathbf{1})(\int_G \operatorname{Ad}_g H\, dg) = 0$ since $\mathfrak{z}(\mathfrak{g}) = \{0\}$. Thus $\frac{d}{d\theta}\big|_0 v_{U_\theta} = 0$, and for any smooth curve $v(\theta)$ in Hilbert space with $v(0) \ne 0$ and $v'(0) = 0$, $\frac{d^2}{d\theta^2}\big|_0 \frac{\langle v(\theta), v(0)\rangle}{\|v(\theta)\|\|v(0)\|} = 0$ (equivalently by row 2078 Theorem 3.1(1), $\partial_\theta^2\big|_0 W_d(e^{\theta H}, e^{\theta H}) = 2 \partial_{\theta_-}^2 W_d(0, 0) = 2 \partial_\theta^2\big|_0 W_d(e^{\theta H}, \mathbf{1})$). Meanwhile, if $\psi_\alpha(\mathbf{1}) = 0$ for $\alpha \ge 1$ with $\lambda_\alpha > 0$, then $K_d(U, U) = \sum_{\gamma \ge 0} \lambda_\gamma^d \psi_\gamma(U)^2 \ge \lambda_0^d \psi_0(U)^2 + \lambda_\alpha^d \psi_\alpha(U)^2$, while Cauchy-Schwarz on the remaining coordinates gives $K_d(U, \mathbf{1})^2 \le \bigl(\sum_{\gamma \ne \alpha}\lambda_\gamma^d \psi_\gamma(U)^2\bigr) K_d(\mathbf{1}, \mathbf{1}) = \bigl(K_d(U, U) - \lambda_\alpha^d \psi_\alpha(U)^2\bigr) K_d(\mathbf{1}, \mathbf{1})$, strictly smaller than $K_d(U, U) K_d(\mathbf{1}, \mathbf{1})$ wherever $\psi_\alpha(U) \ne 0$. $\square$

### 1.3 General-$G$ Dyadic Pressure-Excess Telescope and Unconditional Neutral-Inclusive Cubic Exits (`PROVED`)

We make the general-$G$ bridge from $\operatorname{seed}(n) := \Theta_\beta(n; \mathbb{T}_{2n}^3)$ to the untwisted cubic defect $\Phi_\beta(N; q) = q^4 \log Z_\beta^{\mathrm{per}}(N^4) - \log Z_\beta^{\mathrm{per}}((q N)^4)$ completely self-contained by combining the abstract `TorusData` iteration of `TheoremS.lean` (rows 697/699, KERNEL row 1508) with a direct 10-line two-pair crossing telescope (rebuilding the role of row 720 Lemma Z3 with clean constant $16$ for every compact simple $G$).

**Theorem 1.3 (General-$G$ dyadic pressure-excess telescope and one-wall slice-pinning cubic exits, `PROVED`).** *Let $G$ be any compact connected simple Lie group, $\beta > 0$, and $n \ge 3$ an integer.*
1. **(All-$G$, all-$q$ dyadic cubic-defect bound from $\operatorname{seed}(n)$):** *If $\operatorname{seed}(n) := \Theta_\beta(n; \mathbb{T}_{2n}^3) < \frac{1}{5041}$, then the infinite-volume bulk pressure $f_\beta := \inf_{R \ge 3} R^{-4}\log Z_\beta^{\mathrm{per}}(R^4)$ satisfies, for every integer $k_0 \ge 0$ ($N := 2^{k_0 + 1} n$) and every integer $q \ge 1$,*
   $$
   0 \le N^4\left(\frac{\log Z_\beta^{\mathrm{per}}(N^4)}{N^4} - f_\beta\right) \le 16 \, \operatorname{seed}\bigl(2^{k_0} n\bigr) \le \frac{16}{5041}\bigl(5041 \, \operatorname{seed}(n)\bigr)^{2^{k_0}}, \tag{1.10}
   $$
   $$
   0 \le \Phi_\beta\bigl(2^{k_0 + 1} n;\, q\bigr) \le \frac{16 \, q^4}{5041}\bigl(5041 \, \operatorname{seed}(n)\bigr)^{2^{k_0}}. \tag{1.11}
   $$
2. **(Single-torus $q$-free exit on $\mathbb{T}_{2n}^3$):** *If $\Delta_{\mathrm{per}}(n; \mathbb{T}_{2n}^3; \beta) \le \frac{1}{10084}$ — in particular if $\mathbb{E}_{U \sim \mu_n^{\mathrm{diag}}(\mathbb{T}_{2n}^3)}\bigl[\mathcal{E}_n(U, \mathbf{1})\bigr] \le \frac{1}{80680}$ — then $5041 \, \operatorname{seed}(n) < \frac{1}{2}$, every spatial cube $\mathbb{T}_L^3$ ($L \ge 2n$) has spectral gap $\ge \frac{\log 2}{n}$ across all charged and neutral sectors, and for every $q \ge 256$ and $k_0 \ge 0$, $\Phi_\beta(2^{k_0+1} n; q) \le \frac{16 q^4}{5041} 2^{-2^{k_0}}$. Specifically, at $k_0 = 6$ ($N = 128 n$):*
   - *For $q = 256$: $\Phi_\beta(128 n; 256) \le \frac{2^{36}}{5041 \cdot 2^{64}} < 2^{-40} < \frac{85}{54} = \frac{256 - 1}{162}$.*
   - *For $q = 13^3 = 2197$: $\Phi_\beta(128 n; 2197) \le \frac{16 \cdot 2197^4}{5041 \cdot 2^{64}} < 2^{-24} < \frac{122}{9} = \frac{2197 - 1}{162}$.*
   - *For any $q = L^3$ ($L \ge 13$), setting $k_0(q) := \lceil \log_2(4 \lceil \log_2 q \rceil + 4) \rceil$ gives $2^{2^{k_0(q)}} \ge 16 q^4$, so $\Phi_\beta(2^{k_0(q)+1} n; q) \le \frac{1}{5041} < \frac{q-1}{162}$.*
3. **(Order-one four-aspect exit on $\Sigma_r = (q n)^r \times n^{3-r}$):** *If $\mathbb{E}_{U \sim \mu_n^{\mathrm{diag}}(\Sigma_r)}\bigl[\mathcal{E}_n(U, \mathbf{1})\bigr] \le \frac{1}{18}$ for $r \in \{0, 1, 2, 3\}$, then $\Delta_{\mathrm{per}}(n; \Sigma_r; \beta) \le \log\frac{9}{5}$, $\Theta_\beta(n; \Sigma_r) \le \frac{1}{2}$, and at $N = 64 n$ ($k = 6$ time doublings), $\Phi_\beta(64 n; q) < 2 q^4 2^{-64} < 2^{-15} < \frac{q-1}{162}$ for $q \in \{256, 2197\}$.*

*Proof.* (1) By Proposition 1.1(1), the abstract `TorusData` theorems `dyadic_thermal` and `corollaryS3'` (`TheoremS.lean` lines 576, 627; `CITED` rows 697/699) apply directly to $W = Z_\beta^{\mathrm{per}}$, giving $5041 \, \operatorname{seed}(2^k n) \le (5041 \, \operatorname{seed}(n))^{2^k}$ for all $k \ge 0$. For any integer $M \ge 3$, consider the two `PairWeight` families $P_1(a, b) := Z_\beta^{\mathrm{per}}(a \times b \times 2M \times 2M)$ and $P_2(a, b) := Z_\beta^{\mathrm{per}}(4M \times 4M \times a \times b)$. For any `PairWeight` $P$ (`TheoremS.lean` lines 40–55, 158, 245, 343), $\log P(2M, 2M) = 4 M^2 P.\mathrm{bulk} + 2 M \, P.\mathrm{deficit}(2M) + P.g(2M, 2M)$, while $\frac{\log P(4M, 4M)}{16 M^2} \ge P.\mathrm{bulk}$, $M \, P.\mathrm{deficit}(2M) \le P.g(M, 2M)$ (`lemmaX` at $a = M, b = 2M$), and $P.g(2M, 2M) \le P.g(M, 2M)$ (`thermal_antitone`). Thus
$$
\frac{\log P(2M, 2M)}{4 M^2} - \frac{\log P(4M, 4M)}{16 M^2} \le \frac{2 P.g(M, 2M) + P.g(M, 2M)}{4 M^2} = \frac{3}{4 M^2} P.g(M, 2M).
$$
Dividing $P_1$ by $(2M)^2 = 4 M^2$ gives $\frac{\log Z_\beta^{\mathrm{per}}((2M)^4)}{(2M)^4} - \frac{\log Z_\beta^{\mathrm{per}}(4M \times 4M \times 2M \times 2M)}{64 M^4} \le \frac{3}{16 M^4}\log(1 + \operatorname{seed}(M))$. Dividing $P_2$ by $(4M)^2 = 16 M^2$ gives $\frac{\log Z_\beta^{\mathrm{per}}(4M \times 4M \times 2M \times 2M)}{64 M^4} - \frac{\log Z_\beta^{\mathrm{per}}((4M)^4)}{(4M)^4} \le \frac{3}{64 M^4}\log\bigl(1 + \Theta_\beta(M; 4M \times 4M \times 2M)\bigr)$. Two applications of `enlarge_side` (`TheoremS.lean` line 489, $L = 4M$) give $\log(1 + \Theta_\beta(M; 4M \times 4M \times 2M)) \le 16 \log(1 + \operatorname{seed}(M))$. Adding the two bounds gives
$$
\frac{\log Z_\beta^{\mathrm{per}}((2M)^4)}{(2M)^4} - \frac{\log Z_\beta^{\mathrm{per}}((4M)^4)}{(4M)^4} \le \left(\frac{3}{16} + \frac{3 \cdot 16}{64}\right)\frac{\log(1 + \operatorname{seed}(M))}{M^4} = \frac{15}{16 M^4}\log\bigl(1 + \operatorname{seed}(M)\bigr) \le \frac{15}{16 M^4}\operatorname{seed}(M).
$$
Set $N = 2^{k_0+1} n$ and telescope along $2M = 2^j N$ ($M = 2^{j+k_0} n$, $j \ge 0$). Since $R^{-4}\log Z_\beta^{\mathrm{per}}(R^4)$ is nonincreasing at multiples (`BoxSpectrum.log_weight_mul` in each axis) and converges along cofinal cubes to $f_\beta$ (`row 2079` line 26), summing over $j \ge 0$ using $\operatorname{seed}(2^{j+k_0} n) \le \operatorname{seed}(2^{k_0} n)$ gives
$$
\frac{\log Z_\beta^{\mathrm{per}}(N^4)}{N^4} - f_\beta \le \frac{15}{N^4}\sum_{j=0}^\infty 2^{-4j}\operatorname{seed}(2^{j+k_0} n) \le \frac{15}{N^4}\cdot\frac{16}{15}\operatorname{seed}(2^{k_0} n) = \frac{16}{N^4}\operatorname{seed}(2^{k_0} n),
$$
proving (1.10). Since $(q N)^{-4}\log Z_\beta^{\mathrm{per}}((q N)^4) \ge f_\beta$ for every integer $q \ge 1$, $\Phi_\beta(N; q) = (q N)^4\bigl(N^{-4}\log Z_\beta^{\mathrm{per}}(N^4) - (qN)^{-4}\log Z_\beta^{\mathrm{per}}((qN)^4)\bigr) \le q^4 N^4(N^{-4}\log Z_\beta^{\mathrm{per}}(N^4) - f_\beta) \le 16 q^4 \operatorname{seed}(2^{k_0} n)$, proving (1.11).

(2) By (1.8), $\mathbb{E}_{\mu_n^{\mathrm{diag}}}[\mathcal{E}_n(U, \mathbf{1})] \le \frac{1}{80680}$ gives $\exp(-\Delta_{\mathrm{per}}) \ge 1 - \frac{8}{80680} = \frac{10084}{10085}$, so $\exp(\Delta_{\mathrm{per}}) \le \frac{10085}{10084}$ and $\Delta_{\mathrm{per}} \le \log(1 + \frac{1}{10084}) \le \frac{1}{10084}$ (in fact directly $1 + \operatorname{seed}(n) \le \exp(\Delta_{\mathrm{per}}) \le 1 + \frac{1}{10084}$, so $5041 \operatorname{seed}(n) \le \frac{5041}{10084} < \frac{1}{2}$). `corollaryS3'` gives $\operatorname{gap}(\mathbb{T}_L^3) \ge \frac{\log(1/(5041\operatorname{seed}(n)))}{n} > \frac{\log 2}{n}$, and (1.11) gives the displayed rational bounds at $k_0 = 6$ ($16 \cdot 2197^4 = 373174082223376 < 5041 \cdot 2^{40} = 5542639758540800$).

(3) By (1.8), $\mathbb{E}_{\mu_n^{\mathrm{diag}}(\Sigma_r)}[\mathcal{E}_n(U, \mathbf{1})] \le \frac{1}{18}$ gives $\exp(-\Delta_{\mathrm{per}}(n; \Sigma_r)) \ge 1 - \frac{8}{18} = \frac{5}{9}$, so $\exp(\Delta_{\mathrm{per}}(n; \Sigma_r)) \le \frac{9}{5}$. Proposition 1.1(3)'s proof shows $\Theta > \frac{1}{2} \implies \exp(\Delta_{\mathrm{per}}) > \frac{9}{5}$, hence $\Theta_\beta(n; \Sigma_r) \le \frac{1}{2}$. By row 2078 Theorem 5.1(2), $\Theta_\beta(64 n; \Sigma_r) \le 2^{-64}$ ($2^6 = 64$), so $\Phi_\beta(64 n; q) \le \sum_{r=0}^3 q^{4-r} 2^{-64} < 2 q^4 2^{-64} < 2^{-15}$ for $q \le 2197$. $\square$

---

## 2. Neutral-Augmented One-Wall Monotone $\mathcal{M}_{\mathrm{1w}}$ (Route S2-i)

To satisfy S2 option (i) without sacrificing any property of $H_{\mathrm{1w}}$ (`row 2078` Theorems 3.1, 3.2, 4.1), we combine the fixed-spatial-torus one-wall stiffness with a bounded, dimensionless periodic neutral functional evaluated on co-moving aspect ratios $d \times (2d)^3$ vs $(2d)^4$.

For any integer $d \ge 1$ and $\beta > 0$, define
$$
\mathcal{N}(d; \beta) := \frac{\Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3; \beta)}{1 + \Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3; \beta)} \in [0, 1). \tag{2.1}
$$
Fix a step factor $L_{\mathrm{step}} \ge 2$, scale depth $J \ge 1$, $N_{\mathrm{box}}(J) := L_{\mathrm{step}}^J$, and weight $\gamma_0 \in (0, 1]$ (default $\gamma_0 = 1$). On the spatial three-torus of side $2 N_{\mathrm{box}}(J) a$, define the **neutral-augmented one-wall scale sequence** at $d_m := L_{\mathrm{step}}^m$ ($m = 0, 1, \dots, J$):
$$
\mathcal{M}_{\mathrm{1w}}(m; J, \beta) := H_{\mathrm{1w}}\!\bigl(d_m a,\; 2 N_{\mathrm{box}}(J) a;\; \beta\bigr) + \gamma_0 \, \mathcal{N}(d_m; \beta). \tag{2.2}
$$
Notice why (2.2) uses $\mathbb{T}_{2 N_{\mathrm{box}} a}^3$ in $H_{\mathrm{1w}}$ and $\mathbb{T}_{2 d_m}^3$ in $\mathcal{N}$:
1. Holding the spatial torus $\mathbb{T}_{2 N_{\mathrm{box}} a}^3$ fixed in $H_{\mathrm{1w}}$ across $m = 0, \dots, J$ preserves the **exact Markov $L_{\mathrm{step}}$-slab sewing identity** (`row 2078` Theorem 3.2) and zero-wall-loss Frullani scaling (`row 2078` Theorem 4.1) on one common spatial Hilbert space.
2. Evaluating $\mathcal{N}(d_m; \beta)$ on $d_m \times (2 d_m)^3$ avoids the thin-slab $(N_{\mathrm{box}}/d_m)^3$ Stefan-Boltzmann entropy at small $m$, preserves four-dimensional scale invariance at every $m$, and lands at the terminal step $m = J$ ($d_J = N_{\mathrm{box}}$) on the **exact same** box $[0, N_{\mathrm{box}}] \times \mathbb{T}_{2 N_{\mathrm{box}}}^3$ as $H_{\mathrm{1w}}$.

**Theorem 2.1 (Properties of $\mathcal{M}_{\mathrm{1w}}$: bare start, full Gaussian slope, unconditional neutral-covering exit, and spectator rejection, `PROVED`).** *Let $G$ be any compact connected simple Lie group, $\beta > 0$, $\gamma_0 \in (0, 1]$, $L \ge 2$, and $J \ge 1$.*
1. **(All-scale nonnegativity, exact bare start P3, and bounded cumulative neutral telescope):** *For every $m \in \{0, \dots, J\}$, $H_{\mathrm{1w}}(d_m a, 2 N_{\mathrm{box}} a; \beta) \ge 0$ and $0 \le \mathcal{N}(d_m; \beta) < 1$. At $m = 0$ ($d_0 = 1$),*
   $$
   0 \le \mathcal{M}_{\mathrm{1w}}(0; J, \beta) < \beta + \gamma_0 \qquad \bigl(\text{so } \mathcal{M}_{\mathrm{1w}}(0; J, \beta) \le \beta + 1 \text{ at } \gamma_0 = 1\bigr), \tag{2.3}
   $$
   *and across any $J$ steps, $\sum_{m=1}^J \bigl(\mathcal{N}(d_{m-1}; \beta) - \mathcal{N}(d_m; \beta)\bigr) = \mathcal{N}(1; \beta) - \mathcal{N}(d_J; \beta) > -1$.*
2. **(Full $100\%$ Gaussian one-loop slope `P-b`):**
   - *In continuum free four-dimensional gauge theory ($D = \dim \mathfrak{g}$ colors, $2$ physical polarizations per nonzero spatial momentum $k = \frac{\pi}{h} n$ on $\mathbb{T}_{2h}^3$, $n \in \mathbb{Z}^3 \setminus \{0\}$) with common spatial UV cutoff $|k| \le \Lambda_{\mathrm{UV}}$, the nonzero-momentum thermal contribution to $\Delta_{\mathrm{per}}$ is*
     $$
     \Delta_{\mathrm{per}}^{\mathrm{osc}}(h; \mathbb{T}_{2h}^3; \Lambda_{\mathrm{UV}}) = 2 D \sum_{0 < |n| \le h \Lambda_{\mathrm{UV}}/\pi} \log\!\left(\frac{1 + e^{-\pi |n|}}{1 - e^{-\pi |n|}}\right), \tag{2.4}
     $$
     *whose infinite-cutoff limit $\Delta_{\mathrm{per}}^{\mathrm{osc}}(\infty) < \infty$ is **strictly independent of $h$** ($\Delta_{\mathrm{per}}^{\mathrm{osc}}(h; \infty) - \Delta_{\mathrm{per}}^{\mathrm{osc}}(L h; \infty) = 0$), and whose finite-cutoff step difference for $h \Lambda_{\mathrm{UV}} \ge 2\pi$ decays **exponentially** in $h \Lambda_{\mathrm{UV}}$:*
     $$
     0 \le \Delta_{\mathrm{per}}^{\mathrm{osc}}(L h; \mathbb{T}_{2Lh}^3; \Lambda_{\mathrm{UV}}) - \Delta_{\mathrm{per}}^{\mathrm{osc}}(h; \mathbb{T}_{2h}^3; \Lambda_{\mathrm{UV}})
     \le 65 D \bigl(1 + h \Lambda_{\mathrm{UV}}/\pi\bigr)^2 e^{-h \Lambda_{\mathrm{UV}}}. \tag{2.5}
     $$
   - *Combining (2.4)–(2.5) with `row 2078` Theorem 4.1 (`Frullani scaling`), the continuum Gaussian step of $\mathcal{M}_{\mathrm{1w}}$ achieves $100\%$ of $g_1(G)\log L$ as $h \Lambda_{\mathrm{UV}} \to \infty$ (with zero wall loss, zero $4\mathrm{D}$ $\mathrm{U}(1)$ logarithm since $c_H = 0$, and zero $5\mathrm{D}$ logarithm).*
3. **(Unconditional neutral-covering exit at $\gamma_0 = 1, h_{\mathrm{exit}} = \frac{1}{10085}$ — `M4` closed):** *Set $\gamma_0 = 1$ and $h_{\mathrm{exit}} := \frac{1}{10085}$. If $\mathcal{M}_{\mathrm{1w}}(J; J, \beta) \le h_{\mathrm{exit}}$ with $N_{\mathrm{box}} = L_{\mathrm{step}}^J \ge 3$, then unconditionally:*
   - *On $[0, N_{\mathrm{box}}]_t \times \mathbb{T}_{2 N_{\mathrm{box}}}^3$, the electric-transfer wall representations satisfy $H_{\mathrm{1w}}(N_{\mathrm{box}} a, 2 N_{\mathrm{box}} a; \beta) = \frac{1}{4}\sum_{\pi,\sigma} p_{\pi,\sigma}(c_\pi + c_\sigma) \le \frac{1}{10085}$ and $1 - p_{\mathbf{1},\mathbf{1}} \le \frac{4}{10085 \, c_*}$ ($\le \frac{2}{10085}$ for $G = \mathrm{SU}(2)$);*
   - *$\Delta_{\mathrm{per}}(N_{\mathrm{box}}; \mathbb{T}_{2 N_{\mathrm{box}}}^3; \beta) \le \frac{1}{10084}$, $5041 \, \operatorname{seed}(N_{\mathrm{box}}) \le \frac{5041}{10083} < \frac{1}{2}$, $\operatorname{gap}(\mathbb{T}_L^3) > \frac{\log 2}{N_{\mathrm{box}}}$ for all $L \ge 2 N_{\mathrm{box}}$, and $\Phi_\beta(128 N_{\mathrm{box}}; q) < 2^{-24} < \frac{q-1}{162}$ for $q \in \{256, 2197\}$ (and $\Phi_\beta(2^{k_0(q)+1} N_{\mathrm{box}}; q) \le \frac{1}{5041} < \frac{q-1}{162}$ for every $q = L^3$, $L \ge 13$).*
4. **(Explicit rejection of check 2076's neutral spectator at $H_{\mathrm{1w}} = 0$):** *Adjoin check 2076's independent $\mathbb{Z}_2$ gauge planes in one non-electric orientation $(t, y_1)$ at coupling $v > 0$ chosen so $(\tanh v)^{(128 d)^2} = \frac{1}{2}$ ($d \ge 3$), where $H_{\mathrm{1w}} = 0$ while $\Phi(128 d; q) \ge (q^4 - q^2)(128 d)^2\log(3/2)$. Then $\Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3) > \frac{144}{7} > 20$ and $\mathcal{M}_{\mathrm{1w}} \ge \gamma_0 \frac{144}{151} > \frac{20}{21} \gamma_0$, exceeding $h_{\mathrm{exit}} = \frac{1}{10085}$ by a factor $> 9600$ at $\gamma_0 = 1$.*

*Proof.* (1) For any slab $[0, d]_t \times \mathbb{T}_{2 R}^3$ ($d \ge 1, R \ge 1$), the electric $s$-transfer $D_{\mathrm{wall}} = P_{\mathrm{int}} M^{1/2} D M^{1/2} P_{\mathrm{int}} \ge 0$ (`row 2072` eq. (3), including $d = 1$ where $P_{\mathrm{int}} = I, M = I$, and $D \ge 0$ is GL3 one-link convolution on $\tau(0)$) gives $Z_{\mathrm{wall}}(g_-, g_+) / Z_{\mathrm{wall}}(\mathbf{1}, \mathbf{1}) = \sum_{\pi,\sigma} p_{\pi,\sigma} \frac{\chi_\pi(g_-)}{d_\pi}\frac{\chi_\sigma(g_+)}{d_\sigma}$ with $p_{\pi,\sigma} = p_{\sigma,\pi} \ge 0$. At $g_- = \exp(-(2 R a)(d a) E H)$ and $g_+ = \mathbf{1}$, differentiating twice at $E = 0$ and dividing by $V = d (2 R)^3 a^4 = 8 d R^3 a^4$ gives
$$
H_{\mathrm{1w}}(d a, 2 R a; \beta) = \frac{(2 R d a^2)^2}{8 d R^3 a^4} \sum_{\pi, \sigma} p_{\pi, \sigma} c_\pi = \frac{d}{4 R} \sum_{\pi, \sigma} p_{\pi, \sigma}(c_\pi + c_\sigma) \ge 0. \tag{2.6}
$$
(At $d = R = N_{\mathrm{box}}$, $\frac{d}{4 R} = \frac{1}{4}$, proving the nonsinglet formula in part (3) as well.) Proposition 1.1(2) gives $\Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3; \beta) \ge 0$, so $0 \le \mathcal{N}(d; \beta) < 1$. At $m = 0$ ($d_0 = 1$), `row 2078` Theorem 3.1(3) gives $H_{\mathrm{1w}}(a, 2 N_{\mathrm{box}} a; \beta) \le \beta$, yielding (2.3).

(2) For each free oscillator of frequency $\omega_k = \frac{\pi}{h}|n| > 0$, $Z_{\mathrm{osc}}(M h) = e^{-\frac{1}{2} M h \omega_k}(1 - e^{-M h \omega_k})^{-1}$; the zero-point exponent $-\frac{1}{2} M h \omega_k$ cancels identically in $2\log Z_{\mathrm{osc}}(h) - \log Z_{\mathrm{osc}}(2h) = \log\frac{1 + e^{-\pi |n|}}{1 - e^{-\pi |n|}}$, giving (2.4). Let $R_0 := h \Lambda_{\mathrm{UV}} / \pi \ge 2$. Since $\pi > 3 + \frac{7}{50} = \frac{157}{50}$ and $e^3 > \sum_{j=0}^6 \frac{3^j}{j!} = \frac{1553}{80}$, $e^\pi > \frac{1553}{80}\bigl(1 + \frac{7}{50}\bigr) = \frac{88521}{4000} > 22$, so for $|n| \ge R_0 \ge 2$ we have $x := e^{-\pi |n|} \le 22^{-2} = \frac{1}{484}$ and $\log\frac{1+x}{1-x} \le \frac{2x}{1-x^2} \le \frac{9}{4} e^{-\pi |n|}$. Every unit cube $n + [-\frac{1}{2}, \frac{1}{2}]^3$ with $r \le |n| < r + 1$ ($r \ge 2$) has $\frac{\sqrt{3}}{2} < 1$, hence lies inside the spherical shell $r - 1 < |y| < r + 2$, whose volume satisfies $\frac{4\pi}{3}\bigl((r+2)^3 - (r-1)^3\bigr) = 4\pi(r^2 + r + 3) \le 13(1 + r)^2$ (using $\pi < \frac{22}{7} < \frac{13}{4}$ and $r^2 + r + 3 \le (r+1)^2 + 2 - r \le (r+1)^2$ for $r \ge 2$). Summing $r = R_0 + k$ ($k \ge 0$) with $1 + R_0 + k \le (1 + R_0)(1 + \frac{k}{3})$ and $e^{-\pi k} \le 22^{-k}$ gives
$$
2 D \cdot \frac{9}{4} \sum_{k=0}^\infty 13 (1 + R_0 + k)^2 e^{-\pi(R_0 + k)}
\le \frac{117}{2} D (1 + R_0)^2 e^{-\pi R_0} \sum_{k=0}^\infty \left(1 + \frac{k}{3}\right)^2 22^{-k}
< 65 D (1 + R_0)^2 e^{-\pi R_0},
$$
since $\sum_{k=0}^\infty (1 + \frac{k}{3})^2 22^{-k} = \frac{22}{21} + \frac{2}{3}\frac{22}{441} + \frac{1}{9}\frac{22 \cdot 23}{9261} = \frac{90596}{83349} < \frac{130}{117}$. This proves (2.5).

(3) If $\mathcal{M}_{\mathrm{1w}}(J; J, \beta) \le \frac{1}{10085}$ at $\gamma_0 = 1$, nonnegativity of both summands gives $H_{\mathrm{1w}} \le \frac{1}{10085}$ and $\frac{\Delta_{\mathrm{per}}}{1 + \Delta_{\mathrm{per}}} \le \frac{1}{10085}$, i.e. $\Delta_{\mathrm{per}}(N_{\mathrm{box}}; \mathbb{T}_{2 N_{\mathrm{box}}}^3; \beta) \le \frac{1}{10084}$. Theorem 1.3(2) yields all stated bounds.

(4) In check 2076's independent $\mathbb{Z}_2$ gauge-plane spectator along $(t, y_1)$, on $d \times (2d)^3$ there are $(2d)^2 = 4 d^2$ independent $(t, y_1)$ planes of area $2 d^2$, and on $(2d)^4$ the same $4 d^2$ planes have area $4 d^2$. With $a_v = \tanh v$ and $u := a_v^{2 d^2} \in (0, 1)$, each plane has normalized periodic sum $1 + u$ on $d \times (2d)^3$ and $1 + u^2$ on $(2d)^4$, so the spectator adds $4 d^2 \log\frac{(1+u)^2}{1+u^2}$ to $\Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3)$. Since $u^{8192} = a_v^{(128 d)^2} = \frac{1}{2}$, we have $u > \frac{1}{2}$ (in fact $u = 2^{-1/8192} > \frac{99}{100}$), and since $u \mapsto \frac{(1+u)^2}{1+u^2}$ increases on $[0, 1]$, $\frac{(1+u)^2}{1+u^2} > \frac{(3/2)^2}{5/4} = \frac{9}{5}$. Using $\log\frac{9}{5} > \frac{4}{7}$ and $d \ge 3$ gives $\Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3) \ge 4 \cdot 9 \cdot \frac{4}{7} = \frac{144}{7} > 20$, so $\mathcal{N}(d) > \frac{144/7}{1 + 144/7} = \frac{144}{151} > \frac{20}{21}$. $\square$

---

## 3. Exact Non-Perturbative Results on the One-Wall Band Step

We now investigate the one-wall RG step $H_{\mathrm{1w}}(d a, S; \beta) - H_{\mathrm{1w}}(L d a, S; \beta)$ across $L \ge 2$ slabs. Recall from `row 2078` Theorem 3.2 that for $k_d(\theta, z) := T^d(U_\theta, z)$ ($U_\theta = \exp(\theta H)$ on $s$-links of wall $0$, $\mathbf{1}$ on transverse links of wall $0$) and $u_d(z) := -\partial_\theta^2 \log k_d(0, z)$,
$$
H_{\mathrm{1w}}(d a, S; \beta) - H_{\mathrm{1w}}(L d a, S; \beta) = \frac{d}{|\Sigma|}\Bigl(u_d(\mathbf{1}) - L \, \mathbb{E}_{z \sim P_{d, (L-1)d}}\bigl[u_d(z)\bigr]\Bigr), \qquad P_{d, (L-1)d}(dz) \propto k_d(0, z)\, k_{(L-1)d}(0, z)\, dz. \tag{3.1}
$$

### 3.1 Pointwise Weyl Parity and Complete Cancellation of Moving Internal Cuts on Unanchored Slabs (`PROVED`)

A natural question from rows 2067, 2071, and 2077 is whether moving the internal cut $z$ (or a pass-band projection $w = \pi_d(z) \in \mathcal{W}_d$) at a classical voltage-divider speed $c \phi$ ($\phi = -d a^2 E$, e.g. $c = 1$ at $L = 2$ where wall $0$ moves at $2\phi$ and wall $2d$ stays at $0$) supplies an extra Fisher-score reduction beyond the stationary cut. Theorem 3.1 settles this in the negative at **all** couplings $\beta > 0$, **all** $L \ge 2$, and **all** rough or smooth pins $w$: on an unanchored slab, moving internal cuts decouples from the outer wall twist pointwise and cancels identically upon marginalization.

**Theorem 3.1 (Pointwise Weyl parity $T^d(U_{-\theta}, z) = T^d(U_{+\theta}, z)$ and exact cancellation of internal-cut moves, `PROVED`).** *Let $G$ be any compact connected simple Lie group, $\|H\| = 1$, $\beta > 0$, $d \ge 1$, and $L \ge 2$.*
1. **(Pointwise evenness in $\theta$):** *Whenever $H$ lies in a root $\mathfrak{su}(2) \subset \mathfrak{g}$ (which holds for every unit $H \in \mathfrak{su}(2)$ when $G = \mathrm{SU}(2)$, and for every root Cartan direction in any compact simple $G$), there exists $w_H \in G$ with $\operatorname{Ad}_{w_H}(H) = -H$, and for **every** $\theta \in \mathbb{R}$ and **every** slice configuration $z \in \Omega_\Sigma$,*
   $$
   T^d(U_{-\theta}, z) = T^d(U_{+\theta}, z). \tag{3.2}
   $$
2. **(Universal pointwise vanishing of mixed wall-cut Hessians):** *For **every** unit $H \in \mathfrak{g}$ (without assuming $w_H$), every smooth path $\Phi_\phi : \Omega_\Sigma \to \Omega_\Sigma$ ($\Phi_0 = \mathrm{id}$), and every slice $z \in \Omega_\Sigma$,*
   $$
   \frac{\partial^2}{\partial \phi \, \partial \theta}\Big|_{(\theta, \phi) = (0, 0)} \log T^d\bigl(U_\theta, \Phi_\phi(z)\bigr) = 0. \tag{3.3}
   $$
   *More generally, let $\pi_d : \Omega_\Sigma \to \mathcal{W}_d$ be any Haar-volume-preserving coordinate projection (`row 2067`) and $\Phi_\phi : \mathcal{W}_d \to \mathcal{W}_d$ any volume-preserving flow with generator $D_\Phi$ lifted by product Haar invariance to $\Omega_\Sigma$. Put $Z_{\mathrm{cut}}(\theta, w) := \int_{z \mid w} T^d(U_\theta, z) T^{(L-1)d}(z, \mathbf{1})\, dz$ and $P_W(w) := Z_{\mathrm{cut}}(0, w) / \int Z_{\mathrm{cut}}(0, w')\, dw'$. Then $\partial_\theta D_\Phi \log Z_{\mathrm{cut}}(0, w) = 0$ for every $w \in \mathcal{W}_d$.*
3. **(Exact cancellation of moving-cut Fisher variance at all $L \ge 2$ and $c \in \mathbb{R}$):** *Define the moving-cut child stiffness at speed $c \in \mathbb{R}$ ($\theta = -L d a^2 E$, $\phi = -d a^2 E$):*
   $$
   h_{\mathrm{child}}^{(c)}(w) := -\frac{1}{L d |\Sigma| a^4} \frac{d^2}{dE^2}\Big|_{E=0} \log Z_{\mathrm{cut}}\bigl(-L d a^2 E,\, \Phi_{-c d a^2 E}(w)\bigr). \tag{3.4}
   $$
   *Then for every pin $w \in \mathcal{W}_d$ and every $c \in \mathbb{R}$,*
   $$
   h_{\mathrm{child}}^{(c)}(w) = \mathcal{H}_{\mathrm{1w}, d, L}^{\mathrm{cut}}(w) + \frac{c^2 d}{L |\Sigma|}\bigl(-D_\Phi^2 \log P_W(w)\bigr), \tag{3.5}
   $$
   *where $\mathcal{H}_{\mathrm{1w}, d, L}^{\mathrm{cut}}(w) = \frac{L d}{|\Sigma|}\mathbb{E}_{P_{d, (L-1)d}}[u_d(z) \mid w]$, and integrating over $w \sim P_W$ cancels the conditional Fisher score variance identically:*
   $$
   \mathbb{E}_{w \sim P_W}\bigl[h_{\mathrm{child}}^{(c)}(w)\bigr] - \frac{c^2 d}{L |\Sigma|} \operatorname{Var}_{w \sim P_W}\bigl(D_\Phi \log P_W(w)\bigr) = \mathbb{E}_{w \sim P_W}\bigl[\mathcal{H}_{\mathrm{1w}, d, L}^{\mathrm{cut}}(w)\bigr] = H_{\mathrm{1w}}(L d a, S; \beta). \tag{3.6}
   $$

*Proof.* (1) In $\mathrm{SU}(2)$, conjugation by $j$ sends $i \mapsto -i$; embedding a root $\mathfrak{su}(2) \hookrightarrow \mathfrak{g}$ into $G$ supplies $w_H \in G$ with $\operatorname{Ad}_{w_H}(H) = -H$. Left-multiplying every layer-$0$ temporal link $V_x(0) \mapsto w_H V_x(0)$ while keeping all interior slices $1 \le j \le d - 1$ and slice $z$ fixed preserves Haar measure, fixes every $(t, y_\mu)$ plaquette in layer $0$ (since $w_H^{-1} \mathbf{1} w_H = \mathbf{1}$), and replaces $U_\theta = \exp(\theta H)$ by $w_H^{-1}\exp(\theta H) w_H = \exp(-\theta H) = U_{-\theta}$, proving (3.2).

(2) By `row 2078` Theorem 3.2(1), for every $z' \in \Omega_\Sigma$, $\partial_\theta\big|_{\theta=0} \log T^d(U_\theta, z') = 0$. Evaluating at $z' = \Phi_\phi(z)$ gives a smooth function $f(\theta, \phi) := \log T^d(U_\theta, \Phi_\phi(z))$ satisfying $\partial_\theta f(0, \phi) = 0$ identically for all $\phi \in \mathbb{R}$. Differentiating $\partial_\theta f(0, \phi) \equiv 0$ with respect to $\phi$ at $\phi = 0$ gives (3.3). The exact same wall-$0$ $\operatorname{Ad}$-averaging with $w \in \mathcal{W}_d$ held fixed gives $\partial_\theta \log Z_{\mathrm{cut}}(0, w) = 0$ for all $w \in \mathcal{W}_d$, hence $\partial_\theta D_\Phi \log Z_{\mathrm{cut}}(0, w) = 0$.

(3) Set $g(E, w) := Z_{\mathrm{cut}}(-L d a^2 E, \Phi_{-c d a^2 E}(w))$. By (2) and the chain rule at $E = 0$, $\partial_E \log g(0, w) = -c d a^2 D_\Phi \log P_W(w)$ and
$$
-\partial_E^2 \log g(0, w) = (L d a^2)^2 \bigl(-\partial_\theta^2 \log Z_{\mathrm{cut}}(0, w)\bigr) + 0 + c^2 (d a^2)^2 \bigl(-D_\Phi^2 \log P_W(w)\bigr).
$$
Since $-\partial_\theta^2 \log Z_{\mathrm{cut}}(0, w) = \mathbb{E}_{P_{d, (L-1)d}}[u_d(z) \mid w]$ (`row 2078` Theorem 3.2(3)), dividing by $V_{L d} = L d |\Sigma| a^4$ gives (3.5). Because $\Phi_\phi$ preserves product Haar measure $dw$ on the compact manifold $\mathcal{W}_d$, integration by parts gives $\int D_\Phi(P_W D_\Phi \log P_W)\, dw = 0$, so $\mathbb{E}_{P_W}[-D_\Phi^2 \log P_W] = \mathbb{E}_{P_W}[(D_\Phi \log P_W)^2] = \operatorname{Var}_{P_W}(D_\Phi \log P_W)$ (as $\mathbb{E}_{P_W}[D_\Phi \log P_W] = \int D_\Phi P_W\, dw = 0$), proving (3.6). $\square$

### 3.2 Interior-Score Mechanism of $u_d(z)$, Exact $(3, 4, 5)$ Finite-Coupling Step, and Paired-Plane Control (`PROVED`)

Theorem 3.1 proves that on unanchored slabs, $100\%$ of the finite-coupling step sits inside the stationary-cut functional $u_d(z) = -\partial_\theta^2 \log T^d(U_0, z)$. Writing $T^d(U_\theta, z) = M_s(z) \int \exp(A_d(\theta, \omega, z))\, d\omega$ over interior links $\omega$,
$$
u_d(z) = d_d(z) - v_d(z), \qquad d_d(z) := \mathbb{E}_{\omega \mid z}\bigl[-\partial_\theta^2 A_d(0, \omega, z)\bigr], \qquad v_d(z) := \operatorname{Var}_{\omega \mid z}\bigl(\partial_\theta A_d(0, \omega, z)\bigr) \ge 0. \tag{3.7}
$$
We exhibit this mechanism in exact closed form at finite coupling and record the exact paired-plane ($\gamma = 0$) positive control.

**Theorem 3.2 (Exact interior-variance screening at $n = p_1 = p_2 = 1$ and paired-plane 2D control, `PROVED`).** *Let $G = \mathrm{SU}(2)$ ($H = i$, $t_\rho(g) = \operatorname{Re} g$) and $\beta > 0$.*
1. **(Exact non-abelian kernel and $(3, 4, 5)$ finite-coupling doubling gain on $n = p_1 = p_2 = 1$):** *At spatial periods $n = p_1 = p_2 = 1$, for every slice $z = (z_s, z_{y_1}, z_{y_2}) \in \mathrm{SU}(2)^3$ with $\operatorname{Re} z_s = \cos\alpha$ ($\alpha \in [0, \pi]$),*
   $$
   k_1(\theta, z) = M_s(z) e^{\beta(\operatorname{Re} z_{y_1} + \operatorname{Re} z_{y_2} - 2)} e^{\beta(\cos\theta\cos\alpha - 1)} \frac{\sinh(\beta\sin\theta\sin\alpha)}{\beta\sin\theta\sin\alpha}, \qquad
   u_1(z) = \beta\cos\alpha - \frac{1}{3}\beta^2\sin^2\alpha. \tag{3.8}
   $$
   *Under $P_{1,1}(dz) \propto k_1(0, z)^2\, dz$, $\frac{1}{3}\beta^2\mathbb{E}_{P_{1,1}}[\sin^2\alpha] = \frac{1}{2}\beta\mathbb{E}_{P_{1,1}}[\cos\alpha]$ identically, so $H_{\mathrm{1w}}(a; \beta) = \beta$, $H_{\mathrm{1w}}(2a; \beta) = \beta \mathbb{E}_{P_{1,1}}[\cos\alpha] = \beta \frac{I_2(2\beta)}{I_1(2\beta)}$, and for every $\beta \ge 1$,*
   $$
   H_{\mathrm{1w}}(a; \beta) - H_{\mathrm{1w}}(2a; \beta) \ge \frac{3}{4} - \frac{9/16}{\beta + \sqrt{\beta^2 + 9/16}} \ge \frac{1}{2} > \left(\frac{2}{3} + \frac{1}{4}\right) g_1(\mathrm{SU}(2)) \log 2. \tag{3.9}
   $$
2. **(Exact all-$d$, all-$n$ paired-plane $\gamma = 0$ formula and Debye asymptotic):** *In the six-orientation $\mathrm{SU}(2)$ model (`row 2072`) at zero mixed coupling $\gamma = 0$ on $[0, d]_t \times \mathbb{T}_n^3$ ($d, n \ge 1$, $r_l(\beta) = I_{l+1}(\beta)/I_1(\beta)$, $c_l = l(l+2)/3$),*
   $$
   H_{\mathrm{1w}}^{\gamma=0}(d a, n a; \beta) = d n \, \frac{\sum_{l \ge 1}(l+1)^2 c_l \, r_l(\beta)^{d n}}{1 + \sum_{l \ge 1}(l+1)^2 r_l(\beta)^{d n}}, \qquad
   \lim_{\beta \to \infty}\Bigl(\beta - H_{\mathrm{1w}}^{\gamma=0}(d a, n a; \beta)\Bigr) = \frac{d n}{3} + \frac{1}{2} - \frac{5}{6 d n}, \tag{3.10}
   $$
   *which equals $0$ at $d = n = 1$ and $\frac{3}{4}$ at $d = 2, n = 1$, and gives linear-in-area two-dimensional confinement decrement $\frac{(L-1) d n}{3} + \frac{5(L-1)}{6 L d n} > 0$ per step $d \mapsto L d$ as $\beta \to \infty$.*

*Proof.* (1) At $n = p_1 = p_2 = 1$, the layer-$0$ temporal plaquettes are $e^{\theta i}\tau z_s^{-1}\tau^{-1}$ and $\tau z_{y_\mu}^{-1}\tau^{-1}$ ($\mu = 1, 2$). As $\tau$ ranges over Haar measure on $\mathrm{SU}(2)$, $\tau z_s^{-1}\tau^{-1} = \cos\alpha - \sin\alpha \, \hat{n}$ with $\hat{n}$ uniform on $S^2$ ($n_1 \sim \mathrm{Unif}[-1, 1]$). Integrating $\frac{1}{2}\int_{-1}^1 e^{\beta\sin\theta\sin\alpha \, n_1}\, dn_1 = \frac{\sinh(\beta\sin\theta\sin\alpha)}{\beta\sin\theta\sin\alpha}$ gives the first formula in (3.8); expanding $-\log k_1(\theta, z)$ to $O(\theta^2)$ using $\log\frac{\sinh x}{x} = \frac{1}{6} x^2 + O(x^4)$ gives $u_1(z) = \beta\cos\alpha - \frac{1}{3}\beta^2\sin^2\alpha$. Since $M_s(z) = 1$ at $n = p_1 = p_2 = 1$, $P_{1,1}$ marginalizes on $\alpha \in [0, \pi]$ to $c_\beta \sin^2\alpha \, e^{2\beta\cos\alpha}\, d\alpha$. Integrating $\frac{d}{d\alpha}(\sin^3\alpha \, e^{2\beta\cos\alpha}) = (3\sin^2\alpha\cos\alpha - 2\beta\sin^4\alpha)e^{2\beta\cos\alpha}$ over $[0, \pi]$ gives $3\mathbb{E}_{P_{1,1}}[\cos\alpha] = 2\beta\mathbb{E}_{P_{1,1}}[\sin^2\alpha]$. Substituting this into $H_{\mathrm{1w}}(2a; \beta) = 2\mathbb{E}_{P_{1,1}}[u_1(z)]$ cancels half the leading term and gives $H_{\mathrm{1w}}(2a; \beta) = \beta m(2\beta)$ where $m(2\beta) := \mathbb{E}_{P_{1,1}}[\cos\alpha]$. Since $\mathbb{E}_{P_{1,1}}[\sin^2\alpha] = 1 - \mathbb{E}_{P_{1,1}}[\cos^2\alpha] \le 1 - m(2\beta)^2$, we obtain $m(2\beta)^2 + \frac{3}{2\beta} m(2\beta) \le 1$, hence $m(2\beta) \le \sqrt{1 + \frac{9}{16\beta^2}} - \frac{3}{4\beta}$ and $\beta(1 - m(2\beta)) \ge \frac{3}{4} - \frac{9/16}{\beta + \sqrt{\beta^2 + 9/16}}$. For $\beta \ge 1$, $\beta + \sqrt{\beta^2 + 9/16} \ge 1 + \frac{5}{4} = \frac{9}{4}$, giving $\frac{3}{4} - \frac{1}{4} = \frac{1}{2}$. As in `row 2067` eq. (1), $\pi > 3$ and $\log 2 < \frac{7}{10}$ give $g_1(\mathrm{SU}(2))\log 2 < \frac{77}{270}$, and $\frac{11}{12} \cdot \frac{77}{270} = \frac{847}{3240} < \frac{1}{2}$, proving (3.9).

(2) Combining `row 2078` Theorem 3.1(2) ($H_{\mathrm{1w}} = 2 H_{\mathrm{2w}}$) with `row 2072` eq. (5) on area $d n$ gives the first equality in (3.10). Put $m := l + 1 \ge 1$ ($c_{m-1} = \frac{m^2 - 1}{3}$). By Debye's uniform asymptotic expansion of $I_m(\beta)$ on $m = O(\sqrt{\beta})$, $\log r_{m-1}(\beta) = -\frac{m^2 - 1}{2\beta} - \frac{m^2 - 1}{4\beta^2} + \frac{m^4}{24\beta^3} + O\bigl((1 + m^6)\beta^{-4}\bigr)$. Set $t := d n(\frac{1}{2\beta} + \frac{1}{4\beta^2})$, so $\frac{1}{t} = \frac{2\beta - 1}{d n} + O(\beta^{-1})$. By Poisson summation on $\sum_{m \in \mathbb{Z}} m^2 e^{-t m^2}$, $\sum_{m=1}^\infty m^2 e^{-t m^2} = \frac{\sqrt{\pi}}{4} t^{-3/2} + O(t^{-5/2} e^{-\pi^2/t})$, with Gaussian moments $\langle m^2\rangle_t = \frac{3}{2t}$, $\langle m^4\rangle_t = \frac{15}{4t^2}$, $\langle m^6\rangle_t = \frac{105}{8t^3}$, and covariance $\operatorname{Cov}_t(m^2, m^4) = \frac{15}{2 t^3}$. Expanding $e^{d n m^4 / (24\beta^3)} = 1 + \frac{d n m^4}{24\beta^3} + O(\beta^{-2})$ at $m = O(\sqrt{\beta})$ shifts $\langle m^2 - 1\rangle$ by $\frac{d n}{24\beta^3}\frac{15}{2 t^3} = \frac{5}{2 d^2 n^2} + O(\beta^{-1})$; multiplying by $\frac{d n}{3}$ gives $\frac{d n}{3}\bigl(\frac{3(2\beta - 1)}{2 d n} - 1 + \frac{5}{2 d^2 n^2}\bigr) + O(\beta^{-1}) = \beta - \frac{1}{2} - \frac{d n}{3} + \frac{5}{6 d n} + O(\beta^{-1})$, proving (3.10). $\square$

---

## 4. Complete Rounding-Free Consumer Bridge via Row 2079 Input `(10)`

We now assemble Theorem 2.1 with `row 2079` (`library/gap-uvfix-astra62.md` route (b), `CITED`). Compared with `row 2078` Theorem 5.2, three improvements hold simultaneously:
1. **Exit `M4` is completely proved (`Theorem 2.1(3)`):** no open exit hypothesis enters the bridge for $\mathcal{M}_{\mathrm{1w}}$.
2. **Exact lattice power alignment eliminates rounding windows:** choosing $J_j \ge \lceil(K_j + 1)/r_0\rceil$ ensures $N_{\mathrm{box}, j} = L^{r_0 J_j}$ is already an exact integer multiple of $L^{K_j}$, so $N_j = 2^{k_0(q)+1} N_{\mathrm{box}, j} = n_{*, j} L^{K_j}$ hits an exact even physical side $n_{*, j} \in 2\mathbb{Z}_{>0}$ with zero rounding error.
3. **Weaker UV input and single-witness exit (`row 2079` `(10)`):** the open fixed-side two-cutoff rate `H-M2b` (`(J)`) is replaced by `row 2079`'s weaker single-radius polynomial choice `(10)`, and the band recurrence is needed only on a cofinal subsequence of release witnesses (indeed at one sufficiently late witness $j_*$).

Fix the Sussman-Alpoge release parameters and witnesses `Inputs L M g₀ K ν S` ($L \ge 13$ odd, $q := L^3 \ge 2197 \ge 256$, $\tau := \frac{q-1}{81}$, $k_0(q) := \lceil\log_2(4\lceil\log_2 q\rceil + 4)\rceil$, e.g. $k_0(2197) = 6$, and $\lim_{j\to\infty}\frac{\beta_{K_j}}{K_j \log L} = g_1 = \frac{11}{3\pi^2}$, `PurIo.lean` / `row 2065`).

- **Hypothesis `H-P4-M1W` (Neutral-augmented one-wall band recurrence, OPEN; C15 paid):** There exist $r_0 \in \mathbb{N}_{>0}$ ($L_{\mathrm{step}} := L^{r_0} \ge 13$), $\eta_0 \in (0, \frac{1}{3})$, and $J_0 \in \mathbb{N}_{>0}$ such that for infinitely many witness indices $j \in \mathbb{N}$ (i.e. $\exists^\infty j$), setting $\kappa_{\mathrm{net}} := (\frac{2}{3} + \eta_0) g_1$ and
  $$
  J_j := \max\!\left(J_0,\; \left\lceil \frac{K_j + 1}{r_0} \right\rceil,\; \left\lceil \frac{\beta_{K_j} + 1}{\kappa_{\mathrm{net}} \log L_{\mathrm{step}}} \right\rceil\right), \qquad h_{\mathrm{exit}} := \frac{1}{10085}, \tag{4.1}
  $$
  the neutral-augmented one-wall sequence $\mathcal{M}_{\mathrm{1w}}(m; J_j, \beta_{K_j})$ of (2.2) (with $\gamma_0 = 1$) satisfies, for every $m \in \{1, \dots, J_j\}$,
  $$
  \mathcal{M}_{\mathrm{1w}}\bigl(m;\, J_j, \beta_{K_j}\bigr) \le \max\!\Bigl(h_{\mathrm{exit}},\; \mathcal{M}_{\mathrm{1w}}\bigl(m - 1;\, J_j, \beta_{K_j}\bigr) - \kappa_{\mathrm{net}} \log L_{\mathrm{step}}\Bigr). \tag{4.2}
  $$
- **Hypothesis `H-UV-POLY` (`row 2079` input `(10)` at $\gamma := \frac{4 - 3\eta_0}{4(2 + 3\eta_0)} \in (r - 1, \frac{1}{2})$, OPEN):** Fix $k_T \in \mathbb{N}$ and $\gamma := \frac{4 - 3\eta_0}{4(2 + 3\eta_0)} \in (0, \frac{1}{2})$ before selecting any exit (`C12`). Using the rational-coefficient positive plaquette polynomials $P_{K, v}(b)$ of `row 2079` eq. (10) ($\eta := \frac{\tau}{8 q^4}$, $h_K := L^{K - k_T}$, $\mathcal{U} := \{L^{k_T} n : n \in 2\mathbb{Z}_{>0}\}$), there exists $K_B \ge K_{\mathrm{tail}}$ such that for each $u \in \mathcal{U}$, either $P_u^{q^4 d_K} \ge (1 + 5\eta)^{d_K} P_{R_K(u)}$ holds for all $K_{j} \ge K_B$ with $u \le h_{K_j}^\gamma$, or $P_{q u}^{d_K} \le (1 + \frac{15}{2}\eta)^{d_K} P_{R_K(u)}$ holds for all $K_{j} \ge K_B$ with $u \le h_{K_j}^\gamma$.

**Theorem 4.1 (Unconditional exit + rounding-free bridge from `H-P4-M1W` and `H-UV-POLY` to `HasMassGap` and `HasUniqueVacuum`, `PROVED`).** *Assume `Inputs L M g₀ K ν S` ($L \ge 13$ odd) together with `H-P4-M1W` and `H-UV-POLY`. Then there exists an explicit even integer $n_0 = q^2 n_{*, j_*} > 0$, fixed at a single reference cutoff $K_{j_*}$ before inspecting any finer cutoff (`C12`), such that $\Phi_{\beta_{K_j}}(n_0 L^{K_j}; L^3) \le \frac{61}{64}\frac{L^3 - 1}{81} < \frac{L^3 - 1}{81}$ for **every** $j \ge j_*$, establishing `CubicSeedAlong L M g₀ n₀ (L^3) K`, `HasMassGap (centredOf S) (gapRate (2 * L^3 * n₀))`, and `HasUniqueVacuum (centredOf S)`.*

*Proof.* Put $r := \frac{g_1}{\kappa_{\mathrm{net}}} = \frac{3}{2 + 3\eta_0}$. Since $\eta_0 \in (0, \frac{1}{3})$, $1 < r < \frac{3}{2}$ and $0 < r - 1 = \frac{1 - 3\eta_0}{2 + 3\eta_0} < \gamma = \frac{4 - 3\eta_0}{4(2 + 3\eta_0)} < \frac{1}{2}$, with strict gap $\sigma_0 := \gamma - (r - 1) = \frac{9\eta_0}{4(2 + 3\eta_0)} > 0$. Along the calibrated witnesses, $\frac{\beta_{K_j} + 1}{\kappa_{\mathrm{net}} \log L} = (r + o(1)) K_j$; since $r > 1$ and $K_j \to \infty$, for all sufficiently large $j$ the third argument in (4.1) dominates, giving $r_0 J_j \ge K_j + 1$ and $r_0 J_j - K_j = (r - 1 + o(1)) K_j$.

Set $N_{\mathrm{box}, j} := L_{\mathrm{step}}^{J_j} = L^{r_0 J_j} \ge L \ge 13 \ge 3$, $n_{*, j} := 2^{k_0(q)+1} L^{r_0 J_j - K_j} \in 2\mathbb{Z}_{>0}$, and $m_j := n_{*, j} L^{k_T} \in \mathcal{U}$, so $N_j := m_j h_{K_j} = n_{*, j} L^{K_j} = 2^{k_0(q)+1} N_{\mathrm{box}, j} \ge 3$ with zero rounding error. Moreover,
$$
\frac{q m_j}{h_{K_j}^\gamma} = q \, 2^{k_0(q)+1} L^{(1 + \gamma) k_T} \, L^{(r_0 J_j - K_j) - \gamma K_j} = C(L, k_T, \eta_0) \, L^{-(\sigma_0 + o(1)) K_j} \longrightarrow 0 \qquad (j \to \infty).
$$
Because (4.2) holds for infinitely many $j$, choose **one** witness index $j_*$ satisfying (4.2) so late that $K_{j_*} \ge K_B$, $r_0 J_{j_*} \ge K_{j_*} + 1$, and $q m_{j_*} \le h_{K_{j_*}}^\gamma$. By Theorem 2.1(1), $\mathcal{M}_{\mathrm{1w}}(0; J_{j_*}, \beta_{K_{j_*}}) \le \beta_{K_{j_*}} + 1 = \max(h_{\mathrm{exit}}, \beta_{K_{j_*}} + 1)$. Iterating (4.2) across $m = 1, \dots, J_{j_*}$ (`stoppedRecurrenceIter` in `OneWallExitP4.lean`) gives
$$
\mathcal{M}_{\mathrm{1w}}\bigl(J_{j_*};\, J_{j_*}, \beta_{K_{j_*}}\bigr) \le \max\!\Bigl(h_{\mathrm{exit}},\; \beta_{K_{j_*}} + 1 - J_{j_*} \kappa_{\mathrm{net}} \log L_{\mathrm{step}}\Bigr) = h_{\mathrm{exit}} = \frac{1}{10085}.
$$
By Theorem 2.1(3), this unconditionally implies $\Phi_{\beta_{K_{j_*}}}(N_{j_*}; q) \le \frac{1}{5041} < \tau = \frac{q-1}{81}$. Hence $m := m_{j_*}$ satisfies `row 2079` eq. (3) at $K_* = K_{j_*}$. By `row 2079`'s proved theorem "`(10) and (3) suffice without (2)`" (`library/gap-uvfix-astra62.md` lines 179–185; `singleExitToTailSeed` in `OneWallExitP4.lean`), freezing $n_0 := q^2 n_{*, j_*} \in 2\mathbb{Z}_{>0}$ yields $\Phi_{\beta_{K_j}}(n_0 L^{K_j}; q) \le \frac{61}{64}\tau < \tau$ for **every** $j \ge j_*$. Applying `CubicSeed.massGap_of_cubic` (`ym4d-term/GapChain/CubicSeed.lean` line 205) completes the proof. $\square$

**Corollary 4.2 (Parallel Route S2-ii bridge using pure $H_{\mathrm{1w}}$ + slice-pinning relation, `PROVED`).** *Suppose that in place of `H-P4-M1W`, the pure one-wall stiffness $\mathcal{K}_{j, J_j}(m) := H_{\mathrm{1w}}(L_{\mathrm{step}}^m a_{K_j}, 2 N_{\mathrm{box}, j} a_{K_j}; \beta_{K_j})$ satisfies $\mathcal{K}_{j, J_j}(m) \le \max(h_{\mathrm{exit}}', \mathcal{K}_{j, J_j}(m-1) - \kappa_{\mathrm{net}}\log L_{\mathrm{step}})$ ($m = 1, \dots, J_j$, $J_j := \max(J_0, \lceil(K_j+1)/r_0\rceil, \lceil\beta_{K_j}/(\kappa_{\mathrm{net}}\log L_{\mathrm{step}})\rceil)$) for infinitely many $j$, paired with the pure-Wilson slice-pinning exit relation (`H-PIN-1W`):*
$$
H_{\mathrm{1w}}(n a_{K_j}, 2 n a_{K_j}; \beta_{K_j}) \le h_{\mathrm{exit}}' \quad\Longrightarrow\quad \mathbb{E}_{U \sim \mu_n^{\mathrm{diag}}(\mathbb{T}_{2n}^3)}\bigl[\mathcal{E}_n(U, \mathbf{1}; \beta_{K_j})\bigr] \le \frac{1}{80680} \qquad (n = N_{\mathrm{box}, j}). \tag{4.3}
$$
*Then together with `H-UV-POLY` (`row 2079` `(10)`), the same conclusions `CubicSeedAlong`, `HasMassGap`, and `HasUniqueVacuum` hold.*

*Proof.* At $m = 0$, $\mathcal{K}_{j, J_j}(0) \le \beta_{K_j}$ (`row 2078` Theorem 3.1(3)), so iterating to $m = J_{j_*}$ gives $H_{\mathrm{1w}}(N_{\mathrm{box}, j_*} a_{K_{j_*}}, 2 N_{\mathrm{box}, j_*} a_{K_{j_*}}; \beta_{K_{j_*}}) \le h_{\mathrm{exit}}'$. Applying (4.3) and Theorem 1.3(2) yields $\Phi_{\beta_{K_{j_*}}}(N_{j_*}; q) \le \frac{1}{5041} < \tau$, and the remainder of the proof of Theorem 4.1 applies verbatim. $\square$

---

## 5. Missing Lemmas, Stop Analysis, Restatement Audit, and Verification

### 5.1 Exact Statements of the Missing Band Obligations (`GUESSED`, Open)

Sections 1–4 reduce the calibrated band problem (given `row 2079`'s polynomial UV input `H-UV-POLY`) to **either** of two sharply quantified non-perturbative targets:

1. **Target I (`Open Lemma P4-M1W-BAND`, Route S2-i — single-monotone form with exit already proved):**
   *Let $G = \mathrm{SU}(2)$ on the calibrated trajectory $\beta_{K_j} = \operatorname{betaAt}(L, M, K_j, g_0)$ ($L \ge 13$ odd, $g_1 = \frac{11}{3\pi^2}$). Prove that there exist $r_0 \in \mathbb{N}_{>0}$ ($L_{\mathrm{step}} = L^{r_0}$), $\eta_0 \in (0, \frac{1}{3})$, and $J_0 \in \mathbb{N}_{>0}$ such that for infinitely many $j \in \mathbb{N}$, with $J_j$ as in (4.1), $N_{\mathrm{box}, j} = L_{\mathrm{step}}^{J_j}$, and $d_m = L_{\mathrm{step}}^m$, every $m \in \{1, \dots, J_j\}$ satisfies:*
   - *Whenever $\mathcal{M}_{\mathrm{1w}}(m-1; J_j, \beta_{K_j}) > \frac{1}{10085} + (\frac{2}{3} + \eta_0) g_1 \log L_{\mathrm{step}}$,*
     $$
     \frac{d_{m-1}}{8 N_{\mathrm{box}, j}^3}\Bigl(u_{d_{m-1}}(\mathbf{1}) - L_{\mathrm{step}}\mathbb{E}_{P_{d_{m-1}, (L_{\mathrm{step}}-1)d_{m-1}}}\bigl[u_{d_{m-1}}\bigr]\Bigr) + \Bigl(\mathcal{N}(d_{m-1}; \beta_{K_j}) - \mathcal{N}(d_m; \beta_{K_j})\Bigr) \ge \left(\frac{2}{3} + \eta_0\right) g_1 \log L_{\mathrm{step}}; \tag{5.1}
     $$
   - *Whenever $\mathcal{M}_{\mathrm{1w}}(m-1; J_j, \beta_{K_j}) \le \frac{1}{10085} + (\frac{2}{3} + \eta_0) g_1 \log L_{\mathrm{step}}$, $\mathcal{M}_{\mathrm{1w}}(m; J_j, \beta_{K_j}) \le \frac{1}{10085}$.*

2. **Target II (`P4-1W-BAND` + `PIN-1W-WILSON`, Route S2-ii — decoupled stiffness + pure-Wilson neutral-charged relation):**
   *Prove the first term of (5.1) alone down to $h_{\mathrm{exit}}' > 0$ (`row 2078` Lemma `P4-1W-BAND` on $\mathbb{T}_{2 N_{\mathrm{box}, j}}^3$), together with the pure-Wilson slice-pinning bound (4.3): for pure isotropic Wilson Yang-Mills on $[0, n]_t \times \mathbb{T}_{2n}^3$, $H_{\mathrm{1w}}(n a_{K_j}, 2 n a_{K_j}; \beta_{K_j}) \le h_{\mathrm{exit}}' \implies \mathbb{E}_{U \sim \mu_n^{\mathrm{diag}}(\mathbb{T}_{2n}^3)}[\mathcal{E}_n(U, \mathbf{1}; \beta_{K_j})] \le \frac{1}{80680}$ (or $\le \frac{1}{18}$ on the four aspect ratios $\Sigma_r$).*

### 5.2 Transparent Split Analysis, Stop Reasons, and Admissibility Audit (`ARGUED` / `PROVED`)

1. **Honest decomposition of `P4-M1W-BAND` (`ARGUED`):** Because $0 \le \mathcal{N}(d; \beta) < 1$ is bounded by $1$ whereas $H_{\mathrm{1w}}(a) \approx \beta_{K_j} \sim g_1 K_j \log L$, `P4-M1W-BAND` does **not** smuggle a trivial cancellation:
   - Across the $J_j - O(1) \asymp K_j$ scales where $\mathcal{M}_{\mathrm{1w}} \in [2, \beta_{K_j} + 1]$, $\mathcal{N}$ can contribute at most $1$ to the total drop (Theorem 2.1(1)), so $H_{\mathrm{1w}}$ must supply the $> \frac{2}{3} g_1 \log L_{\mathrm{step}}$ running rate across the order-one band.
   - Across the final $O(1)$ infrared steps where $H_{\mathrm{1w}} \le 1$ while $\mathcal{M}_{\mathrm{1w}} > \frac{1}{10085}$, (5.1) requires $\mathcal{N}(d_m; \beta_{K_j})$ to drop below $\frac{1}{10085}$ within $O(1)$ scale steps — which is substantively the pure-Wilson infrared exit from small $H_{\mathrm{1w}}$ to small $\Delta_{\mathrm{per}}$.
2. **Restatement audit (Standing: R1, NOT R2 equivalent to the mass gap; `ARGUED`):**
   - Neither `P4-M1W-BAND` nor (`P4-1W-BAND` + `PIN-1W-WILSON`) is equivalent to the mass gap: a gapped theory whose effective stiffness runs slower than $\frac{2}{3} g_1$ (for instance at rate $\frac{1}{2} g_1$, like the 2D $\mathrm{O}(3)$ model relative to its one-loop rate) has a mass gap yet violates (5.1).
   - Conversely, on $\mathcal{M}_{\mathrm{1w}}$, **every** conformal-window / gapless twin fails (5.1): if an infrared fixed point has $g_*^{-2} > h_{\mathrm{exit}}$, $H_{\mathrm{1w}}$ stalls above $h_{\mathrm{exit}}$; and even if $0 < g_*^{-2} < h_{\mathrm{exit}}$ (where pure $H_{\mathrm{1w}}$ crossed below $h_{\mathrm{exit}}$ in `row 2078` §6.3), gapless neutral excitations keep $\Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3) \ge c_{\mathrm{IR}} > 0$ bounded away from zero, stalling $\mathcal{M}_{\mathrm{1w}}$ above $\frac{c_{\mathrm{IR}}}{1 + c_{\mathrm{IR}}} > \frac{1}{10085}$ (`K5` strengthened!).
3. **Why our methods stop at `P4-M1W-BAND` / `PIN-1W-WILSON` (`ARGUED`):**
   - **On the band step (`Theorem 3.1`):** Theorem 3.1 proves that on unanchored slabs, moving internal cut coordinates along $E$ yields zero net Fisher-information gain at every coupling and every rough pin because $\partial_\theta D_\Phi \log Z_{\mathrm{cut}}(0, w) \equiv 0$. Hence any proof of (5.1) must bound the interior score variance $v_d(z) = \operatorname{Var}_{\omega \mid z}(\partial_\theta A_d(0, \omega, z))$ in (3.7) from below on typical rough slices $z \sim P_{d, (L-1)d}$ at order-one coupling, where $-\log k_d(0, z)$ is non-convex (ruling out Brascamp-Lieb/Bakry-Emery) and layerwise Doob minorization (`row 2078` Theorem 4.2(2)) decays exponentially in $|\Sigma|$.
   - **On the pure-Wilson neutral-charged relation (`PIN-1W-WILSON`):** Theorem 1.2 reduces the periodic neutral defect $\Delta_{\mathrm{per}}(n; \mathbb{T}_{2n}^3; \beta)$ to the one-wall slice-pinning excess $\mathbb{E}_{U \sim \mu_n^{\mathrm{diag}}}[\mathcal{E}_n(U, \mathbf{1})]$. However, $H_{\mathrm{1w}}(n a, 2 n a; \beta)$ controls only global flat-holonomy twists $U = e^{\theta H}$ (bounding $1 - p_{\mathbf{1},\mathbf{1}} \le \frac{4}{c_*} H_{\mathrm{1w}}$), whereas $\mu_n^{\mathrm{diag}}$ samples general non-flat spatial slices $U$ carrying localized contractible magnetic vortices and interior glueball loops whose global wall representation is $(\mathbf{1}, \mathbf{1})$. Bridging $H_{\mathrm{1w}} \ll 1$ to $\mathbb{E}_{\mu_n^{\mathrm{diag}}}[\mathcal{E}_n(U, \mathbf{1})] \ll 1$ at isotropic $\gamma = \beta_K$ requires a pure-Wilson spatial-mixing estimate across physical scale $n a$ (analogous in strength to `row 2072` eq. (11), where cluster expansion stops at $512 \gamma \le \frac{1}{2}$).

| # | Requirement (`row 2048` §3.9 & §0b) | How $\mathcal{M}_{\mathrm{1w}}$ and Theorems 1.2–4.1 meet it | Standing |
|---|---|---|---|
| K1 | Annealed: no supremum over pins | Both $H_{\mathrm{1w}}$ and $\mathcal{N}$ are annealed Gibbs expectations/log-ratios (`eqs. (2.2), (1.7)`). | `PROVED` |
| K2 | Calibrated trajectory; excludes spectator & coexistence | Stated on $\beta_{K_j} = \operatorname{betaAt}(L, M, K_j, g_0)$; check 2076's neutral spectator is explicitly rejected by $> 9600 h_{\mathrm{exit}}$ (`Theorem 2.1(4)`). | `PROVED` |
| K3 | Reads the Wilson weight quantitatively | Uses GL3 positivity, exact Casimir moments, Debye $S^3$ shifts, and $g_1(G) = \frac{11 c_H}{24\pi^2}$. | `PROVED` |
| K4 | Centre-free (valid for $G_2, F_4, E_8$) | Propositions/Theorems 1.1–3.1 hold for every compact connected simple $G$ with zero center twists. | `PROVED` |
| K5 | Fails for AF theory with IR fixed point (high or low $g_*^{-2}$) | High $g_*^{-2}$ stalls $H_{\mathrm{1w}}$; low $g_*^{-2}$ with gapless modes stalls $\mathcal{N}(d)$. | `ARGUED` |
| K6 | Uses positivity of the measure in the band | Reflection positivity $T_\Sigma \ge 0$ is load-bearing in Proposition 1.1 and Theorems 1.2, 1.3, 2.1. | `PROVED` |
| K7 | Fails as a proof for 4D $\mathrm{U}(1)$ and 5D $\mathrm{SU}(2)$ | 4D $\mathrm{U}(1)$ has $c_H = 0 \implies g_1 = 0$ and Coulomb $H_{\mathrm{1w}} > h_{\mathrm{exit}}$; 5D has $h^{-1} - (Lh)^{-1}$ with no $\log L$. | `CITED` / `PROVED` |
| K8 | Gain $> \frac{2}{3} g_1$ matched to UV leg | Matched directly to `row 2079` `(10)` via $0 < r - 1 < \gamma < \frac{1}{2}$ with zero rounding window (`Theorem 4.1`). | `PROVED` |
| K9 | Exact at order-one coupling; nothing numerical load-bearing | Every proof in Sections 1–4 is analytic or exact rational arithmetic. | `PROVED` |
| K10 | S1 + S2 + S3 compliance | One moving wall (`S1`), neutral sector covered both ways (`S2`), and `row 2079` `(10)` carry (`S3`). | `PROVED` |

### 5.3 Verification Files and Replay Instructions

All scripts and formal files are recorded under `ym4d-p4-1w-carbon/` (no sample arrays, no absolute paths):
- `ym4d-p4-1w-carbon/verify_p4_1w.py`: pure standard-library exact `int`/`fractions.Fraction` verification (`python3 -IB`, `OPENBLAS_NUM_THREADS=1`, runtime $< 1$ s), passing all six suites (`TOTAL: PASS=6 FAIL=0`).
- `ym4d-p4-1w-carbon/OneWallExitP4.lean`: written for **Lean 4.36.0** (`import Init` only, `set_option autoImplicit false`, all binder types annotated, zero `native_decide`, zero block-comment delimiters anywhere in the file), containing thirteen theorems (`spectralAndSeedThresholds`, `neutralZeroAtOneWitness`, `dyadicZ3AndSpectatorBounds`, `pythagoreanStepAndDebyeControl`, `nonnegSumBound`, `telescopeDiff`, `telescopeLowerBound`, `maxInt_spec`, `stoppedRecurrenceStep`, `stoppedRecurrenceIter`, `exactPowerAlignment`, `singleExitToTailSeed`, `row2079CarryExponents`) with `#print axioms` on each.
- `ym4d-p4-1w-carbon/replay.sh` and `ym4d-p4-1w-carbon/replay.txt`: `sh ym4d-p4-1w-carbon/replay.sh` runs `verify_p4_1w.py` and syntax/hygiene checks on `OneWallExitP4.lean`. Because Lean 4.36.0 is not installed in this checkout environment, kernel replay on the Mac mini is pending; nothing here is called Lean-checked until the lead replays it.

---

## 6. Summary

1. **Neutral-sector exit (`S2`) solved unconditionally in two dual ways for every compact connected simple Lie group $G$ (`PROVED` by hand):**
   - **Route S2-ii (Pure-Wilson slab-to-periodic fidelity bridge, `Proposition 1.1`, `Theorem 1.2`, `Theorem 1.3`):** Proves the all-range spectral lower bound $\Delta_{\mathrm{per}}(d; \Sigma; \beta) \ge \max\bigl(\log(1+\Theta), \log\frac{(1+\Theta)^2}{1+\Theta^2}\bigr)$, the exact reflection-positive identity $\exp(-\Delta_{\mathrm{per}}) = \mathbb{E}_{\mu_d^{\mathrm{diag}}\otimes\mu_d^{\mathrm{diag}}}[\rho_d(U, W)^2]$, the one-wall slice-pinning inequality $1 - \exp(-\Delta_{\mathrm{per}}) \le 8\mathbb{E}_{\mu_d^{\mathrm{diag}}}[\mathcal{E}_d(U, \mathbf{1})]$ (detecting even neutral eigenstates with $\psi_\alpha(\mathbf{1}) = 0$), and a self-contained general-$G$ dyadic pressure-excess telescope $\Phi_\beta(2^{k_0+1} n; q) \le \frac{16 q^4}{5041}(5041\operatorname{seed}(n))^{2^{k_0}}$ giving explicit neutral-inclusive cubic exits ($\mathbb{E}[\mathcal{E}_n(U, \mathbf{1})] \le \frac{1}{80680}$ on $\mathbb{T}_{2n}^3$, or $\le \frac{1}{18}$ on $\Sigma_0, \dots, \Sigma_3$).
   - **Route S2-i (Neutral-augmented one-wall monotone $\mathcal{M}_{\mathrm{1w}}$, `Theorem 2.1`):** Replaces $H_{\mathrm{1w}}$ by $\mathcal{M}_{\mathrm{1w}}(m; J, \beta) = H_{\mathrm{1w}}(d_m a, 2 N_{\mathrm{box}} a; \beta) + \gamma_0 \mathcal{N}(d_m; \beta)$ where $\mathcal{N}(d; \beta) = \frac{\Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3; \beta)}{1 + \Delta_{\mathrm{per}}(d; \mathbb{T}_{2d}^3; \beta)} \in [0, 1)$, proving bare UV start $\le \beta + \gamma_0$, $100\%$ of the $g_1(G)\log L$ continuum Gaussian slope (with exponentially small UV-cutoff error $65 D (1 + h\Lambda_{\mathrm{UV}}/\pi)^2 e^{-h\Lambda_{\mathrm{UV}}}$), an **unconditional** cubic exit at $h_{\mathrm{exit}} = \frac{1}{10085}$ (`M4` completely closed), and $> 9600 h_{\mathrm{exit}}$ rejection of check 2076's neutral $\mathbb{Z}_2$ spectator at $H_{\mathrm{1w}} = 0$.
2. **One-wall band step (`Theorem 3.1`, `Theorem 3.2`) and rounding-free `row 2079` bridge (`Theorem 4.1`, `Corollary 4.2`, `PROVED` by hand):**
   - **Theorem 3.1** proves pointwise Weyl parity $T^d(U_{-\theta}, z) = T^d(U_{+\theta}, z)$ and universal mixed-Hessian vanishing $\partial_\theta D_\Phi \log Z_{\mathrm{cut}}(0, w) \equiv 0$, proving that moving internal cuts at any speed $c \in \mathbb{R}$ cancels identically upon marginalization at all $L \ge 2$.
   - **Theorem 3.2** proves the exact interior-variance formula $u_1(z) = \beta\cos\alpha - \frac{1}{3}\beta^2\sin^2\alpha$ and $(3, 4, 5)$ finite-coupling doubling bound $H_{\mathrm{1w}}(a; \beta) - H_{\mathrm{1w}}(2a; \beta) \ge \frac{1}{2} > (\frac{2}{3} + \frac{1}{4}) g_1\log 2$ ($\beta \ge 1, n = p_1 = p_2 = 1$), plus the all-$d, n$ paired-plane ($\gamma = 0$) Debye shift $\frac{d n}{3} + \frac{1}{2} - \frac{5}{6 d n}$.
   - **Theorem 4.1** proves a rounding-free single-exit bridge from `H-P4-M1W` + `row 2079` `(10)` (`H-UV-POLY`) to `CubicSeedAlong`, `HasMassGap`, and `HasUniqueVacuum`, eliminating both `H-M4-1W` and fixed-side `(J)`.
3. **Still open:** `Open Lemma P4-M1W-BAND` (or `P4-1W-BAND` + `PIN-1W-WILSON`), `row 2079` input `(10)` (`H-UV-POLY`), and the Clay Yang-Mills existence and mass gap problem.

RESULT: Row 2083 (Carbon, author only, unchecked; Lemma P4-1W-BAND / P4-M1W-BAND on the calibrated band, row 2079 input (10), and the Clay Yang-Mills problem remain OPEN). PROVED by hand for every compact connected simple Lie group G: Proposition 1.1 and Theorem 1.2 (exact all-range spectral lower bound on Delta_per, reflection-positive kernel-fidelity identity exp(-Delta_per) = E[rho_d(U, W)^2], and one-wall slice-pinning bound 1 - exp(-Delta_per) <= 8*E[E_d(U, 1)] detecting neutral states even when psi_alpha(1) = 0); Theorem 1.3 (self-contained general-G dyadic pressure-excess telescope Phi(2^(k0+1)*n; q) <= (16*q^4/5041)*(5041*seed(n))^(2^k0) giving neutral-covering exits at E[E_n(U, 1)] <= 1/80680 on T_{2n}^3 or <= 1/18 on Sigma_0..3); Theorem 2.1 (neutral-augmented monotone M_1w = H_1w + gamma_0*N with bare start <= beta + gamma_0, full 100% g_1(G)*log(L) Gaussian slope with 65*D*(1 + h*Lambda_UV/pi)^2*exp(-h*Lambda_UV) UV tail, unconditional cubic exit at h_exit = 1/10085 closing M4 without extra hypotheses, and > 9600*h_exit rejection of check 2076's neutral spectator); Theorem 3.1 (pointwise Weyl parity T^d(U_{-theta}, z) = T^d(U_{+theta}, z) and exact cancellation of moving internal cuts on unanchored slabs at all L >= 2); Theorem 3.2 (exact (3, 4, 5) finite-coupling doubling bound >= 1/2 at n=p1=p2=1 and all-d,n paired-plane Debye asymptotic dn/3 + 1/2 - 5/(6*dn)); Theorem 4.1 and Corollary 4.2 (rounding-free single-exit consumer bridges via row 2079 input (10) into Theorem CUB). Exact Python checks PASS=6 FAIL=0 (`ym4d-p4-1w-carbon/verify_p4_1w.py`); Lean 4.36.0 `Init` file `ym4d-p4-1w-carbon/OneWallExitP4.lean` written (13 theorems, no native_decide), Mac mini kernel replay pending.
