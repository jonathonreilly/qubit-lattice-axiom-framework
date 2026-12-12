Provenance: Gemini 4 Carbon (High), highest effort, commit a56d1a9a7, not an audit.

# Independent Cross-Provider Review: Finite Spatial-Slice Interface Bound on $(\mathbb{Z}/8\mathbb{Z})^3$

## 0. Pre-Reading First-Principles Derivation and Normalization Checks

*(Written prior to reading `~/ym4d-lead/committee/codex-X/return-slice.md`, its scripts, or any other repository files.)*

### 0.1 Lattice Geometry and Measure Normalizations

1. **Graph $G = (V, E)$ and spatial plaquettes $P$ [PROVED]:**
   - Vertex set $V = (\mathbb{Z}/8\mathbb{Z})^3$, $|V| = 8^3 = 512$.
   - Undirected nearest-neighbor edges equipped with one fixed orientation $e = xy$ per edge: each vertex has degree $6$, so $|E| = 3 \times 8^3 = 1536$.
   - Spatial plaquettes $P$: at each vertex $x \in V$ and each unordered pair of distinct coordinate directions $\{\mu, \nu\} \subset \{1, 2, 3\}$, there is a unique $4$-cycle plaquette $p$, occurring once. Since $L = 8 \ge 3$, all $4$ edges of each plaquette are distinct, $|P| = 3 \times 8^3 = 1536$, and every edge $e \in E$ belongs to $4$ spatial plaquettes.
   - Graph girth is $4$ (achieved strictly by the $1536$ elementary plaquettes $p \in P$); the shortest topologically non-trivial (winding) closed loop has length $8$.

2. **Group $SU(2)$, Haar measure, and character expansion [PROVED]:**
   - Defining ($2 \times 2$) class function: $x(g) = \frac{1}{2}\operatorname{Re}\operatorname{tr}(g) = \frac{1}{2}\operatorname{tr}(g) = \cos\theta \in [-1, 1]$, where $e^{\pm i\theta}$ ($\theta \in [0, \pi]$) are the eigenvalues of $g \in SU(2)$.
   - Normalized Haar measure on class functions: $\int_{SU(2)} f(g)\, dg = \frac{2}{\pi} \int_0^\pi f(\theta) \sin^2\theta\, d\theta$, with $\frac{2}{\pi}\int_0^\pi \sin^2\theta\, d\theta = 1$.
   - Irreducible characters $\chi_n(\theta) = \frac{\sin((n+1)\theta)}{\sin\theta} = U_n(\cos\theta)$ for $n \in \mathbb{Z}_{\ge 0}$ (spin $j = n/2$, dimension $d_n = n + 1$), satisfying $\int_{SU(2)} \chi_n(g) \chi_m(g)\, dg = \delta_{nm}$ and $\int_{SU(2)} \chi_n(gh)\chi_m(g^{-1}k)\, dg = \frac{\delta_{nm}}{d_n} \chi_n(hk)$. Note $\chi_0(g) = 1$ and $\chi_1(g) = 2 x(g)$.
   - Single-link partition function and character coefficients ($s > 0$):
     $$z(s) := \int_{SU(2)} e^{s x(g)}\, dg = \frac{2}{\pi} \int_0^\pi e^{s\cos\theta}\sin^2\theta\, d\theta = I_0(s) - I_2(s) = \frac{2}{s} I_1(s),$$
     and for every $n \ge 0$,
     $$\int_{SU(2)} e^{s x(g)} \chi_n(g)\, dg = I_n(s) - I_{n+2}(s) = \frac{2(n+1)}{s} I_{n+1}(s).$$
   - Therefore, the normalized heat-kernel-like link density $k_s(g) = e^{s x(g)} / z(s)$ expands uniformly and absolutely on $SU(2)$ as:
     $$k_s(g) = \sum_{n=0}^\infty d_n\, u_n(s)\, \chi_n(g) = 1 + \sum_{n=1}^\infty (n+1)\, u_n(s)\, \chi_n(g), \qquad u_n(s) := \frac{I_{n+1}(s)}{I_1(s)}.$$
     From $I_m(s) = \sum_{k=0}^\infty \frac{(s/2)^{m+2k}}{k!(m+k)!}$, term-by-term comparison yields $0 < \frac{I_{m+1}(s)}{I_m(s)} < \frac{s}{2(m+1)}$ for all $m \ge 0, s > 0$, hence
     $$0 < u_n(s) < \frac{(s/2)^n}{(n+1)!} \quad (n \ge 1,\ s > 0).$$
     At $s = 17/20 = 0.85$ ($s/2 = 17/40 = 0.425$), $u_1(17/20) = I_2(0.85)/I_1(0.85) \approx 0.20638 < 0.2125$, and $u_2(17/20) = I_3(0.85)/I_1(0.85) \approx 0.02879 < 0.03011$.

3. **Spatial probability measure $\nu_b$ and slice kernel $Q_U(A)$ [PROVED]:**
   - $\nu_b(dA) = Z_{\mathrm{sp}}(b)^{-1} \exp\bigl(b \sum_{p \in P} x(A_p)\bigr) \prod_{e \in E} dA_e$, with $Z_{\mathrm{sp}}(b) = \int_{SU(2)^E} \exp\bigl(b \sum_{p \in P} x(A_p)\bigr) \prod_{e \in E} dA_e \in [e^{-1536 b}, e^{1536 b}]$.
   - For fixed $U = (U_e)_{e \in E} \in SU(2)^E$,
     $$Q_U(A) = \int_{SU(2)^V} \prod_{e = xy \in E} k_s\bigl(A_e g_y U_e^{-1} g_x^{-1}\bigr) \prod_{x \in V} dg_x.$$
   - Pointwise positivity: $k_s(M) \ge e^{-2s} > 0$, so $Q_U(A) > 0$ for all $A, U$, and $\nu_b(Q_U) > 0$ for all $U$.
   - Gauge invariance: $Q_U(A)$ is separately invariant under $A_e \mapsto h_x A_e h_y^{-1}$ and $U_e \mapsto w_x U_e w_y^{-1}$ ($h, w \in SU(2)^V$), and symmetric: $Q_U(A) = Q_A(U)$.
   - Target inequality at $b = s = 17/20$:
     $$\sup_{U \in SU(2)^E} \log \left[ \frac{\nu_b(Q_U^2)}{\nu_b(Q_U)^2} \right] \le \frac{1}{16} = 0.0625.$$

### 0.2 Orthonormal Spin-Network Expansion, Two-Copy Structure, and Cancellation

1. **Exact spin-network expansion of $Q_U(A)$ [PROVED]:**
   Expanding each edge factor $k_s(A_e g_y U_e^{-1} g_x^{-1}) = \sum_{n_e \ge 0} d_{n_e} u_{n_e}(s) \operatorname{tr}\bigl(\rho_{n_e}(A_e)\rho_{n_e}(g_y)\rho_{n_e}(U_e^{-1})\rho_{n_e}(g_x^{-1})\bigr)$ and integrating $\prod_{x \in V} dg_x$ projects at each vertex $x \in V$ onto the orthogonal invariant subspace $\mathcal{H}_x(\mathbf{n})^{SU(2)}$ of dimension $m_x(\mathbf{n}) = \int_{SU(2)} \prod_{e \ni x} \chi_{n_e}(g)\, dg$. Choosing an orthonormal basis $\{\phi_{x,\alpha_x}\}_{\alpha_x = 1}^{m_x(\mathbf{n})}$ of $\mathcal{H}_x(\mathbf{n})^{SU(2)}$ at each $x \in V$ produces an orthonormal basis $\{\psi_{\mathbf{n},\boldsymbol{\alpha}}\}_{\mathbf{n},\boldsymbol{\alpha}}$ of $L^2_{\mathrm{gauge}}(SU(2)^E, dA)$ ($\psi_{\mathbf{0}} \equiv 1$), in which
   $$Q_U(A) = \sum_{\mathbf{n} \in \mathbb{Z}_{\ge 0}^E} \left(\prod_{e \in E} u_{n_e}(s)\right) \sum_{\boldsymbol{\alpha}} \psi_{\mathbf{n},\boldsymbol{\alpha}}(A)\, \overline{\psi_{\mathbf{n},\boldsymbol{\alpha}}(U)}.$$
   Every term with $m_x(\mathbf{n}) \ne 0$ for all $x \in V$ satisfies even spin-sum $\sum_{e \ni x} n_e \in 2\mathbb{Z}$ and the polygon inequality $n_{e_0} \le \sum_{e \ni x, e \ne e_0} n_e$ at every vertex; in particular $\operatorname{supp}(\mathbf{n}) = \{e : n_e \ge 1\}$ has no degree-$1$ vertices, so for $\mathbf{n} \ne \mathbf{0}$ on $(\mathbb{Z}/8\mathbb{Z})^3$ one has $|\operatorname{supp}(\mathbf{n})| \ge 4$.

2. **Two copies on the same $A$ and exact cancellation of terms missing one copy [PROVED]:**
   Writing $Q_U(A) = 1 + \widetilde{Q}_U(A)$ where $\widetilde{Q}_U(A)$ sums over $\mathbf{n} \ne \mathbf{0}$:
   - Two copies sharing the same $A \sim \nu_b$ give $\nu_b(Q_U^2) = 1 + 2\nu_b(\widetilde{Q}_U) + \nu_b(\widetilde{Q}_U^2)$.
   - The denominator is $\nu_b(Q_U)^2 = \bigl(1 + \nu_b(\widetilde{Q}_U)\bigr)^2 = 1 + 2\nu_b(\widetilde{Q}_U) + \nu_b(\widetilde{Q}_U)^2$.
   - Subtracting gives the exact covariance identity
     $$\nu_b(Q_U^2) - \nu_b(Q_U)^2 = \operatorname{Var}_{\nu_b}(Q_U) = \sum_{\mathbf{n}_1 \ne \mathbf{0},\, \mathbf{n}_2 \ne \mathbf{0}} \left(\prod_{e \in E} u_{n_{1,e}}(s) u_{n_{2,e}}(s)\right) \sum_{\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2} \overline{\psi_{\mathbf{n}_1,\boldsymbol{\alpha}_1}(U)}\, \psi_{\mathbf{n}_2,\boldsymbol{\alpha}_2}(U)\, \operatorname{Cov}_{\nu_b}\!\bigl(\psi_{\mathbf{n}_1,\boldsymbol{\alpha}_1},\, \overline{\psi_{\mathbf{n}_2,\boldsymbol{\alpha}_2}}\bigr).$$
   Thus $(\mathbf{n}_1, \mathbf{n}_2) = (\mathbf{0}, \mathbf{0})$, $(\mathbf{n}_1, \mathbf{0})$ ($\mathbf{n}_1 \ne \mathbf{0}$), and $(\mathbf{0}, \mathbf{n}_2)$ ($\mathbf{n}_2 \ne \mathbf{0}$) cancel identically between $\nu_b(Q_U^2)$ and $\nu_b(Q_U)^2$. Every surviving pair requires $\mathbf{n}_1 \ne \mathbf{0}$ and $\mathbf{n}_2 \ne \mathbf{0}$ simultaneously ($|\operatorname{supp}(\mathbf{n}_1)| \ge 4$ and $|\operatorname{supp}(\mathbf{n}_2)| \ge 4$, hence temporal weight at least order $u_1(s)^8$!).
   - *Important warning on $\nu_b(Q_U)$:* When $b = 0$, $\nu_0(\psi_{\mathbf{n},\boldsymbol{\alpha}}) = \delta_{\mathbf{n},\mathbf{0}}$, so $\nu_0(Q_U) \equiv 1$ independent of $U$. When $b \ne 0$, $\nu_b(Q_U) = 1 + \nu_b(\widetilde{Q}_U)$ **depends explicitly on $U$** and cannot be replaced by $1$ without bounding its $U$-dependent deviation.

3. **Center-frustration sign-flip identity on $(\mathbb{Z}/8\mathbb{Z})^3$ [PROVED]:**
   Because $L = 8$ is even, the central configuration $U^{(-)}_e = \sigma_e I$ with $\sigma_{(x_1,x_2,x_3),\hat 1} = 1$, $\sigma_{(x_1,x_2,x_3),\hat 2} = (-1)^{x_1}$, $\sigma_{(x_1,x_2,x_3),\hat 3} = (-1)^{x_1+x_2}$ is well-defined on $(\mathbb{Z}/8\mathbb{Z})^3$ and has plaquette holonomy $U^{(-)}_p = -I$ ($\sigma_p = -1$) on all $1536$ spatial plaquettes. Since $\sigma_e I \in Z(SU(2))$ commutes with $g_x, g_y$, changing variables $\tilde A_e = \sigma_e A_e$ yields $Q_{U^{(-)}}(A) = Q_I(\tilde A)$ and $x(A_p) = -x(\tilde A_p)$, so
   $$\frac{\nu_b(Q_{U^{(-)}}^2)}{\nu_b(Q_{U^{(-)}})^2} = \frac{\nu_{-b}(Q_I^2)}{\nu_{-b}(Q_I)^2}.$$

### 0.3 Pre-Reading Small-Graph Calculations (Single Plaquette, Winding Cycle, and Domino Junction)

1. **Single $4$-cycle / winding $L$-cycle [PROVED]:**
   - On a single cycle $\gamma$ of length $L$ with no spatial plaquettes ($b=0$), sequential Haar convolution gives $Q_U(A) = \sum_{n=0}^\infty u_n(s)^L \chi_n(A_\gamma) \chi_n(U_\gamma)$, so $\nu_0(Q_U) = 1$ and $\nu_0(Q_U^2) = 1 + \sum_{n=1}^\infty u_n(s)^{2L} \chi_n(U_\gamma)^2 \le 1 + \sum_{n=1}^\infty d_n^2 u_n(s)^{2L} = \nu_0(Q_I^2)$. On $(\mathbb{Z}/8\mathbb{Z})^3$, minimal winding cycles have $L = 8$, carrying $u_1(s)^{16}$ in two copies at $b=0$.
   - On a single $4$-cycle with one spatial plaquette at coupling $b$: $\nu_b(Q_U) = 1 + \sum_{n=1}^\infty d_n u_n(b) u_n(s)^4 \chi_n(U_p)$, confirming explicit $U$-dependence of the denominator; at leading order $u_1(s)^8$, $\nu_b(Q_U^2) - \nu_b(Q_U)^2 = u_1(s)^8 \chi_1(U_p)^2 \bigl(1 + 3 u_2(b) - 4 u_1(b)^2\bigr) + O(u_1(s)^8 u_2(s)^4)$.
   - Order-of-magnitude benchmark on $(\mathbb{Z}/8\mathbb{Z})^3$ at $b = 0, U = I$, $s = 17/20$: the $1536$ elementary $4$-cycles contribute $1536 \times 4 u_1(17/20)^8 \approx 0.02024$, roughly one-third of $1/16 = 0.0625$, whereas naive single-copy link-walk growth has $5 u_1(17/20) \approx 1.0319 > 1$ and naive single-plaquette polymer adjacency has $12 u_1(17/20) \approx 2.4766 > 1$. Thus any valid proof at $b = s = 17/20$ cannot rely on an ungrouped single-copy walk or ungrouped single-plaquette Kotecký–Preiss bound.

2. **Domino / theta graph with degree-$3$ junctions [PROVED]:**
   Let $G_{\mathrm{dom}}$ consist of two $4$-cycles $p_1, p_2$ sharing one middle edge $e_0 = xy$, with outer $3$-edge paths $L, R$ oriented $x \to y$. Integrating out the degree-$2$ vertices reduces each $3$-edge path to holonomies $A_L, U_L$ and $A_R, U_R$ with weights $u_{n_L}(s)^3, u_{n_R}(s)^3$ and middle edge $A_0, U_0$ with weight $u_{n_0}(s)$. For every admissible triple $(n_1, n_2, n_0)$ ($|n_1 - n_2| \le n_0 \le n_1 + n_2$, $n_1 + n_2 + n_0 \in 2\mathbb{Z}$), $\dim(V_{n_1}\otimes V_{n_2}\otimes V_{n_0})^{SU(2)} = 1$, and
   $$\psi_{(n_1, n_2, n_0)}(U) = \sqrt{d_{n_1} d_{n_2} d_{n_0}} \int_{SU(2)} \chi_{n_1}(h U_L) \chi_{n_2}(h U_R) \chi_{n_0}(h U_0)\, dh.$$
   In particular, for the lowest non-trivial junction $(n_1, n_2, n_0) = (1, 1, 2)$ (temporal weight $u_1(s)^6 u_2(s)$), exact $S^3$ quartic integration gives (in terms of plaquette holonomies $U_{p_1} = U_L U_0^{-1}$, $U_{p_2} = U_R U_0^{-1}$):
   $$\psi_{(1,1,2)}(U) = \frac{2}{\sqrt{3}}\,\chi_1(U_{p_1})\chi_1(U_{p_2}) - \frac{1}{\sqrt{3}}\,\chi_1(U_{p_1} U_{p_2}^{-1}),$$
   orthogonal in $L^2(dU)$ to the outer $6$-loop mode $\psi_{(1,1,0)}(U) = \chi_1(U_{p_1} U_{p_2}^{-1})$ (weight $u_1(s)^6$), with $\chi_1(U_{p_1})\chi_1(U_{p_2}) = \frac{1}{2}\psi_{(1,1,0)}(U) + \frac{\sqrt{3}}{2}\psi_{(1,1,2)}(U)$ and $|\psi_{(1,1,2)}(U)| \le 2\sqrt{3} = \psi_{(1,1,2)}(I)$.

### 0.4 Pre-Reading Derivation of the Conditional Operator Implication (Item 3)

**Proposition (Conditional spectral-ratio bound, including negative nonleading eigenvalues) [PROVED]:**
Assume $\sup_U \log[\nu_b(Q_U^2)/\nu_b(Q_U)^2] \le 1/16$, set $f_U = Q_U / \nu_b(Q_U)$, and let $\pi$ be an arbitrary symmetric probability measure on $SU(2)^E \times SU(2)^E$. Define $(K\phi)(A) = \int K(A,B)\phi(B)\,\nu_b(dB)$ on $L^2(\nu_b)$ with $K(A,B) = \int f_U(A) f_V(B)\, d\pi(U,V)$. Then $K$ is self-adjoint and Hilbert–Schmidt (indeed trace-class), and its real eigenvalues $\{\lambda_i\}_{i \ge 0}$ (with $\lambda_0 := \max_i \lambda_i$, allowing arbitrary negative nonleading eigenvalues) satisfy
$$\lambda_0 \ge 1, \qquad \sum_{i \ge 1} \lambda_i^2 \le (e^{1/16} - 1)^2 < \frac{1}{225}, \qquad 2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 \le 2(e^{1/16} - 1)^2 < \frac{2}{225}.$$

*Proof:* Write $f_U = \mathbf{1} + g_U$ with $\langle \mathbf{1}, g_U \rangle_{L^2(\nu_b)} = \nu_b(f_U) - 1 = 0$. By Pythagoras, $\|g_U\|_{L^2(\nu_b)}^2 = \nu_b(f_U^2) - 1 \le \eta^2 := e^{1/16} - 1$. For $x \in (0,1)$, $e^x = \sum_{k \ge 0} x^k/k! < \sum_{k \ge 0} x^k = (1-x)^{-1}$, so at $x = 1/16$, $\eta^2 = e^{1/16} - 1 < \frac{16}{15} - 1 = \frac{1}{15}$.
Let $\pi_1$ be the marginal of $\pi$, $h := \int g_U\, d\pi_1(U) \in \mathbf{1}^\perp$, and $(R\phi)(A) := \int g_U(A)\langle g_V, \phi\rangle\, d\pi(U,V)$ on $\mathbf{1}^\perp$. Direct expansion gives $\operatorname{Tr} K^2 = 1 + 2\|h\|^2 + \|R\|_{\mathrm{HS}}^2$ and $\lambda_0 \ge \langle \mathbf{1}, K\mathbf{1}\rangle = 1$.
- If $h = 0$, Cauchy–Schwarz gives $\|R\|_{\mathrm{HS}}^2 = \iint \langle g_U, g_{U'}\rangle \langle g_V, g_{V'}\rangle\, d\pi(U,V)d\pi(U',V') \le \eta^4$, so $\sum_{i \ge 1} \lambda_i^2 = \operatorname{Tr} K^2 - \lambda_0^2 \le \|R\|_{\mathrm{HS}}^2 \le \eta^4$.
- If $h \ne 0$, pick an orthonormal basis $\{e_a\}_{a \ge 1}$ of $L^2(\nu_b) \ominus \mathbb{R}\mathbf{1}$ (on the separable gauge-invariant subspace spanned by spin networks) with $e_1 = h/\|h\|$. Set $X_a(U) = \langle e_a, g_U\rangle$ and $m_a = \int X_a(U)^2\, d\pi_1(U)$, so $\sum_{a \ge 1} m_a = \int \|g_U\|^2\, d\pi_1(U) \le \eta^2$. Compressing $K$ to $\operatorname{span}\{\mathbf{1}, e_1\}$ yields the $2 \times 2$ matrix $K_2 = \bigl(\begin{smallmatrix} 1 & \|h\| \\ \|h\| & r \end{smallmatrix}\bigr)$ with $r = \langle e_1, R e_1\rangle = \mathbb{E}_\pi[X_1(U)X_1(V)]$. Its eigenvalues $\tilde\lambda_0 \ge \tilde\lambda_1$ satisfy $\lambda_0 \ge \tilde\lambda_0 \ge \langle \mathbf{1}, K_2\mathbf{1}\rangle = 1$, $\tilde\lambda_0^2 + \tilde\lambda_1^2 = 1 + 2\|h\|^2 + r^2$, and $\tilde\lambda_0 \tilde\lambda_1 = r - \|h\|^2 = \operatorname{Cov}_\pi(X_1(U), X_1(V))$. By Cauchy–Schwarz on centered $X_1$, $|r - \|h\|^2| \le \operatorname{Var}_{\pi_1}(X_1) = m_1 - \|h\|^2 \le m_1$, hence $|\tilde\lambda_1| \le m_1/\tilde\lambda_0 \le m_1$ and $\tilde\lambda_1^2 \le m_1^2$. Meanwhile, $\|R\|_{\mathrm{HS}}^2 - r^2 = \sum_{(a,b) \ne (1,1)} (\mathbb{E}_\pi[X_a(U)X_b(V)])^2 \le \sum_{(a,b) \ne (1,1)} m_a m_b = (\sum_{a \ge 1} m_a)^2 - m_1^2 \le \eta^4 - m_1^2$. Combining:
  $$\sum_{i \ge 1} \lambda_i^2 = \operatorname{Tr} K^2 - \lambda_0^2 \le \operatorname{Tr} K^2 - \tilde\lambda_0^2 = \bigl(\|R\|_{\mathrm{HS}}^2 - r^2\bigr) + \tilde\lambda_1^2 \le (\eta^4 - m_1^2) + m_1^2 = \eta^4.$$

Setting $S := \sum_{i \ge 1} (\lambda_i / \lambda_0)^2 \in [0, \eta^4]$ (since $\lambda_0 \ge 1$) and using $\operatorname{Tr} K^4 = \lambda_0^4 + \sum_{i \ge 1} \lambda_i^4 \ge \lambda_0^4$, we obtain, independently of the signs of $\{\lambda_i\}_{i \ge 1}$:
$$2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 = \log \frac{\lambda_0^4(1 + S)^2}{\lambda_0^4 + \sum_{i \ge 1} \lambda_i^4} \le 2\log(1 + S) \le 2S \le 2\eta^4 < \frac{2}{225}.\qquad\square$$

*(Subsequent sections added after reading the submission and checking its proofs and scripts.)*

---

## 1. Mathematical Review of the Two-Round Submission (Item 1)

### 1.1 Overview of What the Submission Claims

The concatenated return `~/ym4d-lead/committee/codex-X/return-slice.md` consists of Round 1 (`library/cmtex-slice.md`, lines 5–1074, OpenAI gpt-6.3-astra max) and Round 2 (`library/cmtex-slice-r2.md`, lines 1075–1390, Anthropic claude-fable-5-2 max). **Neither round claims a proof or a counterexample for the target inequality $(T)$:** both explicitly report $(T)$ **unresolved** (Round 1 lines 20, 1071, 1073; Round 2 lines 1091, 1302, 1384, 1390). Instead, the submission proves partial spatial-measure bounds on $(\mathbb{Z}/8\mathbb{Z})^3$ at $b = s = 17/20$ uniform in $U$, separate finite-degree/polynomial truncation bounds for $D(Q_U) := \log[\nu_b(Q_U^2)/\nu_b(Q_U)^2]$, general Haar strand-pairing lemmas, and exact conditional reductions isolating the unpaid remainder.

### 1.2 Normalization, Two-Copy Cancellation, and Small-Graph Verification

1. **Normalization and Bessel coefficients [PROVED and CHECKED by independent script `_out/rebuild_slice_checks.py`]:**
   - Round 1 (lines 36–41) and Round 2 (line 1104) derive $z(s) = \Phi(s) = 2 I_1(s)/s = I_0(s) - I_2(s)$ and $k_s = \sum_{n \ge 0} d_n r_n(s) \chi_n$ with $d_n = n+1$ and $r_n(s) = I_{n+1}(s)/I_1(s) \le (s/2)^n/(n+1)!$, matching Section 0.1 identically.
   - Using 25-term exact rational Taylor series with geometric remainder bounds (`_out/rebuild_slice_checks.py`), at $b = s = 17/20$:
     $$\Phi(17/20) \in [1.093072577717384, 1.093072577717386], \quad u = r_1(17/20) \in [0.206378470082411, 0.206378470082413],$$
     $$r_2(17/20) \in [0.028807199612179, 0.028807199612181], \quad r_3(17/20) \in [0.003033531643495, 0.003033531643497].$$
     Round 1's rational continued-fraction bounds $u_L = \frac{b}{4+b^2/6} \approx 0.206289817 < r_1(b) < V(b) = \frac{b}{4+b^2/(6+b^2/8)} \approx 0.206379254$ and $4 u^4 \approx 0.007256339 < a = 73/10000$, together with the exact variance identity $\operatorname{Var}_{k_b}(x) = 1 - 3u/b - u^2 \approx 0.229013327 < 0.48^2 = 0.2304$ (Round 1 line 892, proved via $\int_0^\pi (\sin^3\theta\, e^{b\cos\theta})'\, d\theta = 0$), are **PROVED**.

2. **Exact use of two copies on the same $A$ and cancellation of single-copy terms [PROVED]:**
   Every mechanism used in the submission to couple two copies to the same spatial field $A \sim \nu_b$ and cancel single-copy terms is exact:
   - *Mixed two-switch integration* (Round 1 lines 161, 209, 1033–1037; Round 2 line 1366): writing $\mathcal{Z}_P(\lambda,\mu) = \int \prod_{p \in P} e^{b x(A_p)}(1+\lambda h_p)(1+\mu h_p)\, dA$ (or $\mathcal{Z}(\lambda,\mu) = Z_0 \nu_b[(1+\lambda(Q_U-1))(1+\mu(Q_U-1))]$), the integrand is strictly positive on $[0,1]^2$, and $\int_0^1\int_0^1 \partial_\lambda\partial_\mu \log \mathcal{Z}(\lambda,\mu)\, d\lambda\, d\mu = \log\mathcal{Z}(1,1) - \log\mathcal{Z}(1,0) - \log\mathcal{Z}(0,1) + \log\mathcal{Z}(0,0) = D(\cdot)$ annihilates every connected term depending on only one switch or neither switch.
   - *Tilted-measure algebraic splitting* (Round 1 Eq. (5) line 221, Eq. (29)–(30) lines 1047–1057; Round 2 Section 2.2 line 1165): for any $M > 0$ and $R_M = Q_U/M$, setting $\eta_j(dA) = M^j \nu_b(dA)/\nu_b(M^j)$ yields $D(Q_U) = D(M) + \log\eta_2(R_M^2) - 2\log\eta_1(R_M)$ without discarding cross terms or conflating $\eta_1$ with $\eta_2$. Since $\rho := d\eta_1/d\eta_2$ satisfies $\eta_2(\rho) = 1$ and $\operatorname{Var}_{\eta_2}(\rho) = e^{D(M)} - 1 =: d_M^2$, Cauchy–Schwarz gives $\eta_1(R_M) = \eta_2(R_M \rho) \ge \eta_2(R_M)(1 - c_M d_M)$ for $c_M = \operatorname{sd}_{\eta_2}(R_M)/\eta_2(R_M)$, proving Eq. (30): $D(Q_U) \le D(M) + \log(1 + c_M^2) - 2\log(1 - c_M d_M)$ whenever $c_M d_M < 1$.
   - *Relative-gauge two-tilt identity* (Round 2 Identity I2, lines 1112–1125): gauge-invariance of $\nu_b$ under $A \mapsto A^g$ collapses the two vertex fields $(g, g')$ to $w = g^{-1}g'$, giving $e^{D_b(U)} = \int \prod_x dw_x\, e^{\Gamma_b(w;U)}$ with $\Gamma_b(w;U) = \log\nu_b(L_U L_{U^w}) - 2\log\nu_b(L_U)$.

3. **Independent small-graph calculations (junctions, single-vertex wedge, and winding) [PROVED and CHECKED in `_out/rebuild_slice_checks.py`]:**
   - *Single $4$-cycle denominator check:* At $b = s = 17/20$, exact class-angle quadrature and character series agree to $< 10^{-14}$ and confirm $\nu_b(Q_U) = 1.0014977306$ at $U_p = +I$, $0.9999999405$ at $U_p = i\sigma_3$, and $0.9985026265$ at $U_p = -I$, with $D(Q_U) = 1.202828\times 10^{-5}$ at $+I$ vs $1.208884\times 10^{-5}$ at $-I$ (demonstrating that even on one square with $b > 0$, $D(Q_U)$ is strictly larger at $U_p = -I$ than at $U_p = +I$ because the denominator $\nu_b(Q_U)^2$ shrinks!).
   - *Domino / $(1,3,3)$ theta junctions:* Our pre-reading spin-network mode $\psi_{(1,1,2)}$ in Section 0.3 yields $\frac{4}{3} u^6 r_2 (4 X_p X_q - Z_\gamma)(4 x_p x_q - z_\gamma)$ when label $2$ sits on the length-$1$ shared link (matching Round 1 lines 597–605 identically, value $12 u^6 r_2$ at $A=U=I$), and $\frac{4}{3} u^4 r_2^3 (4 X_p Z_c - X_q)(4 x_p z_c - x_q)$ when label $2$ sits on one length-$3$ path (matching Round 1 lines 46 and 908–911 identically, value $12 u^4 r_2^3$ at $A=U=I$). Checked against deterministic $S^3$ Gauss–Legendre/Chebyshev quadrature over 10 random $(U_1,U_2)$ pairs: max error $2.22 \times 10^{-16}$.
   - *Wedge of two squares meeting at one vertex ($|S| = 8$, no shared link):* Holding the shared vertex variable $g \in SU(2)$ fixed, the remaining vertex integrals factor into $W_{4,p}(g) W_{4,q}(g)$ where $W_{4,p}(g) = \sum_{n \ge 0} d_n r_n^4 \chi_n(A_p g U_p^{-1} g^{-1})$ has $g$-mean $q_p$. At $n_1 = n_2 = 1$, exact $S^3$ quartic integration gives $\mathbb{E}_g[\chi_1(A_p g U_p^{-1} g^{-1})\chi_1(A_q g U_q^{-1} g^{-1})] = \frac{1}{6}[\operatorname{tr} A_p \operatorname{tr} U_p \operatorname{tr} A_q \operatorname{tr} U_q + \operatorname{tr}(A_p A_q)\operatorname{tr}(U_p U_q) + \operatorname{tr}(A_p A_q^{-1})\operatorname{tr}(U_p U_q^{-1})]$ (matching Round 2 line 1270, quadrature error $3.89 \times 10^{-16}$). Notice that when $U_p \in \{\pm I\}$ is central, $W_{4,p}(g)$ is constant in $g$, so $\psi_S = \log(1 + \operatorname{Cov}_g(W_{4,p},W_{4,q})/(q_p q_q)) = 0$; whereas at non-central $A_p = U_p = A_q = U_q = i\sigma_1$, $q_p = 1 + O(r_2^4)$ while $\psi_S = 1.755131\times 10^{-5} \approx \frac{16}{3} u^8 > 0$, proving Round 1's remark (lines 859–867, 1069) that link-disjoint cycles sharing a vertex are **not** independent for general non-abelian $U$.

### 1.3 Formal Expansion vs. Convergent Bounds, Uniformity, Denominators, and Positivity

1. **Formal expansion vs. bounds at $b = s = 17/20$ [PROVED]:**
   - Because non-backtracking walks on $(\mathbb{Z}/8\mathbb{Z})^3$ grow at rate $\approx 4.68^L$ while single-copy fundamental cycles decay as $u^L \approx 0.2064^L$ ($4.68 u \approx 0.97$; naive upper bound $5 u \approx 1.0319 > 1$), $\log Q_U(A)$ admits no summable pointwise majorant at $s = 17/20$ (Round 2 Obstruction O1, line 1182).
   - Round 1 **never** assumes convergence of an infinite cluster series for $\log Q_U$:
     - For spatial integrals ($\nu_b(P^j)$ and chord-augmented spatial expectations), convergence of the Kotecký–Preiss polymer cluster expansion is **proved** via the selected-link graph $G$ (Eqs. (1)–(3), (12), (24)), where each spatial face step costs $v \le 0.24$ against non-backtracking branching $3$ ($3 v = 0.72 < 1$, squared $9 v^2 = 0.5184 < 1$).
     - The partial temporal approximants $M_7$ and $M_{\mathrm{w}}$ are defined by **finite** Möbius sums $\psi_S = \sum_{T \subseteq S} (-1)^{|S|-|T|} \log Q[T]$ over subsets $|S| \le 7$ (and winding $|S| \le 12$), where each $Q[T] > 0$ is an exact positive finite integral (lines 660–678, 799–805).
     - Round 2's Theorem E (lines 1282–1292) introduces the Poisson-convolved kernel $k^{(z)}(g) = \sum_{n \ge 0} z^n d_n r_n(s) \chi_n(g)$ for $z \in [0,1]$, where $\log(Q_z/P_z)$ converges absolutely for small $|z|$ and extends analytically to $z = 1$ *conditional* on finiteness of the open cumulant majorant $M_E$.

2. **Positivity and extremal-field representations [PROVED]:**
   - *Poisson kernel positivity for $k^{(z)}$ (Round 2 line 1282):* From $\sum_{n \ge 0} z^n \chi_n(\theta) = \frac{1}{\sin\theta}\operatorname{Im}\frac{e^{i\theta}}{1 - z e^{i\theta}} = \frac{1}{1 - 2z\cos\theta + z^2}$ ($|z| < 1$), applying $\frac{d}{dz}(z\,\cdot)$ gives $\sum_{n \ge 0} (n+1) z^n \chi_n(\theta) = \frac{1 - z^2}{(1 - 2z\cos\theta + z^2)^2} > 0$ for $z \in [0,1)$. Convolving this positive class kernel with $k_s > 0$ yields $k^{(z)} > 0$ on $[0,1)$ (and $k^{(1)} = k_s > 0$ by uniform convergence).
   - *Diagonal / $b=0$ extremal field $U = I$ (Round 1 line 461; Round 2 line 1147):* Writing $x(A_e g_y A_e^{-1} g_x^{-1}) = \langle \sigma_x, R_{A_e} \sigma_y \rangle_{\mathbb{R}^4}$ with $R_{A_e} \in SO(4)$, expanding $\exp(s \langle \sigma_x, R_{A_e}\sigma_y\rangle)$ in Taylor series (nonnegative coefficients) and integrating $\prod_x d\sigma_x$ by Gaussian/radial Wick pairings expresses $Q_A(A)$ as a positive linear combination of products of $\operatorname{Tr}_{\mathbb{R}^4}(R_{\mathrm{loop}}) \le 4 = \operatorname{Tr}_{\mathbb{R}^4}(I_4)$. Thus $Q_A(A) \le Q_1(1)$ for all $A$, and similarly $\nu_0(Q_U^2) \le \nu_0(Q_1^2)$ at $b = 0$. (At $b > 0$, neither round assumes $U = I$ maximizes $D(Q_U)$; as our single-square check above showed, $U_p = -I$ exceeds $U_p = +I$ on a single square at $b = s = 17/20$!)

3. **Uniformity in $U$, multiplicities, shared links, signs, finite-volume geometry, tails, and denominators [PROVED, with one combinatorial wording defect in Round 2 (P2) isolated below]:**
   - *Uniformity in $U$:* Every proved partial bound in Round 1 holds uniformly over all $U \in SU(2)^E$: $|\chi_n(U_p)| \le n+1$ gives $h_p \preceq e^{ax}-1$; unitarity of fixed background/unselected transports bounds every row/column trace circuit by $2$ in Eq. (1) and Lemma POLY; the $S^3$ quadratic form $v^T\operatorname{diag}(3,-1,-1,-1)w$ gives $|4x_p x_q - z_\gamma| \le 3$ (line 607); orthogonal invariance on $S^3$ gives the unconditional lower bound $\log Q_U(A) > -18$ (line 420); and spin-network projection Cauchy–Schwarz gives $\sum_{\mathbf{n}} |T_{\mathbf{n}}(A,U)| \le \sqrt{Q_A(A)Q_U(U)} \le Q_1(1) < e^{82}$ (lines 461, 449).
   - *Shared links and signs:* Properly handled throughout. In particular, Eq. (22) $M_7 = P \prod_{\text{skew }\gamma} q_\gamma \prod_{p \sim q} \frac{Q[\theta_{pq}]}{q_p q_q}$ accounts for the exact 1-to-1 bijection between the $9,216 = 1536\binom{4}{2}$ unordered pairs of link-sharing squares $p \sim q$ and the $9,216$ domino $6$-cycles ($3,072$ planar $2\times 1$ + $6,144$ bent cube $2$-face boundaries), cancelling $\log q_{\gamma_{pq}}$ without omission or double-counting, while retaining the quadratic overlap $-a_0^2 x_p x_q X_p X_q$ and the denominator cross-term $W_{\mathrm{den}} = -\sum_{c=pq} h_c(A'_p + A'_q) Z_c$ (line 725). For winding supports $|S| \le 12$, our exhaustive case check confirms Round 1's list (simple $8, 10, 12$-cycles plus $(1,3,7)$, $(2,4,6)$, $(2,2,8)$ thetas and square-line vertex wedges, lines 808–825) is complete, and the 8 coordinate-cut $\mathbb{Z}_2$ center involutions preserve $\nu_b$ and $M_7$ while separating the odd winding pieces $O_1, O_2, O_3$ cleanly (lines 827–880).
   - *Finite-volume period-$8$ effects:* Explicitly respected. The small-area binary $2$-cycle proof for $C_4^0 = 0, C_6^0 = 2, C_8^0 = 1, C_{10}^0 \le 30$ (lines 103–106) proves every axis has an empty cut when area $\le 10$ because a non-trivial binary cycle on a transverse $(\mathbb{Z}/8\mathbb{Z})^2$ slice costs at least $4$ edges ($4 \times 8 = 32 > 10$ if every slice were non-empty!), allowing lifting to $\mathbb{Z}^3$; and `HalfWalks.lean` enumerates directly on $(\mathbb{Z}/8\mathbb{Z})^3$.
   - *Denominators:* Carefully tracked everywhere: local switched face normalizer $m_p \ge \frac{1-2\delta}{1-\delta} > 0.996$ (line 182); $D_{pq} = (q_p q_q)^{-1}$ expansion in $M_7$ (lines 772–785); $\nu_b(Q_U) \ge e^{-18}$ in the high-degree harmonic tail Eq. (15) (line 484); and the tilted-measure ratio $\eta_1(R_M)/\eta_2(R_M) \ge 1 - c_M d_M$ in Eq. (30) (line 1053).
   - **Line-numbered combinatorial defect in Round 2's statement of `(P2)` (`return-slice.md` lines 1218–1222) [PROVED]:**
     - Round 2's Lemma POLY inequality `(P1)` (line 1214) is **PROVED** and exact.
     - However, in the "Counting form" `(P2)` (lines 1218–1222), Round 2 asserts an exact equality:
       $$\sum_{M \in \mathfrak{M}} 4^{F_{\mathrm{row}}(M)} = \prod_\beta (n_\beta!)^{k_\beta/2} \sum_{\text{multisets}} \prod_l \frac{(4/p_l)^{h_l}}{h_l!}$$
       while defining a "row walk" on line 1221 simply as *"a cyclic sequence of row-segment types $(\mathrm{block}, j)$, each type used $n_\beta$ times in all, consecutive segments meeting at a common node and not at one $(\mathrm{block}, \mathrm{visit})$."*
     - **Counter-checks to the wording on line 1221:**
       1. *Missing dihedral reversal equivalence:* Take four $2$-gon blocks $e_1=(1,2), e_2=(2,3), e_3=(3,4), e_4=(4,1)$ around a $4$-cycle with $n_1=n_2=n_3=n_4=1$. There is a unique admissible pairing $|\mathfrak{M}| = 1$ with $F_{\mathrm{row}}(M) = 1$, so the LHS of `(P2)` is **$4$**. Yet $(e_1,e_2,e_3,e_4)$ and $(e_4,e_3,e_2,e_1)$ are **two** distinct cyclic sequences (modulo rotations), which would give $4 + 4 = \mathbf{8} \ne 4$ unless one mods out by walk reversal! (By contrast, Round 1 line 74 explicitly specified *"a multiset of **unoriented** cyclic non-backtracking walks in $G$"*, which gives $4$.)
       2. *Missing segment-end orientation when segments share both endpoints:* Take two $2$-gon blocks $\beta=1, 2$ both having visits $(1,+)$ and $(1,-)$ at the same node $1$ (allowed by line 1206: *"repeats allowed"*, and occurring when a lattice loop chord returns to the same selected link, cf. line 1335), with $n_1 = n_2 = 1$. All $4$ corners at node $1$ belong to $4$ distinct $(\mathrm{block}, \mathrm{visit})$ pairs, so **all $3$** perfect matchings at node $1$ are admissible: one gives two $1$-cycles ($4^2 = 16$) and **two distinct matchings** (`visit 1` paired with `visit 1` vs `visit 1` paired with `visit 2`) give $2$-cycles of segment types $(s_1, s_2)$ ($4 + 4 = 8$), making the LHS **$16 + 4 + 4 = 24$**. Recording only unordered segment types $(\mathrm{block}, j)$ sees only one $2$-cycle $(s_1, s_2)$ ($16 + 4 = 20 \ne 24$).
     - **Repair and scope of this defect:** Recording each row segment with its traversal direction $\varepsilon \in \{+,-\}$ (whether entered at visit $2j$ or $2j+1$) and defining an unlabelled row walk as an **unoriented dihedral class** (where reversing the cyclic order flips every $\varepsilon \mapsto -\varepsilon$) makes `(P2)` an exact identity in full generality. On Round 1's simple graph $G$ ($k_\beta = 2$), every face has distinct endpoint nodes and no two faces share both endpoint nodes, so unoriented walks in $G$ already uniquely determine segment traversal directions. Hence **Round 1's Eq. (1) and Round 2's rebuild of $D(P) \le B_{\mathrm{sq}}$ in Section 8 are unaffected**, as are `(P1)`, Proposition JOINT (which uses `sum_N 4^{F_row(M,N)}` directly from `(P1)`), and Theorem E.

---

## 2. Independent Constant Rebuild, Kernel Replay, Quantification of Uncontrolled Terms, and Obstruction Assessment (Item 2)

### 2.1 Independent Rebuild of Walk Tables and Load-Bearing Constants

Using a sparse state-dictionary transition propagator on the $3,072$ directed arcs of the selected-link graph $G$ (`_out/rebuild_slice_checks.py`, log `_out/rebuild_slice_checks.log` — an implementation distinct from both Round 1's meet-in-the-middle list concatenator in `HalfWalks.lean` and Round 2's recursive DFS in `recheck2.py`/`recheck3.py`):

1. **Cyclic and open-path counts on $(\mathbb{Z}/8\mathbb{Z})^3$ [CHECKED by Gemini 4 Carbon (High), `_out/rebuild_slice_checks.py`]:**
   - *Cyclic non-backtracking words through a prescribed initial directed arc* (`return-slice.md:559`): unmarked $(C_4, C_6, C_8, C_{10}) = (1, 2, 25, 130)$; zero-mark $(C_4^0, C_6^0, C_8^0, C_{10}^0) = (0, 2, 1, 10)$.
   - *Squared row norms of $B^j$* (`return-slice.md:111, 576`, cf. `return-slice.md:1370`): exact base values $(113, 499, 2497)$ vs. Round 1 upper bounds $(145, 755, 4265)$ at $j = 4, 5, 6$; exact parity-lift values $(89, 295, 1009)$ vs. Round 1 upper bounds $(97, 347, 1289)$ at $j = 4, 5, 6$.
   - *All 24 open-path entries of `HalfWalks.lean`* (`return-slice.md:560-562`, which Round 2 left unchecked at `return-slice.md:1200`):
     - Flat $(2,4,6,8)$: unmarked $(2, 0, 22, 104)$, required-mark $(1, 0, 5, 14)$.
     - Bent $(2,4,6,8)$: unmarked $(1, 3, 15, 106)$, required-mark $(1, 1, 2, 19)$.
     - Skew $(3,5,7,9)$: unmarked $(2, 6, 36, 272)$, required-mark $(2, 0, 6, 38)$.
   - *Parity-lift length-$5$ vertex-kernel squared row norm* (`return-slice.md:578`): exact value $508 < 520$.

2. **Load-bearing constants by exact rational arithmetic [PROVED and CHECKED by Gemini 4 Carbon (High), `_out/rebuild_slice_checks.py` and `_out/CarbonCheck.lean`]:**
   - *Single-square spatial log-excess bound $D(P)$:*
     - Submission constant (`return-slice.md:894, 1167, 1362`):
       $$B_{\mathrm{sq}} = 1536\left(\frac{73}{10000}\right)^2\left[\frac{234}{1000} + \frac{24}{10000}\left(\frac{16}{9}\cdot\frac{15}{4} + \frac{51}{100}\right)\right] = \frac{502039761}{24414062500} \approx 0.020563548611 < 0.020564.$$
     - Independent tighter rational derivation (`_out/rebuild_slice_checks.py` Section 4): replacing $a = 73/10000$ in the local variance numerator by the exact 25-term Bessel enclosure $4 r_1(17/20)^4 \le a_{\mathrm{tight}}$, using $9 r_2(17/20)^4/(99/100)$ for the $n \ge 2$ square tail, using the exact squared row norms $(2497, 1009)$ in $B_*(6/25)$, and using $e > \sum_{k=0}^7 1/k! > 2718/1000$ in $10/e$ yields
       $$0 \le D(P) \le 0.020022377101 < \frac{201}{10000} < B_{\mathrm{sq}}.$$
   - *Round 1 partial-exponent bounds* (`return-slice.md:887-950`, `Fine.lean`): independent exact `Fraction` evaluation gives $C_H = 0.0135022302 < 0.0136$, $\mathrm{core} = 0.0462166778 < 0.0463$, $\|\log M_7 - \log P - H' - G'\|_\infty \le \mathrm{tot} = 0.0051435032 < 0.0052$, hence
     $$D(M_7) \le q_7 = 0.0485327305 < 0.0486, \qquad D(M_{\mathrm{w}}) \le q_{\mathrm{w}} = 0.0502312705 < 0.0503.$$
   - *Round 2 `(REM-P)` residual budget* (`return-slice.md:1167-1170`, `Budget.lean`): with $D(P) \le B_{\mathrm{sq}} < 0.020564$ ($d_P < 0.14416$), $c_P \le 0.105$ (equivalently $\Xi(Q_U, P_U) \le 0.01096$) implies $D(Q_U) \le B_{\mathrm{sq}} + \log(1 + c_P^2) - 2\log(1 - c_P d_P) < 1/16$.

### 2.2 Lean 4.36.0 Kernel Replay and Zero-Axiom Plain-`decide` Verification

All 14 Lean files of the submission (13 in `LANE/ym4d-cmtex-slice/`, which Round 2 could not replay at `return-slice.md:1102`, plus `LANE/ym4d-cmtex-slice2/Budget.lean`) and our independent cleared-denominator plain-`decide` file `_out/CarbonCheck.lean` were executed sequentially in `"/Volumes/SANDISK SSD/lean-replay/r2449"` using Lean 4.36.0 (`commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) with `~/.elan/bin/lean -j1 -M 4000 <file>`. Before every single Lean invocation, `memory_pressure` reported `System-wide memory free percentage: 75%` ($\ge 40\%$). No file uses `native_decide` or `sorry`: `_out/CarbonCheck.lean` uses plain `by decide` (zero axioms on all 7 theorems), while the 14 submission files use `by decide +kernel` (`import Init` only).

1. **Verbatim `#print axioms` output for `_out/CarbonCheck.lean` [CHECKED by Gemini 4 Carbon (High), Lean 4.36.0 kernel]:**

```text
'CarbonSliceCheck.bsq_exact_cleared' does not depend on any axioms
'CarbonSliceCheck.bsq_lt_bhi' does not depend on any axioms
'CarbonSliceCheck.remp_d_ok' does not depend on any axioms
'CarbonSliceCheck.remp_budget_ok' does not depend on any axioms
'CarbonSliceCheck.remp_xi_ok' does not depend on any axioms
'CarbonSliceCheck.bstar_bound_cleared' does not depend on any axioms
'CarbonSliceCheck.spectral_ratio_constant_cleared' does not depend on any axioms
```

2. **Verbatim `#print axioms` output for all 14 replayed submission files (57 theorems) [CHECKED by Gemini 4 Carbon (High), Lean 4.36.0 kernel]:**

```text
[Budget.lean]
'SliceR2.Bsq_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SliceR2.Bsq_lt' depends on axioms: [propext, Classical.choice, Quot.sound]
'SliceR2.d_ok' depends on axioms: [propext, Classical.choice, Quot.sound]
'SliceR2.budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'SliceR2.xi_ok' depends on axioms: [propext, Classical.choice, Quot.sound]
[Prices.lean]
'walkPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'treePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'facePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
[Response.lean]
'squareTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'derivativePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'fullSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
[Ears.lean]
'singleLabels' depends on axioms: [propext, Classical.choice, Quot.sound]
'earAndCyclePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'logPerturbation' depends on axioms: [propext, Classical.choice, Quot.sound]
[Finite.lean]
'edgeReduction' depends on axioms: [propext, Classical.choice, Quot.sound]
'closingTest' depends on axioms: [propext, Classical.choice, Quot.sound]
[Chords.lean]
'atRadius' depends on axioms: [propext, Classical.choice, Quot.sound]
'chordMoments' depends on axioms: [propext, Classical.choice, Quot.sound]
'price6' depends on axioms: [propext, Classical.choice, Quot.sound]
[Wind.lean]
'windInputs' depends on axioms: [propext, Classical.choice, Quot.sound]
'windMain' depends on axioms: [propext, Classical.choice, Quot.sound]
'windError' depends on axioms: [propext, Classical.choice, Quot.sound]
'windSum' depends on axioms: [propext, Classical.choice, Quot.sound]
[Decorations.lean]
'baseComparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'augmentedPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'squareAndSix' depends on axioms: [propext, Classical.choice, Quot.sound]
[Refinement.lean]
'tightenedRoots' depends on axioms: [propext, Classical.choice, Quot.sound]
'tightenedDerivative' depends on axioms: [propext, Classical.choice, Quot.sound]
'sharper' depends on axioms: [propext, Classical.choice, Quot.sound]
[Overlap.lean]
'overlapPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'augmentedOverlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'cumulantPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'variancePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'completePrice' depends on axioms: [propext, Classical.choice, Quot.sound]
[Seven.lean]
'treeBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'pairBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'pairExponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'seven' depends on axioms: [propext, Classical.choice, Quot.sound]
'residualPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
[Fine.lean]
'refinedChord' depends on axioms: [propext, Classical.choice, Quot.sound]
'refinedBase' depends on axioms: [propext, Classical.choice, Quot.sound]
'refinedVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'refinedFull' depends on axioms: [propext, Classical.choice, Quot.sound]
[HarmonicTail.lean]
'spin6' does not depend on any axioms
'spin4' does not depend on any axioms
'spin1' does not depend on any axioms
'expBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'haarPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
[HalfWalks.lean]
'four' depends on axioms: [propext]
'six' depends on axioms: [propext]
'eight' depends on axioms: [propext]
'ten' depends on axioms: [propext]
'valuesEight' depends on axioms: [propext]
'valuesTen' depends on axioms: [propext]
'flatPath' depends on axioms: [propext]
'bentPath' depends on axioms: [propext]
'skewPath' depends on axioms: [propext]
```

### 2.3 Complete Classification and Quantification of the First Uncontrolled Class of Terms

Beyond $M_{\mathrm{w}}$ (which controls all temporal supports $|S| \le 7$ and all winding supports $|S| \le 12$), the first uncontrolled class in $L_M = \log(Q_U/M_{\mathrm{w}})$ (`return-slice.md:1041-1044`) consists of **contractible connected leafless $8$-link supports ($|S| = 8$)** on $(\mathbb{Z}/8\mathbb{Z})^3$ (together with $|S| \ge 8$ multi-square log cumulants in Round 2's $M_E$, which starts already at $|S| = 6$ hexagons once $P$ alone is used as baseline).

**Proposition (Classification of contractible connected leafless $8$-link supports on $(\mathbb{Z}/8\mathbb{Z})^3$) [PROVED, and CHECKED by exhaustive enumeration in `_out/rebuild_slice_checks.py`]:**
Because $(\mathbb{Z}/8\mathbb{Z})^3$ is simple, bipartite, of girth $4$, and any two distinct vertices share at most $2$ common neighbors, no subgraph on $\le 6$ vertices has $8$ edges. Consequently every connected leafless contractible subgraph $S \subset E$ with $|S| = 8$ has $|V(S)| \in \{7, 8\}$ (cyclomatic number $\beta_1 \in \{1, 2\}$) and belongs to one of **three disjoint classes**, totaling **$133,632$** supports:

| Class | Topology | Exact Count on $(\mathbb{Z}/8\mathbb{Z})^3$ | Leading $|\psi_S|$ per Support | 1-Copy Sup-Norm Sum | 2-Copy Haar $L^2$ Scale |
|---|---|---:|---:|---:|---:|
| **8A** | Simple contractible $8$-cycles ($\beta_1=1$, $|V|=8$), incl. $1,536$ planar $2\times 2$ outer perimeters | $105,984$ ($207$/site) | $4 u^8 \approx 1.316\times 10^{-5}$ | $1.39513$ ($0.02022$ for planar $2\times 2$ alone) | $105984\cdot 4 u^{16} \approx 4.59\times 10^{-6}$ |
| **8B** | Two squares sharing $1$ vertex and $0$ edges ($\beta_1=2$, $|V|=7$) | $15,360$ ($30$/site) | $0$ at central $U$; up to $\frac{16}{3} u^8 \approx 1.755\times 10^{-5}$ | $0$ at $U=I$; worst-case $\approx 0.26959$ | $O(15360\cdot u^{16}) \lesssim 10^{-6}$ |
| **8C** | $(2,2,4)$ contractible theta graphs: one square + disjoint $4$-path between opposite corners ($\beta_1=2$, $|V|=7$) | $12,288$ ($24$/site) | $16 u^{10} \approx 2.24\times 10^{-6}$ (overlap) + $24 u^6 r_2^2 \approx 1.54\times 10^{-6}$ (junctions) | $\approx 0.04647$ | $O(10^{-8})$ |

*Diagnostic significance:* Class **8A** immediately quantifies why Round 1's sup-norm perturbation step Eq. (16) (`2 delta sqrt(m-1) + 2 delta^2`, which requires $\|\Delta \log\|_\infty \lesssim 0.025$ to fit the remaining budget $0.0122$) cannot absorb $|S| = 8$ directly: the $105,984$ contractible $8$-cycles already sum to **$1.3951$** in 1-copy sup norm, even though their 2-copy $L^2$ diagonal contribution is $4.59 \times 10^{-6}$ (and their spatial correlation with squares/hexagons under $\nu_b$ is $O(10^{-4})$).

### 2.4 Assessment of Proposed Obstructions (Kept Separate from Any Action Decision)

Round 2 Section 2.4 (`return-slice.md:1180-1186`, labeled `ARGUED sketches, unchecked`) lists four method-specific obstruction sketches `O1`–`O4`. Assessing their mathematical content strictly within their demonstrated scope, separate from any decision to pursue or abandon a proof strategy:

1. **`O1` (Pointwise sup-norm expansion of $\log Q_U(A)$ fails at $s = 17/20$) — VALID FOR POINTWISE SUP-NORM METHODS [PROVED at $|S|=8$, ARGUED asymptotically]:** At $|S| = 8$, Class 8A already has 1-copy sup-norm sum $1.3951 > 1$, and non-backtracking loop counts grow by $\approx 4.68$ per step against $u \approx 0.2064$ ($4.68 u \approx 0.966$), leaving no room for an $A$-uniform cluster majorant of $\log Q_U(A)$. Scope: rules out uniform-$L^\infty(dA)$ majorization of $\log Q_U$; says nothing against $L^2(\nu_b)$ / two-copy pairing bounds or against $(T)$ itself.
2. **`O2` (Global Hölder transfer $\nu_b \to dA$ on the full remainder fails) — VALID FOR GLOBAL DENSITY HÖLDER [ARGUED, verified scaling]:** In Eq. (14), $\|d\nu_b/dA\|_{L^2(dA)} \approx \exp(\frac{1}{2}\cdot 1536 b^2 / 4)$ has log-scale $O(10^2)$ (Round 1 bounds $\log\|W\|_2 < 206$), which only works in Eq. (15) once temporal degree $k \ge 512$ supplies $2^{-256} \approx e^{-177.4}$. For low-degree supports ($k = 8, 10, \dots$), global density Hölder blows up exponentially. Scope: rules out unlocalized global density Cauchy–Schwarz/Hölder on low-degree remainders only.
3. **`O3` (Link-wise tensorized Poincaré on $S^3$ loses factor $4$ on squares) — VALID FOR UNPROJECTED LINK-TENSORIZED POINCARÉ [PROVED]:** On unit $S^3$, $\lambda_1(-\Delta_{S^3}) = 3$. For $F(A) = \chi_1(A_p) = 2\cos\theta(A_p)$ on one square $p$, $\operatorname{Var}_{dA}(F) = 1$, whereas each of the $4$ edges of $p$ has $\mathbb{E}|\nabla_{A_e} F|_{S^3}^2 = 4 \mathbb{E}[\sin^2\theta] = 4 \cdot \frac{3}{4} = 3$, so the link-summed Dirichlet bound $\frac{1}{3}\sum_{e \in p} \mathbb{E}|\nabla_{A_e} F|^2 = \frac{12}{3} = 4$ overestimates $\operatorname{Var}_{dA}(F) = 1$ by an exact factor of **$4$**, turning $\approx 0.0202$ into $\approx 0.081 > 1/16 = 0.0625$. Scope: rules out link-wise tensorized $S^3$ Poincaré/LSI applied to the leading square sector $P$; does not rule out applying variance bounds after factoring out $P$ if $L^2(\nu_b)$ gradient control of $\log(Q_U/P_U)$ were available (which hits `O1` if done in sup norm).
4. **`O4` (Single parity selection leaves $k=0$ loops unintegrated and turns $k \ge 4$ loops into polygons) — VALID FOR A SINGLE UNMODIFIED ROUND-1 SELECTION, OVERSTATED FOR $2\times 2$ AVERAGING [PROVED]:** In a fixed parity selection $C$, $384$ of the $1,536$ planar $2\times 2$ perimeters have $k = 0$ selected links (`_out/rebuild_slice_checks.py` and `polygons.py`), while $k \ge 4$ loops are handled by Round 2's Lemma POLY `(P1)`. Note, however, that any given planar $2\times 2$ perimeter has all $4$ corners in the same $(\mathbb{Z}_2)^3$ parity class, which lies in $C$ in **only $1$ of the $4$ parity selections** (and has $k > 0$ selected links in the other $3$ selections!). Still, straight winding $8$-lines along axis $i$ have transverse coordinates fixed, so $32$ of the $64$ lines per axis have $x_j \equiv x_k \pmod 2$ ($k = 0$ in two selections and $k = 8$ in two selections), and larger all-unselected subgraphs exist in each fixed selection. Scope: characterizes the technical boundary of fixed-selection conditioning alone.

*(No action or route-closing decision is inferred from `O1`–`O4`.)*

### 2.5 Line-Numbered First Failures and Surviving Narrower Results

- **Target inequality $(T)$:** Neither proved nor refuted.
  - *Round 1 first unproved step:* `return-slice.md:1047-1049` (Eq. `(29)`), bounding the joint residual $D(Q_U) - D(M_{\mathrm{w}}) = \log\eta_2(e^{2 L_M}) - 2\log\eta_1(e^{L_M}) \le 0.0122$ (or establishing $c_{M_{\mathrm{w}}} \le 1/40$ in Eq. `(30)`, `return-slice.md:1054, 1063`).
  - *Round 2 first unproved step:* `return-slice.md:1169` (`(REM-P)`, $\sup_U \Xi(Q_U, P_U) \le 0.01096$), further reduced by Theorem E to `return-slice.md:1288` (`(E-b)`, $M_E \le 0.01096$).
- **Line-numbered mathematical failure within claims labeled `PROVED`:**
  - *Round 1 (`return-slice.md:5-1074`):* **None found.** Every `PROVED` statement in Round 1 holds as written.
  - *Round 2 (`return-slice.md:1075-1390`):* **`return-slice.md:1218-1222` (Counting form `(P2)` of Lemma POLY)** fails as an exact equality under line `1221`'s definition of a row walk as an oriented cyclic sequence of undirected segment types `(block, j)` (off by factor $2$ on a simple $4$-cycle due to missing dihedral walk-reversal equivalence, and undercounting parallel/self-returning $2$-gons at $1$ node as $20$ instead of $24$ due to missing segment-end orientation).
- **Surviving narrower results (all `PROVED` and kernel-replayed):**
  1. Uniform spatial single-square product bound $0 \le D(P) \le B_{\mathrm{sq}} = \frac{502039761}{24414062500} < 0.020564$ (and tightened to $< 0.0201$ here) on $(\mathbb{Z}/8\mathbb{Z})^3$ at $b = s = 17/20$.
  2. Uniform partial-exponent spatial bounds $D(P e^{H_6}) < 0.0424$, $D(M_*) < 0.0473$, $D(M_\#) < 0.055$, $D(M_7) < 0.0486$ (all temporal supports $|S| \le 7$), and $D(M_{\mathrm{w}}) < 0.0503$ (adding all winding supports $|S| \le 12$) on $(\mathbb{Z}/8\mathbb{Z})^3$ at $b = s = 17/20$.
  3. Uniform high-degree harmonic tail truncation $|D(Q_U) - D(Q_U^{<512})| < 4/99999$ (Eq. `(15)`) and rational polynomial truncation $|D(Q_U) - \widehat{D}(U)| < 1/10000$ (Eq. `(17)`).
  4. Round 2's Identity `I2` (`1114-1125`), variance/differential identities `(V)`, `(V')`, `(DB)` (`1159-1177`), Lemma POLY inequality `(P1)` (`1214`) (plus `(P2)` once repaired to dihedral classes of directed row segments), closed-walk selected-link alternation (`1235`), Lemma LOOP (`1260`), Proposition JOINT (`1274`), `(REM-P)` (`1169`), and Theorem E (`1286-1290`).

---

## 3. Conditional Operator Implication and Finite Wilson Partition-Function Scope (Item 3)

### 3.1 Conditional Proof of $2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 \le 2/225$ (Including Negative Nonleading Eigenvalues)

In Section 0.4 above (derived prior to reading the submission), we proved **PROVED** via a $2\times 2$ Schur-subspace compression on $\operatorname{span}\{\mathbf{1}, h/\|h\|\}$ and Parseval/covariance cancellation that $\sup_U \log[\nu_b(Q_U^2)/\nu_b(Q_U)^2] \le 1/16$ implies, for every symmetric Borel probability $\pi$ on $SU(2)^E \times SU(2)^E$ and $K(A,B) = \int f_U(A) f_V(B)\, d\pi(U,V)$ on $L^2(\nu_b)$:
$$\lambda_0 := \max_i \lambda_i \ge 1, \qquad \sum_{i \ge 1} \lambda_i^2 \le (e^{1/16} - 1)^2, \qquad 0 \le 2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 \le 2\log\bigl(1 + (e^{1/16}-1)^2\bigr) \le 2(e^{1/16}-1)^2 < \frac{2}{225}.$$

**Second (nuclear-norm) proof [PROVED, cross-checking `ym4d-cmtex-slice2/prompt.txt:19` and `library/cmtex-slab-check.md:139-149`]:**
- Because $(U,A) \mapsto f_U(A) > 0$ is continuous on compact $SU(2)^E \times SU(2)^E$ with $\|f_U\|_{L^2(\nu_b)} \le e^{1/32}$, each rank-one operator $|f_U\rangle\langle f_V|$ has nuclear (trace) norm $\|f_U\|_{L^2}\|f_V\|_{L^2} \le e^{1/16}$, so the Bochner/weak integral $K = \int |f_U\rangle\langle f_V|\, d\pi(U,V)$ converges in trace class with $\|K\|_1 = \sum_{i \ge 0} |\lambda_i| \le e^{1/16}$.
- Symmetry $\pi(dU,dV) = \pi(dV,dU)$ and real-valuedness of $f_U$ make $K$ self-adjoint on real $L^2(\nu_b)$, so all eigenvalues $\{\lambda_i\}_{i \ge 0}$ (listed with multiplicity) are real.
- Since $\langle \mathbf{1}, f_U\rangle_{L^2(\nu_b)} = \nu_b(f_U) = 1$, $\langle \mathbf{1}, K\mathbf{1}\rangle = \iint 1\, d\pi = 1$, so the largest eigenvalue satisfies $\lambda_0 \ge 1 > 0$.
- Subtracting $|\lambda_0| = \lambda_0 \ge 1$ from $\sum_{i \ge 0} |\lambda_i| = \|K\|_1 \le e^{1/16}$ gives
  $$\sum_{i \ge 1} |\lambda_i| \le e^{1/16} - 1 < \frac{1}{15} \implies \sum_{i \ge 1} \lambda_i^2 \le \Bigl(\sum_{i \ge 1} |\lambda_i|\Bigr)^2 \le (e^{1/16} - 1)^2 < \frac{1}{225}$$
  (verified with zero axioms in `CarbonCheck.lean`: `spectral_ratio_constant_cleared` proves $2(e^{1/16}-1)^2 < 2(645/10000)^2 < 2/225$).
- **Negative nonleading eigenvalues and multiplicities:** Negative nonleading eigenvalues genuinely occur (e.g. $\pi = \frac{1}{2}(\delta_{(U_1,U_2)} + \delta_{(U_2,U_1)})$ gives $\lambda_1 = -\|\frac{1}{2}(f_{U_1}-f_{U_2})\|_{L^2}^2 < 0$). Both proofs bound $\sum_{i \ge 1} \lambda_i^2$ directly without assuming $K \ge 0$ or simplicity of $\lambda_i$ (note $\lambda_0 \ge 1 > 1/15 > \sum_{i \ge 1} |\lambda_i|$ automatically forces $\lambda_0$ to be simple!), and $\operatorname{Tr} K^2 = \sum_{i \ge 0} \lambda_i^2$, $\operatorname{Tr} K^4 = \lambda_0^4 + \sum_{i \ge 1} \lambda_i^4 \ge \lambda_0^4$ depend only on even powers. Hence $2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 \le 2/225$ follows unconditionally from $(T)$ even when nonleading eigenvalues are negative. *(Symmetry of $\pi$, however, is essential: without symmetry of $\pi$, $K$ need not be self-adjoint.)*

### 3.2 Surviving Finite Claims and Requirements to Compare Unnormalized Wilson Partition Functions at Two Time Periods

1. **Exact finite claims that survive unconditionally today [PROVED / CITED]:**
   - On $(\mathbb{Z}/8\mathbb{Z})^3$ at $b = s = 17/20$: the partial-exponent bounds $D(P) \le \frac{502039761}{24414062500}$, $D(M_7) < 0.0486$, $D(M_{\mathrm{w}}) < 0.0503$, the truncation bounds Eqs. `(15)` and `(17)`, Round 2's Lemma POLY `(P1)`, Lemma LOOP, Proposition JOINT, `(REM-P)`, Theorem E, and the conditional operator implication $(T) \implies 0 \le 2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 < 2/225$ for all symmetric probabilities $\pi$.
   - At $b = 0$ (Haar slice, no spatial plaquettes on the shared interface layer) and $|s| \le 17/20$ on $(\mathbb{Z}/8\mathbb{Z})^3$ (**CITED** `library/cmtex-slab-check.md:94-96, 165`): $\sup_U \log\nu_0(Q_U^2) \le \log(1.0391) < 1/16$ holds unconditionally, giving $2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 < 2/225$ on $L^2(\nu_0)$ (a fold bound for a *modified* periodic lattice action on $2\ell \times 8^3$ vs. $4\ell \times 8^3$, $\ell \ge 2$, lacking spatial plaquettes on every $\ell$-th time slice).

2. **What is still needed to compare the original unnormalized Wilson partition functions at two time periods [PROVED]:**
   - **Direct bare periodic 4D Wilson lattices $2\ell \times 8^3$ vs. $4\ell \times 8^3$ at fixed couplings $b = s = 17/20$ (with integer slab thickness $\ell \ge 2$, e.g. periods $4$ vs. $8$ at $\ell = 2$):**
     Let $Z_{\mathrm{Wilson}}(L_t \times 8^3)$ be the unnormalized 4D Wilson partition function with spatial coupling $b$ and temporal coupling $s$, where all single-link Haar measures are probabilities. Integrating out the temporal gauge links $g_x^{(t)}$ on each slice $t \in \mathbb{Z}/L_t\mathbb{Z}$ yields
     $$Z_{\mathrm{Wilson}}(L_t \times 8^3) = \bigl(Z_{\mathrm{sp}}(b)\, \Phi(s)^{1536}\bigr)^{L_t} \operatorname{Tr}_{L^2(\nu_b)}(W^{L_t}), \qquad W(A, B) = Q_B(A).$$
     For any $\ell \ge 2$, $W^\ell(A, B) = \int Q_U(A) Q_V(B)\, M_{\ell-2}(dU, dV)$ where $M_{\ell-2}$ is a finite, positive, reflection-symmetric measure over interior slices ($M_0(dU,dV) = \delta_{U=V}\nu_b(dU)$ for $\ell = 2$). Defining the symmetric probability $\pi(dU,dV) := c^{-1} \nu_b(Q_U)\nu_b(Q_V) M_{\ell-2}(dU,dV)$ with $c := \iint \nu_b(Q_U)\nu_b(Q_V)\, M_{\ell-2}(dU,dV) \in (0,\infty)$ gives $W^\ell = c K$. In the homogeneous degree-zero combination $2\log Z_{\mathrm{Wilson}}(2\ell \times 8^3) - \log Z_{\mathrm{Wilson}}(4\ell \times 8^3)$, **both** the per-slice unnormalized factor $(Z_{\mathrm{sp}}(b)\Phi(s)^{1536})$ (powers $2\cdot 2\ell - 4\ell = 0$) **and** the $U$-reweighting scalar $c$ (powers $2\cdot 2 - 4 = 0$) cancel identically, leaving $2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4$.
     - *What is still needed in this direct setting:* **(i)** proving $(T)$ itself at $b = s = 17/20$ on $(\mathbb{Z}/8\mathbb{Z})^3$; **(ii)** restricting to time periods of the form $2\ell$ and $4\ell$ with $\ell \ge 2$ (for $\ell = 1$, i.e. $L_t = 2$ vs. $4$, $W^1(A,B) = Q_B(A)$ has no interior slice $U$ to factor as $\int f_U(A)f_V(B)d\pi$; and for non-doubled period pairs $(L_1, L_2)$ with $L_2 \ne 2 L_1$, $2\log Z(L_1) - \log Z(L_2)$ does not cancel the extensive bulk normalizer $(Z_{\mathrm{sp}}(b)\Phi(s)^{1536})^{2L_1 - L_2}$). Moreover, $(T)$ is inherently tied to the fixed spatial volume $8^3$ (at $b = 0, s = 17/20$, extensivity already causes $\sup_U \log\nu_0(Q_U^2) > 1/16$ on $(\mathbb{Z}/L\mathbb{Z})^3$ for all even $L \ge 12$, `library/cmtex-slab-check.md:176`).
   - **Coarse $(\mathbb{Z}/8\mathbb{Z})^3$ slice inserted as a blocking interface inside a finer 4D Wilson slab at periods $2T$ and $4T$:**
     If $A_{\mathrm{fine}}$ is the unnormalized fine-lattice slab transfer operator of time thickness $T$ and $K = c^{-1} C^* A_{\mathrm{fine}} C$ is the operator pinched through the coarse $(\mathbb{Z}/8\mathbb{Z})^3$ interface via $C(X, B) = w(X) f_{U(X)}(B)$, then $(T)$ implies $2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 \le 2/225$ for the **pinched** two-ring and four-ring partition functions (provided both rings use the **same common scalar normalization** $c$ per slab so $c^4 / c^4 = 1$ cancels). To compare the **original unnormalized fine Wilson partition functions** $Z_{\mathrm{Wilson}}(2T) = C_0^{2T}\operatorname{Tr} A_{\mathrm{fine}}^2$ and $Z_{\mathrm{Wilson}}(4T) = C_0^{4T}\operatorname{Tr} A_{\mathrm{fine}}^4$, one **still needs**:
     1. Proof of $(T)$ on $(\mathbb{Z}/8\mathbb{Z})^3$ at $b = s = 17/20$;
     2. Identical per-slice/per-slab scalar normalizations in the $2T$ and $4T$ rings; and
     3. An independent **seam / channel-completeness comparison** bounding
        $$\bigl(2\log\operatorname{Tr} A_{\mathrm{fine}}^2 - \log\operatorname{Tr} A_{\mathrm{fine}}^4\bigr) - \bigl(2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4\bigr) = 2\log\frac{\operatorname{Tr} A_{\mathrm{fine}}^2}{\operatorname{Tr}(C^* A_{\mathrm{fine}} C)^2} - \log\frac{\operatorname{Tr} A_{\mathrm{fine}}^4}{\operatorname{Tr}(C^* A_{\mathrm{fine}} C)^4},$$
        controlling every internal slab degree of freedom not transmitted through the single coarse $(\mathbb{Z}/8\mathbb{Z})^3$ slice (any decoupled two-state channel $A_{\mathrm{fine}} \otimes \operatorname{diag}(1,q)$ outside the slice leaves $K$ and $(T)$ unchanged while adding $2\log(1+q^2) - \log(1+q^4) \in (0, \log 2]$ to the true partition-function ratio, `library/cmtex-slab-check.md:189-196`).

*(No continuum estimate and no general bare-coupling endpoint movement is inferred.)*

---

## 4. Separate Verdicts

1. **Verdict on the Mathematics — PARTIAL SUBMISSION SOUND (TARGET $(T)$ UNRESOLVED; ONE LOCAL COMBINATORIAL STATEMENT DEFECT IN ROUND 2 `(P2)` DELIMITED AND REPAIRED):**
   - Both rounds honestly report $(T)$ unresolved with no claimed counterexample.
   - All `PROVED` statements in Round 1 (`return-slice.md:5-1074`) hold without mathematical error: the selected-link graph $G$ and Haar pairing bound Eq. `(1)`, the Kotecký–Preiss spatial block/tree bounds Eqs. `(2)`–`(3)`, the uniform square-product bound $0 \le D(P) \le B_{\mathrm{sq}} = \frac{502039761}{24414062500}$, the chord/junction/winding bounds $D(M_7) < 0.0486$ and $D(M_{\mathrm{w}}) < 0.0503$ (Eq. `(28)`), the high-degree harmonic tail Eq. `(15)`, the polynomial cutoff Eq. `(17)`, and the Cauchy–Schwarz residual reduction Eq. `(30)`.
   - In Round 2 (`return-slice.md:1075-1390`), Identities `I2`, `(V)`, `(V')`, `(DB)`, Lemma POLY inequality `(P1)`, lattice-walk selected-link alternation (`4.4`), Lemma LOOP (`5.1`), Proposition JOINT (`5.2`), `(REM-P)`, Theorem E (`5.3`), and the Section 8 rebuild of $D(P) \le B_{\mathrm{sq}}$ are sound. The first and only mathematical failure inside a `PROVED` statement is at `return-slice.md:1218-1222` (Lemma POLY counting equality `(P2)`), whose wording on line `1221` omits dihedral walk-reversal equivalence and directed segment-end orientation; this defect is strictly local to `(P2)` as worded, does not affect `(P1)`, Round 1's Eq. `(1)`, Proposition JOINT, Theorem E, or $D(P) \le B_{\mathrm{sq}}$, and holds once row walks are taken as dihedral classes of directed row segments.
   - The conditional operator implication $(T) \implies 2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 \le 2/225$ on $L^2(\nu_b)$ for arbitrary symmetric probabilities $\pi$ (including negative nonleading eigenvalues) is **PROVED** by two independent methods.

2. **Verdict on Exact Computation — VERIFIED IN KERNEL AND REBUILT INDEPENDENTLY:**
   - All 57 theorems across all 14 submission Lean files (52 in Round 1's `ym4d-cmtex-slice/*.lean`, previously unreplayed in Round 2, plus 5 in Round 2's `ym4d-cmtex-slice2/Budget.lean`) replayed cleanly in the Lean 4.36.0 kernel at 75% free memory with no `native_decide` and no `sorry`, matching the reported `#print axioms` outputs verbatim.
   - Seven additional cleared-denominator theorems (`_out/CarbonCheck.lean`) verifying $B_{\mathrm{sq}}$, the `(REM-P)` budget, $B_*(6/25)$, and the $2/225$ spectral constant were proved in the Lean 4.36.0 kernel using plain `by decide` with **zero axioms**.
   - An independent sparse state-propagation and exact-rational script (`_out/rebuild_slice_checks.py`) verified all cyclic and open-path tables of `HalfWalks.lean`, tightened $D(P)$ independently to $< 0.020023 < B_{\mathrm{sq}}$, reproduced $q_7 < 0.0486$ and $q_{\mathrm{w}} < 0.0503$, and classified all $133,632$ contractible connected leafless $8$-link supports (`105,984` simple $8$-cycles, `15,360` single-vertex square wedges, `12,288` $(2,2,4)$ thetas).

3. **Verdict on Scope — PROPERLY DELIMITED FINITE INTERFACE RESULT (OPEN AT $(T)$ AND SEAM COMPARISON):**
   - The submission strictly respects finite-volume $(\mathbb{Z}/8\mathbb{Z})^3$ scope at $b = s = 17/20$ and makes no unproved continuum or coupling-endpoint claims.
   - Unconditionally proved partial bounds apply to finite Möbius support truncations ($M_7, M_{\mathrm{w}}$) of the one-copy exponent and to $P = \prod_p q_p$, while Eqs. `(15)` and `(17)` bound actual high-degree/polynomial truncations of $D(Q_U)$ itself.
   - Even conditional on $(T)$, $2\log\operatorname{Tr} K^2 - \log\operatorname{Tr} K^4 \le 2/225$ directly compares unnormalized bare 4D Wilson partition functions only on $2\ell \times 8^3$ vs. $4\ell \times 8^3$ ($\ell \ge 2$) at fixed isotropic coupling $\beta = b = s = 17/20$ and fixed spatial side $8$; for any blocked/coarse-slice insertion inside a finer Wilson lattice, comparing the original unnormalized Wilson partition functions at two time periods still requires common per-slab scalar normalization together with an unproved seam/channel-completeness bound controlling slab modes that bypass the $(\mathbb{Z}/8\mathbb{Z})^3$ slice.

RESULT: Target (T) remains UNRESOLVED (neither proved nor refuted; no counterexample claimed). PROVED and independently rebuilt/kernel-replayed (Lean 4.36.0, 57 submission theorems + 7 zero-axiom plain-decide theorems): uniform spatial bounds D(P) <= 502039761/24414062500 < 0.020564 (tightened independently to < 0.020023), D(M_7) < 0.0486, D(M_w) < 0.0503, actual truncation bounds |D(Q_U) - D(Q_U^{<512})| < 4/99999 and |D(Q_U) - D_hat(U)| < 1/10000, Round 2's Lemma POLY (P1), Lemma LOOP, Proposition JOINT, conditional reductions (REM-P) and Theorem E, complete classification/quantification of the 133,632 uncontrolled contractible 8-link supports (105,984 simple 8-cycles with 1-copy sup sum 1.3951 vs 2-copy Haar diagonal 4.59e-6; 15,360 vertex wedges; 12,288 (2,2,4)-thetas), and the conditional operator implication 2 log Tr K^2 - log Tr K^4 <= 2(e^{1/16}-1)^2 < 2/225 on L^2(nu_b) for arbitrary symmetric pi including negative nonleading eigenvalues. FAILED inside proved claims: Round 1 none; Round 2 line 1218-1222 (Lemma POLY counting equality (P2) omits dihedral walk-reversal equivalence and directed segment-end orientation, repaired locally without affecting (P1), Eq. (1), Proposition JOINT, Theorem E, or D(P) <= B_sq). FIRST UNPROVED STEP: bounding the remaining non-square log excess Xi(Q_U, P_U) = log[nu_b(Q_U^2) nu_b(P_U^2)/nu_b(Q_U P_U)^2] <= 0.01096 uniformly in U ((REM-P) / (E-b), return-slice.md:1169, 1288; or Round 1's Eq. (29) D(Q_U) - D(M_w) <= 0.0122, return-slice.md:1047-1049), plus for blocked fine-lattice Wilson partition functions an independent seam comparison controlling channels outside the coarse 8^3 slice.
