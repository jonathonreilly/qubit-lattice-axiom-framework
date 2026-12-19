# FINISH Row 2078 — Engine Gain P4 on the Calibrated Band (Round 3, Independent Attack)

- **Target:** Engine leaf M5-P (P4) of `library/gap-crux-skeleton-combined.md` (row 2048, Section 0a and Sections 3.8, 4.5, 4.6, 8) on the calibrated trajectory for four-dimensional quantum Yang-Mills ($SU(2)$, with general compact simple group $G$ formulas recorded where cost-free).
- **Prior chain built on / audited:** Rows 2060 (`library/gap-engine-screen-astra62.md`), 2064 (`library/gap-net-screen-astra62.md`), 2067 (`library/gap-p4-slab-astra62.md`), 2068 (`library/gap-p4-slab-carbon.md`), 2071 (`library/gap-p4-iter-astra62.md`), and 2072 (`library/gap-exit-astra62.md`). Independent of row 2077.
- **Status:** Complete (author only, unchecked; Lean 4.36.0 kernel replay pending on the Mac mini).

---
## 1. Conventions, Calibrated-Band Obligations, and Prior Chain

### 1.1 Group Conventions and One-Loop Benchmark (`CITED`)

Let $G$ be a compact connected simple Lie group with Lie algebra $\mathfrak{g}$ of real dimension $D = \dim \mathfrak{g}$. Fix a faithful unitary representation $\rho : G \to \mathrm{U}(d_\rho)$ without trivial summands. Equip $\mathfrak{g}$ with the invariant real inner product
$$
\langle X, Y \rangle = -\frac{1}{d_\rho}\operatorname{Re}\operatorname{Tr}_\rho(X Y), \qquad t_\rho(g) := \frac{1}{d_\rho}\operatorname{Re}\operatorname{Tr}_\rho(g) \in [-1, 1].
$$
Fix a unit Cartan generator $H \in \mathfrak{g}$ ($\|H\| = 1$) and put $c_H := -\operatorname{Tr}_{\mathfrak{g}}((\operatorname{ad} H)^2) > 0$. Because $\mathfrak{g}$ is compact simple, $c_H$ is independent of the unit direction $H$ (`CITED`, rows 2060, 2064, 2072). In four dimensions, the one-loop running rate of the slab stiffness per unit logarithmic scale is
$$
g_1(G) = \frac{11 c_H}{24 \pi^2}, \qquad g_1(\mathrm{SU}(2)) = \frac{11}{3\pi^2} \quad (d_\rho = 2,\; c_H = 8), \qquad \kappa_1(G) = \frac{1}{g_1(G)}
$$
(`CITED`, rows 2047, 2048 §4.6, 2060, 2064). On a lattice of spacing $a > 0$ with plaquette couplings $\beta_p \in [0, b]$, the shifted Wilson weight is $\prod_p \exp\bigl(-\beta_p(1 - t_\rho(U_p))\bigr)$ (whose additive constant cancels in every source derivative and in every volume-matched cubic defect).

We credit prior campaign rows by `FINISH.md` number; Tadeusz Balaban for his renormalization-group papers on four-dimensional lattice gauge theory; Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account and Lean release (replay row 1455); and Martin Luscher, Rajamani Narayanan, Peter Weisz, and Ulli Wolff for the Schrodinger functional in lattice gauge theory.

### 1.2 Calibrated-Band Target (P4) and Freeze Rules C6, C12, C15 (`CITED`)

From `library/gap-crux-skeleton-combined.md` (row 2048, binding Section 0a corrections C6, C12, C15 and §§3.8, 4.5, 4.6, 8):
1. **Net rate (C15).** Along the calibrated trajectory $\beta_K = \operatorname{betaAt}(L, M, K, g_0)$ along witness cutoffs $K_j$ (`PurIo.lean`, $\beta_{K_j}/(K_j \log L) \to g_1$), a scale-stepping stiffness ceiling must drop at net rate $\kappa_{\mathrm{net}} = (\frac{2}{3} + \eta_0) g_1(G)$ ($\eta_0 > 0$ fixed, every step loss paid), initialized at the bare cutoff by P3 and converted at an exit threshold $h_{\mathrm{exit}} > 0$ into a consumer seed by M4.
2. **Preregistered cubic consumer (C6, C12).** Fix $q \ge 256$, split the seed tolerance below $\frac{q-1}{81}$ in advance (for example $\delta_{\mathrm{IR}} = \delta_{\mathrm{UV}} = \frac{q-1}{162}$), and fix an even integer $n_0 > 0$ at one reference cutoff $K_{j_*}$ before inspecting finer cutoffs $K_j > K_{j_*}$. With `M2b` (`UV-RATE`), `Theorem T` (rows 1332/1335) and `Theorem CUB` (`CubicSeed.massGap_of_cubic`, KERNEL row 1930, check 1932) yield `ExpClusters`, hence a continuum mass gap and unique vacuum.
3. **Prior slab chain.** Row 2064 (`library/gap-net-screen-astra62.md`) proved the bulk Gaussian pass-band gain $g_1 \log L$ and finite-wall fraction $> \frac{35}{44}$. Row 2067 (`library/gap-p4-slab-astra62.md`) proved a one-link-circle gain, the bare saving $b \mapsto b\sqrt{23b/(23b+24)}$, global Cayley-Fourier Haar coordinates, and the reflected identity (4). Row 2068 (`library/gap-p4-slab-carbon.md`) proved unanchored Weyl collapse (Proposition 2.1), an anchored Gaussian-channel tower (Theorem 2.2), single-seam parity $\mathcal{V}_1 = 0$ at $L = 2$ (Theorem 3.2), $J$-scale wall telescoping (Theorem 3.3), and the Form-A bridge (Theorem 4.1). Row 2071 (`library/gap-p4-iter-astra62.md`) proved an iterable full-face running discount $G_d = \frac{I d(M_d^2-1)}{6A}$ reaching $\ge \frac{3}{4} g_1 \log 2$ on the prefix $d \le c(\log N_t / \log\log N_t)^2$ at compact $b$, leaving open heights $d$ across the band, growing $b = \beta_K$, and a $b_K + O(1)$ P3 start on full faces. Row 2072 (`library/gap-exit-astra62.md`) proved the nonsinglet wall bound $1 - p_{00} \le 2 H$ and six-orientation small-mixed-coupling exits, noting that neutral ($l = m = 0$) wall states carry zero Casimir.

---

## 2. Structural Audit of Multi-Slice Full-Face Ceilings and Unanchored Stacks

Before constructing our anchor-free whole-band monotone in Sections 3–5, we settle two exact questions on the prior formulations: (i) the exact multi-slab generalization of row 2068's Proposition 2.1 and the finite-action scope of its single-line anchor, and (ii) why row 2071's full-face multi-slice start $x_0 = \sup_{w_0} h_0^F(w_0)$ and section score $J_{t,s}$ cannot cross the calibrated band as stated. (This diagnostic section is kept below $18\%$ of the note.)

### 2.1 Multi-Slab Weyl Zero Modes and Single-Line Anchor Scope (`PROVED`)

Consider an unanchored periodic slab stack $\Lambda = \{0, 1, \dots, N_t\} \times \mathbb{T}_S^3$ ($N_t = M d$, $M \ge 1$ slabs of height $d a$, spatial periods $n, p_1, p_2 \ge 1$, $A = p_1 p_2$, $V = N_t n A a^4$) with outer and retained affine traces $B_s(r d, x; E) = \exp\bigl(a^2 E(r d - N_t/2) H\bigr)$, $B_{y_a} = \mathbf{1}$ ($0 \le r \le M$). Let $h_d^{\mathrm{unanch}}(w_{\mathrm{cl}}; \beta)$ be the normalized stiffness at this classical trace when all $M$ slabs integrate over full unanchored Haar temporal links.

**Proposition 2.1 (Multi-slab Weyl classical limit and punctured-anchor bound, `PROVED`).** *Let $G$ be any compact connected simple Lie group and $H \in \mathfrak{g}$ with $\|H\| = 1$.*
1. *For every integer $M \ge 1$ and $d \ge 1$ ($N_t = M d$), taking $\partial_E^2\big|_{E=0}$ first at finite $\beta$ and then sending $\beta \to \infty$ gives*
   $$
   \lim_{\beta \to \infty} \frac{1}{\beta} h_d^{\mathrm{unanch}}(w_{\mathrm{cl}}; \beta) = \frac{M^2 + 2}{6}. \tag{2.1}
   $$
   *In particular: $M = 1$ gives $\frac{1}{2}$ (confirming Proposition 2.1(2) of row 2068); $M = 2$ gives $1$ (explaining why row 2067's $N_t = 2$ child ceiling matched $\beta$); and $M = N_t \ge 3$ ($d = 1$) gives $\frac{N_t^2 + 2}{6}$, growing quadratically in $N_t$ even at the flat classical trace $w_{\mathrm{cl}}$.*
2. *In row 2068's single-line-anchored ensemble $V_{x_*}(j) = \mathbf{1}$ ($n_s p_1 p_2 \ge 2$), whenever $\operatorname{Ad}_{w_H}(H) = -H$ for some $w_H \in G$, setting $V_x(N_t - 1) := w_H$ for all $x \ne x_*$, $V_{x_*}(N_t - 1) := \mathbf{1}$, $V_x(j) := \mathbf{1}$ ($j \le N_t - 2$), and $U_s(j, x) := \exp(-\frac{1}{2} a E T H)$ makes $U_p(E) = \mathbf{1}$ on all plaquettes except the $6$ temporal plaquettes in layer $N_t - 1$ touching $x_*$. Thus $\inf_{\Omega_{\mathrm{int}}^*} S_E(U) \le 12 \beta$ for all $E \in \mathbb{R}$, so $\lim_{\beta \to \infty} \beta^{-1} F_{\mathrm{SF}}^*(\Lambda; E) \le 12$ whenever $\frac{1}{2} N_{\mathrm{cl}} E^2 > 12$, and at any finite $\beta > 0$ the single-line anchor changes $-\log Z(E)$ by at most $12 \beta N_t$.*

*Proof.* (1) At $w_{\mathrm{cl}}$, the $M$ slabs $[r d, (r+1)d]$ decouple. On slab $r$ ($0 \le r < M$), put $\theta_r := a^2 E(r d - N_t/2)$ and $\theta_{r+1} := a^2 E((r+1)d - N_t/2)$. At $E = 0$, both walls of slab $r$ equal $\mathbf{1}$, so right-multiplying the top temporal layer of slab $r$ by $h^{-1}$ ($h \in G$) preserves Haar measure and the $E = 0$ action identically. Thus the zero-action relative holonomy $g_r \in G$ across slab $r$ carries exact uniform Haar measure $dg_r$ at $E = 0$. For fixed $g_r \in G$, linear Lie-algebra interpolation across the $d$ layers from $\theta_r H$ to $\theta_{r+1} \operatorname{Ad}_{g_r}(H)$ gives minimal quadratic action per $(t, s)$ plaquette equal to $\frac{1}{2 d^2}\bigl\|\theta_r H - \theta_{r+1}\operatorname{Ad}_{g_r}(H)\bigr\|^2 = \frac{1}{2 d^2}\bigl(\theta_r^2 + \theta_{r+1}^2 - 2\theta_r \theta_{r+1}\langle H, \operatorname{Ad}_{g_r} H\rangle\bigr)$ (BCH commutators $[\theta_r H, \theta_{r+1}\operatorname{Ad}_{g_r} H]$ are $O(E^2)$ and orthogonal to both $H$ and $\operatorname{Ad}_{g_r} H$ by $\operatorname{Ad}$-invariance). Since $\mathfrak{g}$ is simple, $\int_G \operatorname{Ad}_{g_r}(H)\, dg_r = 0$. Averaging over $dg_r$, summing $d n A$ plaquettes per slab over $0 \le r < M$, and dividing by $\frac{1}{2} E^2 V = \frac{1}{2} E^2 M d n A a^4$ gives
$$
\frac{1}{M} \sum_{r=0}^{M-1} \Bigl[\bigl(r - \tfrac{1}{2}M\bigr)^2 + \bigl(r + 1 - \tfrac{1}{2}M\bigr)^2\Bigr]
= \frac{1}{M}\left[2 \sum_{r=0}^{M-1}\bigl(r + \tfrac{1}{2} - \tfrac{1}{2}M\bigr)^2 + \frac{M}{2}\right]
= 2 \cdot \frac{M^2 - 1}{12} + \frac{1}{2} = \frac{M^2 + 2}{6}.
$$
*(Independent check for $\mathrm{SU}(2)$ at $M = 1$ from row 2072 eq. (5): on one $(t,s)$ plane of $N_t n$ plaquettes, $r_l(\beta) = \frac{I_{l+1}(\beta)}{I_1(\beta)} = 1 - \frac{l(l+2)}{2\beta} + O(\beta^{-2})$, so $\langle c_l\rangle = \frac{1}{3}\langle l(l+2)\rangle \sim \frac{\beta}{N_t n}$ under $(l+1)^2 e^{-N_t n l(l+2)/(2\beta)}$, giving $\lim_{\beta\to\infty}\beta^{-1} H_0 = \frac{n N_t}{2\beta}\cdot\frac{\beta}{N_t n} = \frac{1}{2}$.)*

(2) Under the displayed configuration, every plaquette not containing $V_{x_*}(N_t - 1)$ has holonomy $\mathbf{1}$ as in row 2068 Proposition 2.1(1). Exactly $6$ temporal plaquettes in layer $N_t - 1$ contain $V_{x_*}(N_t - 1)$, and each contributes $\beta(1 - t_\rho(U_p)) \le 2\beta$, giving $S_E(U) \le 12\beta$. Across all $N_t$ layers, $6 N_t$ plaquettes touch $\{x_*\}$, so $e^{-12\beta N_t} \le Z_{\mathrm{SF}}^*(E) / Z_{\mathrm{SF}}^{\mathrm{unanch}}(E) \le e^{12\beta N_t}$ on normalized Haar ratios. $\square$

### 2.2 All-Coupling Rough-Pin Inflation of $h_0^F$ and Uniform Ceiling on $J_{t,s}$ (`PROVED`)

Row 2071 (`library/gap-p4-iter-astra62.md`, eqs. (A)–(E) and line 494) propagates a full-face supremum $x_0 = \sup_{w_0} h_0^F(w_0)$ under left rotations $b_{k,s} \mapsto e^{v_k E H} b_{k,s}$ ($v_k = a^2(k - N_t/2)$) and notes that $b_K + O(1)$ initialization of $x_0$ on calibrated cubes was unproved. We prove that $x_0$ in fact grows at least as $\frac{b(N_t-1)(N_t-2)}{36}$ at **every** $b > 0$, while each section score $J_{t,s}$ has a $d$-independent upper bound $10 b A$.

**Theorem 2.2 (Rough-pin magnetic blowup of $h_0^F$ and $d$-independent ceiling on $J_{t,s}$, `PROVED`).** *Consider row 2071's $\mathrm{SU}(2)$ full-face auxiliary tower ($H = i$, $V = N_t n A a^4$, $n \ge 1$, $p_1, p_2 \ge 2$, $A = p_1 p_2$) at homogeneous coupling $b > 0$.*
1. **(Quadratic-in-$N_t$ blowup of $h_0^F$ at all $b > 0$):** *For every $N_t \ge 3$ and every $b > 0$, there is an explicit rough full-face pin $w_0^*$ such that*
   $$
   \sup_{w_0} h_0^F(w_0) \ge h_0^F(w_0^*) \ge \frac{b (N_t - 1)(N_t - 2)}{36}. \tag{2.2}
   $$
2. **($d$-independent Cramér-Rao ceiling on $J_{t,s}$ and small-$b$ annealed blowup):** *At every child spacing $d \ge 1$, every released full plane $t$, every section $s$, and every parent pin $y$,*
   $$
   \mathbb{E}\bigl[J_{t,s}^2 \mid y\bigr] = \mathbb{E}\bigl[-D_{t,s}^2 \log Z_{\mathrm{child}}(w) \,\big|\, y\bigr] \le 10 b A. \tag{2.3}
   $$
   *Moreover, as $b \to 0^+$, $\mathbb{E}_{\mathrm{wall}}\bigl[(J_{k,s}^{(0)})^2\bigr] = b^2 A + O(b^3 A)$, so even the Wilson-averaged start satisfies $\mathbb{E}_{\mathrm{wall}}[h_0^F(w_0)] \ge \frac{b^2(N_t-1)(N_t-2)}{12} + O(b^3 N_t^2)$.*

*Proof.* (1) Fix $w_0^*$ identical on every internal slice $k \in \{1, \dots, N_t - 1\}$ and independent of $s \in \mathbb{Z}_n$: set raw $U_{y_2}(y_1, y_2) := \mathbf{1}$, raw $U_{y_1}(y_1, y_2) := j$ for odd $y_2 \in \{1, 3, \dots, 2\lfloor p_2/2\rfloor - 1\}$ and $\mathbf{1}$ for all other $y_2$, and set corrected electric links $g_y(k, s; 0) := \mathbf{1}$. Because $\operatorname{span}_{\mathbb{R}}(\mathbf{1}, j) \cong \mathbb{C}$ is an abelian subfield of $\mathbb{H}$, row 2067's tree transport produces chord links $u_e \in \operatorname{span}_{\mathbb{R}}(\mathbf{1}, j)$ ($u_e^\circ \in \mathbb{R} j$), the real scalar operator $(d^* d)_0^{-1} d^*$ produces $\xi \in \mathbb{R} j$, and the Cayley frame $k_y = C(\xi_y - \xi_0)$ lies in $\operatorname{span}_{\mathbb{R}}(\mathbf{1}, j)$ for every $y$. By commutativity of $\operatorname{span}_{\mathbb{R}}(\mathbf{1}, j)$, each of the $2\lfloor p_2/2\rfloor p_1 \ge \frac{2}{3} A$ transverse unit plaquettes with $0 \le y_2 \le 2\lfloor p_2/2\rfloor - 1$ retains holonomy $\pm j$ in the corrected links $Q_{y,\mu} = Q_{y,\mu}^\parallel + Q_{y,\mu}^\perp$ ($\parallel \in \operatorname{span}(\mathbf{1}, i)$, $\perp \in \operatorname{span}(j, k)$). Telescoping the four unit-norm edges of each such plaquette gives $\sum_{e \in \partial p}|Q_e^\perp| \ge |\pm j - Q_{\mathrm{prod}}^\parallel| \ge 1$, hence $\sum_{e \in \partial p}|Q_e^\perp|^2 \ge \frac{1}{4}$ by Cauchy-Schwarz; since each transverse edge meets two transverse plaquettes, $\sum_{y,\mu}|Q_{y,\mu}^\perp|^2 \ge \frac{1}{2} \cdot \frac{2}{3} A \cdot \frac{1}{4} = \frac{A}{12}$.

In $Z_0(E, w_0^*) = M_{\mathrm{mag}}(E) \prod_{k=0}^{N_t-1} C_k(E)$, each $(s, \mu)$ magnetic plaquette on internal slice $k$ has $g_y(k, s; E) = e^{v_k E i}$, so $\operatorname{Re}(e^{v_k E i} Q_{y,\mu} e^{-v_k E i} Q_{y,\mu}^{-1}) = |Q_{y,\mu}^\parallel|^2 + \cos(2 v_k E)|Q_{y,\mu}^\perp|^2$, giving $-\partial_E^2 \log M_{\mathrm{mag}}(0) = 4 b n \bigl(\sum_{y,\mu}|Q_{y,\mu}^\perp|^2\bigr) \sum_{k=1}^{N_t-1} v_k^2 \ge \frac{b n A}{3} a^4 \frac{N_t(N_t-1)(N_t-2)}{12} = \frac{b V(N_t-1)(N_t-2)}{36}$. In each temporal layer $k \in \{0, \dots, N_t - 1\}$, all $(t, y_\mu)$ plaquettes lie within a single $s$-slice $\tau_s \in \mathrm{SU}(2)^A$ with positive weight $\mathcal{W}_k(\tau_s) > 0$, while the $(t, s)$ plaquettes act by $U_k(E) \mathcal{D}_0$, where $\mathcal{D}_0 > 0$ is one-link Wilson convolution and $U_k(E)$ is unitary bi-multiplication $\tau_y \mapsto e^{-v_k E i}\tau_y e^{v_{k+1} E i}$ commuting with $\mathcal{D}_0^{1/2}$. Setting $X_k := \mathcal{D}_0^{1/2}\mathcal{W}_k^{1/2}$ and $P_k := X_k X_k^* \ge 0$ (trace class), cyclicity of trace gives $C_k(E) = \operatorname{Tr}\bigl((X_k^* U_k(E) X_k)^n\bigr) = \operatorname{Tr}\bigl((P_k U_k(E))^n\bigr)$. Since $(P_k U_k(E))(P_k U_k(E))^* = P_k^2$, the singular values of $P_k U_k(E)$ equal the eigenvalues of $P_k$; by Weyl's eigenvalue-singular-value inequality $|\operatorname{Tr}(B^n)| \le \sum_r s_r(B)^n$, $|C_k(E)| \le \operatorname{Tr}(P_k^n) = C_k(0)$ for all $E \in \mathbb{R}$. Hence $-\partial_E^2 \log C_k(0) \ge 0$ for every $k$, proving (2.2).

(2) Since $D_{t,s}$ preserves product Haar volume $dw$ on the compact child manifold, integration by parts gives $\mathbb{E}[J_{t,s}^2 \mid y] = \mathbb{E}[-D_{t,s}^2 \log Z_{\mathrm{child}}(w) \mid y]$. Writing $Z_{\mathrm{child}}(e^{\alpha D_{t,s}} w) = \int e^{A_{\mathrm{child}}(\alpha, w, u)}\, du$, $-\partial_\alpha^2 \log Z_{\mathrm{child}}(0) = -\mathbb{E}_{u\mid w}[\partial_\alpha^2 A_{\mathrm{child}}(0)] - \operatorname{Var}_{u\mid w}(\partial_\alpha A_{\mathrm{child}}(0)) \le -\mathbb{E}_{u\mid w}[\partial_\alpha^2 A_{\mathrm{child}}(0)]$. Regardless of $d \ge 1$, only the $2A$ spatial magnetic plaquettes on plane $t$ (each bounded in $-\partial_\alpha^2$ by $4b$) and the $2A$ incident temporal $(t, s)$ plaquettes (each bounded by $b$) depend on $\alpha$, totaling $(8 + 2)b A = 10 b A$. As $b \to 0^+$, $\log Z_0(0, w_0) = b \sum_{p \text{ spatial}}\operatorname{Re} U_p + O(b^2)$, so $J_{k,s}^{(0)} = 2b \sum_{y,\mu}\operatorname{Re}(i D_{y,\mu}^\perp \overline{Q_{y,\mu}^\perp}) + O(b^2)$; under independent Haar links the $2A$ summands are orthogonal with mean square $\frac{1}{2} b^2$ each, giving $b^2 A + O(b^3 A)$. Inserting this into row 2071's (1) with $H_{\mathrm{wall}} \ge 0$ yields the final bound. $\square$

*(Remark on row 2071's `(C2)`/`(F3)` barriers, `ARGUED`: in the single-pair kernel $e^{c\cos 2\alpha + P\cos\alpha + Q\sin\alpha}$, $2 c\sin(2\alpha) = 4c\,\partial_P\partial_Q$ acts as a second-order PDE on smooth exterior priors $\tilde{\rho}(P, Q)$ via $\mathcal{L}\tilde{\rho} = (4c\,\partial_P\partial_Q + Q\partial_P - P\partial_Q)\tilde{\rho}$, allowing correlated hidden-exterior mixtures across $M \asymp A$ squares to match a diagonal shift $\alpha_r \mapsto \alpha_r - \delta$ to $K \sim \log M$ Taylor orders with Gevrey-2 remainder, capping worst-case mixture information at $\mathrm{poly}(\log A)$ while at large $b$, $B \asymp 10b$ vs $c \asymp O(1)$ forces the $(1+b)^2$ penalty in `(F3)`.)*

---
## 3. Anchor-Free One-Wall Monotone, Exact Cross-Wall Decoupling, and $L$-Slab Sewing

Proposition 2.1 and Theorem 2.2 pinpoint the two design requirements for a whole-band stiffness monotone on periodic spatial tori:
1. Internal interfaces must not move at nonzero speeds $v_k \ne 0$ against rough transverse backgrounds (eliminating the $\Theta(b N_t^2)$ magnetic blowup of Theorem 2.2).
2. One outer wall must remain stationary at $\mathbf{1}$ while the opposite outer wall carries the full Cartan twist (eliminating both the $\frac{1}{2}$ Weyl loss of unanchored two-wall slabs and the punctured-defect vulnerability of a single-line temporal anchor in Proposition 2.1).

We now prove that the **unanchored one-wall stiffness** $H_{\mathrm{1w}}$ satisfies an exact factor-of-$2$ identity $H_{\mathrm{1w}} = 2 H_{\mathrm{2w}}$ at **every** coupling $\beta \ge 0$ for **every** compact connected simple group $G$, initializes below $b$ with zero anchor error, and obeys an exact stationary-cut $L$-slab sewing identity.

### 3.1 Exact All-Coupling Cross-Wall Decoupling and $H_{\mathrm{1w}} = 2 H_{\mathrm{2w}}$ (`PROVED`)

On the unanchored periodic slab $\Lambda = \{0, 1, \dots, N_t\} \times \mathbb{T}_S^3$ ($N_t \ge 1$, $T = N_t a$, $S_s = n a$, $S_\perp^2 = A a^2$, $V = N_t n A a^4$) with time-reflection-symmetric plaquette couplings $\beta_p \in [0, b]$ ($\beta_{\Theta(p)} = \beta_p$ under $\Theta : j \mapsto N_t - j$), prescribe flat outer tangential links
$$
U_s(0, x) = \exp(\theta_- H), \quad U_s(N_t, x) = \exp(\theta_+ H), \quad U_{y_1} = U_{y_2} = \mathbf{1} \text{ on } j \in \{0, N_t\}, \tag{3.1}
$$
omitting plaquettes wholly inside $j \in \{0, N_t\}$ (whose holonomy is $\mathbf{1}$ for all $\theta_\mp$). Integrate all interior spatial links ($1 \le j \le N_t - 1$) and all temporal links ($0 \le j \le N_t - 1$) with normalized product Haar measure to form $Z_{\mathrm{wall}}(e^{\theta_- H}, e^{\theta_+ H})$ and $W(\theta_-, \theta_+) := -\log Z_{\mathrm{wall}}(e^{\theta_- H}, e^{\theta_+ H})$. Define
$$
H_{\mathrm{2w}}(\Lambda; \beta) := \frac{1}{V} \frac{d^2}{dE^2}\Big|_{E=0} W\!\left(-\tfrac{1}{2} a E T,\, +\tfrac{1}{2} a E T\right), \qquad
H_{\mathrm{1w}}(\Lambda; \beta) := \frac{1}{V} \frac{d^2}{dE^2}\Big|_{E=0} W(-a E T,\, 0). \tag{3.2}
$$

**Theorem 3.1 (Exact cross-wall decoupling, $H_{\mathrm{1w}} = 2 H_{\mathrm{2w}}$, and anchor-free P3 start, `PROVED`).** *Let $G$ be any compact connected simple Lie group and $H \in \mathfrak{g}$ with $\|H\| = 1$. For every $N_t, n, p_1, p_2 \ge 1$ and every time-reflection-symmetric profile $\beta_p \in [0, b]$:*
1. **(Vanishing first and cross-wall derivatives):** *$\partial_{\theta_-} W(0, 0) = \partial_{\theta_+} W(0, 0) = 0$ and $\frac{\partial^2 W}{\partial \theta_- \, \partial \theta_+}(0, 0) = 0$ identically.*
2. **(Exact all-coupling factor-of-$2$ identity):**
   $$
   H_{\mathrm{1w}}(\Lambda; \beta) = 2 \, H_{\mathrm{2w}}(\Lambda; \beta). \tag{3.3}
   $$
   *Consequently, on every finite periodic torus $\mathbb{T}_S^3$, $\lim_{\beta \to \infty} \beta^{-1} H_{\mathrm{1w}}(\Lambda; \beta) = 1$ (for homogeneous $\beta_p = \beta$), whereas $\lim_{\beta \to \infty} \beta^{-1} H_{\mathrm{2w}}(\Lambda; \beta) = \frac{1}{2}$. Across weak-coupling scale steps $T \mapsto L T$, $H_{\mathrm{2w}}$ has one-loop slope $\frac{1}{2} g_1(G) \log L < \frac{2}{3} g_1(G) \log L$, whereas $H_{\mathrm{1w}}$ has the full one-loop slope $g_1(G) \log L > \frac{2}{3} g_1(G) \log L$ with margin $\frac{1}{3} g_1(G) \log L$ and no anchor.*
3. **(Exact anchor-free UV start P3 at $N_t = 1$):** *At $N_t = 1$, for all $\beta_p \in [0, b]$ and all $n, p_1, p_2 \ge 1$,*
   $$
   H_{\mathrm{1w}}(a, S; \beta) \le b, \qquad H_{\mathrm{2w}}(a, S; \beta) \le \frac{b}{2}, \tag{3.4}
   $$
   *with exact equalities $H_{\mathrm{1w}} = \beta$ and $H_{\mathrm{2w}} = \frac{1}{2}\beta$ at $N_t = n = p_1 = p_2 = 1$ for $G = \mathrm{SU}(2)$ and all $\beta \ge 0$.*

*Proof.* (1) Extend $W$ to $\widetilde{W}(X_-, X_+) := -\log Z_{\mathrm{wall}}(\exp X_-, \exp X_+)$ on $\mathfrak{g} \times \mathfrak{g}$. For any $g \in G$, right-multiplying every top-layer temporal link $V_x(N_t - 1) \mapsto V_x(N_t - 1) g^{-1}$ preserves Haar measure, fixes every $(t, y_\mu)$ plaquette holonomy in layer $N_t - 1$ (since $g \mathbf{1} g^{-1} = \mathbf{1}$), and replaces $\exp X_+$ by $g \exp(X_+) g^{-1} = \exp(\operatorname{Ad}_g X_+)$. Hence $\widetilde{W}(X_-, X_+) = \widetilde{W}(X_-, \operatorname{Ad}_g X_+)$ for all $g \in G$, and similarly $\widetilde{W}(\operatorname{Ad}_h X_-, X_+) = \widetilde{W}(X_-, X_+)$ for all $h \in G$. Because $\mathfrak{g}$ is compact simple, its center is $\{0\}$, so $v_H := \int_G \operatorname{Ad}_g(H)\, dg \in \mathfrak{z}(\mathfrak{g})$ equals $0$. By linearity of $d_{X_+}\widetilde{W}(0, 0)$ and bilinearity of $D^2_{X_-, X_+}\widetilde{W}(0, 0)$,
$$
\partial_{\theta_+} W(0, 0) = d_{X_+}\widetilde{W}(0, 0)\!\left(\int_G \operatorname{Ad}_g(H)\, dg\right) = 0, \quad
\frac{\partial^2 W}{\partial \theta_- \, \partial \theta_+}(0, 0) = D^2_{X_-, X_+}\widetilde{W}(0, 0)\!\left(H,\, \int_G \operatorname{Ad}_g(H)\, dg\right) = 0,
$$
and symmetrically $\partial_{\theta_-} W(0, 0) = 0$.

(2) Time reflection $\Theta : (j, x) \mapsto (N_t - j, x)$ ($V_x^\Theta(j) = V_x(N_t - 1 - j, x)^{-1}$) preserves Haar measure and $\beta_{\Theta(p)} = \beta_p$, giving $W(\theta_-, \theta_+) = W(\theta_+, \theta_-)$ and $\partial_{\theta_-}^2 W(0, 0) = \partial_{\theta_+}^2 W(0, 0) =: u_{\mathrm{wall}}$. By (1) and the chain rule at $E = 0$,
$$
V H_{\mathrm{2w}}(\Lambda; \beta) = \tfrac{1}{4} a^2 T^2 u_{\mathrm{wall}} + \tfrac{1}{4} a^2 T^2 u_{\mathrm{wall}} - \tfrac{1}{2} a^2 T^2 \cdot 0 = \tfrac{1}{2} a^2 T^2 u_{\mathrm{wall}} = \tfrac{1}{2} V H_{\mathrm{1w}}(\Lambda; \beta),
$$
proving (3.3). Applying Proposition 2.1(1) at $M = 1$ gives $\lim_{\beta \to \infty} \beta^{-1} H_{\mathrm{1w}} = 2 \cdot \frac{1}{2} = 1$.

(3) At $N_t = 1$ ($T = a$, $V = n A a^4$), in $Z_{\mathrm{wall}}(e^{-a^2 E H}, \mathbf{1})$ only the $n A$ temporal $(t, s)$ plaquettes $U_p(E) = e^{-a^2 E H} V_{x+\hat{s}}(0) V_x(0)^{-1}$ vary with $E$. By Hilbert-Schmidt Cauchy-Schwarz and unitarity of $\rho$, $-\frac{d^2}{d\phi^2}\big|_{\phi=0} t_\rho(e^{-\phi H} U_p(0)) = \frac{1}{d_\rho}\operatorname{Re}\operatorname{Tr}_\rho(H^* H U_p(0)) \le \|H\|^2 = 1$. Thus $-\partial_E^2 A(0) \le a^4 \sum_p \beta_p \le b n A a^4 = b V$. Subtracting $\operatorname{Var}(\partial_E A(0)) \ge 0$ gives $H_{\mathrm{1w}}(a, S; \beta) \le b$, and (3.3) gives $H_{\mathrm{2w}}(a, S; \beta) \le \frac{b}{2}$. On $N_t = n = p_1 = p_2 = 1$ for $\mathrm{SU}(2)$, $U_p(E) = e^{-a^2 E i} \tau \mathbf{1} \tau^{-1} = e^{-a^2 E i}$ is $\tau$-independent with $\operatorname{Re} U_p(E) = \cos(a^2 E)$, so $W(-a^2 E, 0) = -\beta\cos(a^2 E) + \beta$, giving $H_{\mathrm{1w}} = \beta$ and $H_{\mathrm{2w}} = \frac{1}{2}\beta$. $\square$

### 3.2 Exact Stationary-Cut $L$-Slab Sewing Identity for $H_{\mathrm{1w}}$ (`PROVED`)

Suppose $\beta_p \in [0, b]$ is invariant under unit time shifts, with symmetric one-layer transfer kernel $T(U, W) = M(U) C(U, W) M(W)$ (`row 2071` eq. (3)), where $M(U)^2$ is the single-slice spatial weight ($M(U_\theta) = M(\mathbf{1}) = 1$ in shifted weights). Put $k_d(\theta, z) := T^d(U_\theta, z)$ and $u_d(z) := -\partial_\theta^2 k_d(0, z) / k_d(0, z)$.

**Theorem 3.2 (Exact $L$-slab sewing identity and pass-band conditional representation, `PROVED`).** *Let $G$ be any compact connected simple Lie group, $\|H\| = 1$, $d \ge 1$, and $L \ge 2$ an integer.*
1. **(Pointwise vanishing of $\partial_\theta k_d(0, z)$):** *For every slice configuration $z$, $\partial_\theta k_d(0, z) = 0$, so $u_d(z) = -\partial_\theta^2 \log k_d(0, z)$, and at $d = 1$, $\sup_z \frac{1}{n A} u_1(z) \le b$.*
2. **(Exact $L$-slab step identity):** *Define the zero-source interior slice law on cut $j = d$ of $[0, L d]$:*
   $$
   P_{d, (L-1)d}(dz) := \frac{k_d(0, z) \, k_{(L-1)d}(0, z) \, dz}{\int k_d(0, z') \, k_{(L-1)d}(0, z') \, dz'}. \tag{3.5}
   $$
   *Then $H_{\mathrm{1w}}(d a, S; \beta) = \frac{d}{n A} u_d(\mathbf{1})$, $H_{\mathrm{1w}}(L d a, S; \beta) = \frac{L d}{n A} \mathbb{E}_{z \sim P_{d, (L-1)d}}[u_d(z)]$, and*
   $$
   H_{\mathrm{1w}}(d a, S; \beta) - H_{\mathrm{1w}}(L d a, S; \beta) = \frac{d}{n A} \Bigl( u_d(\mathbf{1}) - L \, \mathbb{E}_{z \sim P_{d, (L-1)d}}\bigl[u_d(z)\bigr] \Bigr). \tag{3.6}
   $$
3. **(Dressed pass-band conditional representation):** *For any Haar-volume-preserving coordinate projection $\pi_d : z \mapsto w \in \mathcal{W}_d$ (such as row 2067's Cayley-Fourier pass band $D_{d a}$ for $\mathrm{SU}(2)$), setting $\mathcal{H}_{\mathrm{1w}, d, L}^{\mathrm{cut}}(w) := \frac{L d}{n A} \mathbb{E}_{P_{d, (L-1)d}}[u_d(z) \mid w]$ gives $\mathbb{E}_{w}[\mathcal{H}_{\mathrm{1w}, d, L}^{\mathrm{cut}}(w)] = H_{\mathrm{1w}}(L d a, S; \beta)$ with zero coordinate-volume loss.*

*Proof.* (1) Applying a constant gauge transformation $h \in G$ on wall $0$ alone (fixing $z$ and interior slices $1 \le j \le d$) gives $T^d(\exp(\operatorname{Ad}_h X), z) = T^d(\exp X, z)$ for all $X \in \mathfrak{g}$. Averaging $d_X T^d(\mathbf{1}, z)(\operatorname{Ad}_h H)$ over $h \in G$ yields $0$ as in Theorem 3.1(1), so $\partial_\theta k_d(0, z) = 0$. The bound $u_1(z) \le b n A$ is the same Cauchy-Schwarz bound on the $n A$ wall-$(t, s)$ plaquettes as in Theorem 3.1(3).

(2) By Markov sewing of $T^d$ and $T^{(L-1)d}$ across slice $j = d$ (where $M(z) \cdot M(z) = M(z)^2$ supplies the full spatial weight on slice $d$ and symmetry of $T$ gives $T^{(L-1)d}(z, \mathbf{1}) = k_{(L-1)d}(0, z)$), $Z_{\mathrm{wall}}^{(L d)}(e^{\theta H}, \mathbf{1}) = \int k_d(\theta, z) k_{(L-1)d}(0, z)\, dz$ for all $\theta \in \mathbb{R}$, while $Z_{\mathrm{wall}}^{(d)}(e^{\theta H}, \mathbf{1}) = k_d(\theta, \mathbf{1})$. Differentiating $-\log Z_{\mathrm{wall}}^{(L d)}(e^{\theta H}, \mathbf{1})$ twice at $\theta = 0$ using $\partial_\theta k_d(0, z) \equiv 0$, substituting $\theta = -L d a^2 E$, and dividing by $V_{L d} = L d n A a^4$ gives $\frac{(L d a^2)^2}{L d n A a^4} \mathbb{E}_{P_{d, (L-1)d}}[u_d] = \frac{L d}{n A} \mathbb{E}_{P_{d, (L-1)d}}[u_d]$, proving (3.6). Part (3) follows immediately from Fubini's theorem and the tower property of conditional expectation. $\square$

---

## 4. Zero-Wall-Loss Frullani Scaling of $H_{\mathrm{1w}}$ and Running-Ceiling Decomposition

### 4.1 Full $g_1(G)\log L$ Rate of $H_{\mathrm{1w}}$ via Frullani Scaling (`PROVED`)

In row 2064 (`library/gap-net-screen-astra62.md` eq. (7b)), stepping an internal pass-band cut $h \mapsto L h$ inside fixed outer walls at $T = L h$ left a continuum wall penalty up to $\frac{9}{44} g_1 \log L$ on a single parent slab. Because our monotone $H_{\mathrm{1w}}(h)$ steps the **unconditioned** one-wall slab thickness $h \mapsto L h$ itself, four-dimensional scale covariance turns the step into a Frullani radial integral whose finite-wall error vanishes as $O((h \Lambda_{\mathrm{UV}})^{-1}) = O(a/h)$.

**Theorem 4.1 (Zero-wall-loss Frullani theorem for $H_{\mathrm{1w}}^{\mathrm{Gauss}}(h) - H_{\mathrm{1w}}^{\mathrm{Gauss}}(L h)$, `PROVED`).** *In $d = 4$ continuum spatial density with common transverse UV cutoff $|p| \le \Lambda_{\mathrm{UV}}$, let $-H_{\mathrm{1w}}^{\mathrm{Gauss}}(b; \Lambda_{\mathrm{UV}}) := \int_{|p| \le \Lambda_{\mathrm{UV}}} g_b(p) \frac{d^2 p}{(2\pi)^2}$, where $g_b(p) = b^2 g_1^{\mathrm{slab}}(b p)$ is row 2064's exact one-loop slab kernel (eqs. (1)–(2)). Then for every compact connected simple Lie group $G$, every integer $L \ge 2$, every $h > 0$, and every $\Lambda_{\mathrm{UV}} \ge 4 / h$:*
$$
\left(1 - \frac{9 \pi (L - 1)}{22 L \log L \, (h \Lambda_{\mathrm{UV}})}\right) g_1(G) \log L
\le H_{\mathrm{1w}}^{\mathrm{Gauss}}(h; \Lambda_{\mathrm{UV}}) - H_{\mathrm{1w}}^{\mathrm{Gauss}}(L h; \Lambda_{\mathrm{UV}})
< g_1(G) \log L. \tag{4.1}
$$
*In particular:*
1. *In the continuum cutoff limit $h \Lambda_{\mathrm{UV}} \to \infty$ at any fixed $L \ge 2$ (including $L = 2$ on a single slab), $H_{\mathrm{1w}}^{\mathrm{Gauss}}(h; \Lambda_{\mathrm{UV}}) - H_{\mathrm{1w}}^{\mathrm{Gauss}}(L h; \Lambda_{\mathrm{UV}}) \to g_1(G) \log L$ with **zero** finite-wall loss and full margin $\frac{1}{3} g_1(G) \log L$ above $\frac{2}{3} g_1(G) \log L$.*
2. *At finite UV cutoff $\Lambda_{\mathrm{UV}} = 2\pi / h_{\mathrm{ref}}$ along $h_m = L^m h_{\mathrm{ref}}$ ($m \ge 0$), the $m$-th step loss is at most $\frac{9(L-1)}{44 L^{m+1}} g_1(G)$ (exponentially decaying in $m$, $> \frac{4199}{4928} g_1 \log 2$ already at $m = 0, L = 2$, and $> \frac{9127}{9856} g_1 \log 2 > \frac{37}{40} g_1 \log 2$ at $m = 1, L = 2$).*

*Proof.* First verify radial integrability at $0 < |q| \le 4$: in row 2064 eq. (1) at $b = 1$ ($K = \sqrt{k^2 + |q|^2}$), for $K \le 5$, $\sinh K \ge K$ and $0 \le \sinh(K u) \le K u \cosh 5$ give $0 \le G_D \le \cosh^2 5$ and $0 \le G_N \le \frac{\cosh^2 5}{K^2}$, so $|4 G_N G_D - k^2(t-v)^2(G_D^2 + G_N^2)| \le \frac{\cosh^4 5}{K^2}(5 + K^4) \le \frac{630 \cosh^4 5}{K^2}$. For $K \ge 5$ (with $|q| \le 4$), row 2064's exponential bound $|2 K G_X| \le 9 e^{-K|t-v|}$ bounds the time integral by $\frac{81}{4 K^3} + \frac{81 k^2}{8 K^5} \le \frac{27}{4 K^2}$. Integrating $\int_{\mathbb{R}} \frac{dk}{2\pi(k^2 + |q|^2)} = \frac{1}{2|q|}$ gives $|g_1^{\mathrm{slab}}(q)| \le \frac{C_0 c_H}{|q|}$ for $0 < |q| \le 4$.

Set $f(\rho) := \frac{\rho^2}{2\pi} g_1^{\mathrm{slab}}(\rho \hat{e}_1)$ ($\rho > 0$), so $|f(\rho)| \le \frac{C_0 c_H}{2\pi} \rho$ on $(0, 4]$. For any $\varepsilon \in (0, \Lambda_{\mathrm{UV}})$, polar coordinates $\frac{d^2 p}{(2\pi)^2} = \frac{r\, dr}{2\pi}$ and scaling $g_b(p) = b^2 g_1^{\mathrm{slab}}(b p)$ give
$$
\int_{\varepsilon \le |p| \le \Lambda_{\mathrm{UV}}} \bigl(g_{L h}(p) - g_h(p)\bigr)\frac{d^2 p}{(2\pi)^2}
= \int_{L h \varepsilon}^{L h \Lambda_{\mathrm{UV}}} f(\rho)\frac{d\rho}{\rho} - \int_{h \varepsilon}^{h \Lambda_{\mathrm{UV}}} f(\rho)\frac{d\rho}{\rho}
= \int_{h \Lambda_{\mathrm{UV}}}^{L h \Lambda_{\mathrm{UV}}} f(\rho)\frac{d\rho}{\rho} - \int_{h \varepsilon}^{L h \varepsilon} f(\rho)\frac{d\rho}{\rho}.
$$
As $\varepsilon \downarrow 0$, $\bigl|\int_{h\varepsilon}^{L h \varepsilon} f(\rho)\frac{d\rho}{\rho}\bigr| \le \frac{C_0 c_H}{2\pi}(L - 1) h \varepsilon \to 0$. For $\Lambda_{\mathrm{UV}} \ge 4/h$, every $\rho \in [h\Lambda_{\mathrm{UV}}, L h \Lambda_{\mathrm{UV}}]$ satisfies $\rho \ge 4$, where row 2064 eqs. (4) and (7a) give
$$
0 < \frac{11 c_H}{12 \pi \rho^2} - g_1^{\mathrm{slab}}(\rho \hat{e}_1) \le \frac{3 c_H}{8 \rho^3}
\quad\Longrightarrow\quad
g_1(G) - \frac{9 \pi}{22 \rho} g_1(G) \le f(\rho) < g_1(G) = \frac{11 c_H}{24 \pi^2}.
$$
Integrating $\frac{d\rho}{\rho}$ over $[h\Lambda_{\mathrm{UV}}, L h \Lambda_{\mathrm{UV}}]$ yields $\int_{h\Lambda_{\mathrm{UV}}}^{L h\Lambda_{\mathrm{UV}}} \frac{d\rho}{\rho^2} = \frac{L - 1}{L h \Lambda_{\mathrm{UV}}}$, proving (4.1). Substituting $h_m \Lambda_{\mathrm{UV}} = 2\pi L^m$ cancels $\pi$ and gives $\frac{9(L-1)}{44 L^{m+1}} g_1(G)$; at $m = 1, L = 2$, using $2\log 2 > \frac{112}{81}$ (`row 2068` Theorem 3.3) bounds the relative loss by $\frac{9}{176 \cdot (112/81)} = \frac{729}{9856}$, leaving fraction $> 1 - \frac{729}{9856} = \frac{9127}{9856} > \frac{37}{40}$. $\square$

### 4.2 What Part of the Hessian Pays the Step, and General-$G$ Running-Ceiling Contraction (`PROVED`)

We record two exact non-perturbative facts: (i) why moving-plane first-derivative variance $\mathcal{V}_m$ is a shift artifact whereas stationary-cut curvature concavity $\mathcal{C}_m$ carries the true RG step, and (ii) the general-$G$ Doob contraction of a running ceiling on $\mathcal{H}_{\mathrm{1w}, d, L}^{\mathrm{cut}}$.

**Theorem 4.2 (Gaussian variance-concavity split and general-$G$ running-ceiling contraction, `PROVED`).**
1. **(Time-origin shift invariance of $\mathcal{V}^{\mathrm{Gauss}} + \mathcal{C}^{\mathrm{Gauss}}$):** *Let $\mathcal{S}(E)$ be a smooth positive-definite $N \times N$ precision matrix with $\det\mathcal{S}(-E) = \det\mathcal{S}(E)$ and $\widetilde{F}(u; E) = \frac{1}{2}\langle u, \mathcal{S}(E) u\rangle$. Under $u \sim \mathcal{N}(0, \mathcal{S}_0^{-1})$,*
   $$
   \mathcal{V}^{\mathrm{Gauss}} := \operatorname{Var}\!\bigl(\partial_E \widetilde{F}(u; 0)\bigr) = \frac{1}{2}\operatorname{Tr}\!\bigl((\mathcal{S}_0^{-1}\mathcal{S}_0')^2\bigr) \ge 0, \qquad
   \mathcal{C}^{\mathrm{Gauss}} := \mathbb{E}\!\bigl[-\partial_E^2 \widetilde{F}(u; 0)\bigr] = -\frac{1}{2}\operatorname{Tr}\!\bigl(\mathcal{S}_0^{-1}\mathcal{S}_0''\bigr), \tag{4.2}
   $$
   *and $\mathcal{V}^{\mathrm{Gauss}} + \mathcal{C}^{\mathrm{Gauss}} = -\frac{1}{2}\frac{d^2}{dE^2}\big|_{E=0}\log\det\mathcal{S}(E)$. On the charged scalar block $-\partial_t^2 + (k + q E(t - t_0))^2 + |p|^2$, shifting $t_0 \mapsto t_0 + \delta t$ conjugates $\mathcal{S}_k(E) = \mathcal{S}_{k - q E \delta t}^{(0)}(E)$, so at fixed $p \ne 0$, $\int_{\mathbb{R}} (\mathcal{V}_k^{\mathrm{Gauss}} + \mathcal{C}_k^{\mathrm{Gauss}})\frac{dk}{2\pi}$ is strictly independent of $t_0$, while $\mathcal{V}^{\mathrm{Gauss}}$ grows quadratically in $(t_{\mathrm{cut}} - t_0)^2$ and vanishes identically at $t_{\mathrm{cut}} = t_0$ ($L = 2, M = 1$).*
2. **(General-$G$ running-ceiling contraction on $H_{\mathrm{1w}}$):** *Let $G$ be any compact connected simple Lie group, $\beta_p \in [0, b]$, $B_e := \sum_{\text{1-layer temporal}}\beta_p$, $B_m := \sum_{\text{1-slice spatial}}\beta_p$, and $q_0 := 1 - e^{-2 B_e} \in [0, 1)$. For $d \ge 1$ and $L \ge 2$, let $Q_{d, L}(dz) \propto k_d(0, z) (T^{(L-1)d - 1} M^{-1})(z)\, dz$ be the free-end comparison law with mean curvature $u_{\mathrm{f}}(d) := \mathbb{E}_{Q_{d, L}}[u_d]$, and put $\lambda_{d, L} := \bigl(1 + (e^{2(B_m + B_e)} - 1) q_0^{(L-1)d - 1}\bigr)^{-1}$. If $\sup_{w \in \mathcal{W}_d} \mathcal{H}_{\mathrm{1w}, d, L}^{\mathrm{cut}}(w) \le x$, then*
   $$
   H_{\mathrm{1w}}(L d a, S; \beta) \le x - \lambda_{d, L}\left[x - \frac{L d}{n A}\bigl(u_{\mathrm{f}}(d) + e_{d, L}\bigr)\right]_+, \tag{4.3}
   $$
   *where $e_{d, L} = 0$ whenever $\mathcal{W}_d$ observes all gauge-invariant coordinates of $z$, and $e_{d, L} \le \frac{1}{4}(2 b n A + b^2 n^2 A^2)(e^{2(B_m+B_e)} - 1) q_0^{d + (L-1)d - 2}$ in general. At $d = 1, L = 2$, $u_{\mathrm{f}}(1) = 0$ identically for **every** compact connected simple group $G$, so $\sup_w \mathcal{H}_{\mathrm{1w}, 1, 2}^{\mathrm{cut}}(w) \le x$ ($x \ge 0$) implies*
   $$
   H_{\mathrm{1w}}(2 a, S; \beta) \le \bigl(1 - e^{-2(B_m + B_e)}\bigr) x. \tag{4.4}
   $$

*Proof.* (1) For $u \sim \mathcal{N}(0, \mathcal{S}_0^{-1})$, $\mathbb{E}[\frac{1}{2} u^T \mathcal{S}_0' u] = \frac{1}{2}\operatorname{Tr}(\mathcal{S}_0^{-1}\mathcal{S}_0') = \frac{1}{2}(\log\det\mathcal{S})'(0) = 0$ by evenness of $\det\mathcal{S}(E)$, and Wick's theorem gives $\operatorname{Var}(\frac{1}{2} u^T \mathcal{S}_0' u) = \frac{1}{4} \cdot 2 \operatorname{Tr}(\mathcal{S}_0^{-1}\mathcal{S}_0'\mathcal{S}_0^{-1}\mathcal{S}_0') = \frac{1}{2}\operatorname{Tr}((\mathcal{S}_0^{-1}\mathcal{S}_0')^2)$, while $\mathbb{E}[-\frac{1}{2} u^T \mathcal{S}_0'' u] = -\frac{1}{2}\operatorname{Tr}(\mathcal{S}_0^{-1}\mathcal{S}_0'')$. Differentiating $\frac{1}{2}\log\det\mathcal{S}(E)$ twice at $E = 0$ gives $-\mathcal{C}^{\mathrm{Gauss}} - \mathcal{V}^{\mathrm{Gauss}}$. Under $t_0 \mapsto t_0 + \delta t$, $\det\mathcal{S}_k(E) = \det\mathcal{S}_{k - q E \delta t}^{(0)}(E)$; for smooth decaying integrands $\int_{\mathbb{R}} g(k - q E \delta t, E)\, dk = \int_{\mathbb{R}} g(k, E)\, dk$ is independent of $\delta t$ for every $E$.

(2) Since $1 - t_\rho(U_p) \in [0, 2]$ for every unitary representation $\rho$, $e^{-2 B_e} \le C(U, W) \le 1$ and $e^{-B_m} \le M(U) \le 1$, so row 2071's backward kernel $P_r^v$ loses a fraction $e^{-2 B_e} = 1 - q_0$ of oscillation per time layer on any compact group $G$. With $l_1 := M^{-1}$, $l_{r+1} := T l_r$, and $R_r := l_r / k_r$ at $r = (L - 1) d$, $R_1(z) = \frac{1}{M(z)^2 C(U_0, z)} \in [1, e^{2(B_m + B_e)}]$, so $R_r \ge 1$ and $\operatorname{osc} R_r \le (e^{2(B_m + B_e)} - 1) q_0^{r-1}$, giving $P_{d, r} \ge \lambda_{d, L} Q_{d, L}$. Likewise $u_1(z) \in [-B_s - B_s^2, B_s]$ ($B_s \le b n A$) gives $\operatorname{osc} u_d \le (2 B_s + B_s^2) q_0^{d-1}$, bounding $|\mathbb{E}_{Q_{d,L}}[\mathbb{E}_{P_{d,r}}[u_d \mid w]] - u_{\mathrm{f}}(d)| \le e_{d, L}$ by Popoviciu's range-variance bound $\operatorname{Var}(X) \le \frac{1}{4}(\operatorname{osc} X)^2$ and Cauchy-Schwarz. Applying $\mathcal{H}_{\mathrm{1w}, d, L}^{\mathrm{cut}}(w) \le x$ on $P_{d, r} - \lambda_{d, L} Q_{d, L} \ge 0$ yields (4.3). At $d = 1, L = 2$ ($r = 1$), $\int k_1(\theta, z) M(z)^{-1}\, dz = \int C(U_\theta, z)\, dz$: for each fixed temporal field $\tau(0)$, every spatial link $z_{x,\mu} \in G$ on slice $1$ enters at most one temporal plaquette $t_\rho(U_\mu(0, x) \tau_{x+\hat{\mu}}(0) z_{x,\mu}^{-1} \tau_x(0)^{-1})$, whose Haar integral over $z_{x,\mu} \in G$ is bi-invariant and hence independent of $\theta$ for every compact group $G$. Thus $u_{\mathrm{f}}(1) = 0$, giving (4.4). $\square$

---

## 5. Dual-Sector Exit Decomposition (M4) and Anchor-Free Calibrated Consumer Bridge

### 5.1 Nonsinglet Control by $H_{\mathrm{1w}}$ and Four-Step Spectral Telescope for Neutral States (`PROVED`)

Row 2072 (`library/gap-exit-astra62.md`) proved on $\mathrm{SU}(2)$ cubes that $1 - p_{00} \le 2 H_{\mathrm{2w}}$ and noted that wall-singlet ($l = m = 0$) states carry zero Casimir. We combine Theorem 3.1 ($H_{\mathrm{1w}} = 2 H_{\mathrm{2w}}$) with an exact four-step reflection-positive spectral telescope on periodic four-tori for **every** compact connected simple Lie group $G$, isolating the exact second ingredient that controls neutral states and yields `CubicSeed`.

For any compact connected simple $G$ with faithful representation $\rho$ (no trivial summands) and homogeneous Wilson coupling $\beta \ge 0$, write $Z_\beta(L_1 \times L_2 \times L_3 \times L_4)$ for the untwisted periodic partition function and $\Phi_\beta(N; q) := q^4 \log Z_\beta(N^4) - \log Z_\beta((q N)^4)$. For each spatial three-torus $\Sigma \in \{\Sigma_0, \Sigma_1, \Sigma_2, \Sigma_3\}$ where
$$
\Sigma_0 := N^3, \quad \Sigma_1 := (q N) \times N^2, \quad \Sigma_2 := (q N)^2 \times N, \quad \Sigma_3 := (q N)^3, \tag{5.1}
$$
let $T_\Sigma = P_{\mathrm{inv}} M_s^{1/2} D_t M_s^{1/2} P_{\mathrm{inv}}$ be the periodic gauge-invariant unit-time transfer operator on $L^2(G^{\text{edges}(\Sigma)})$. By Schur orthogonality and tensor-power positivity of $t_\rho(g) = \frac{1}{2 d_\rho}(\chi_\rho(g) + \overline{\chi_\rho(g)})$ (`row 2072` §Compact connected simple groups), $D_t \ge 0$ is trace class, so $T_\Sigma$ is self-adjoint, positive semidefinite, and trace class with eigenvalues $\lambda_0(\Sigma) \ge \lambda_1(\Sigma) \ge \dots \ge 0$ ($\lambda_0(\Sigma) > 0$ since $\operatorname{Tr}(T_\Sigma) = Z_\beta(1 \times \Sigma) > 0$). Define the **spectral purity defect**
$$
\Theta_\beta(M; \Sigma) := \sum_{\alpha \ge 1} \left(\frac{\lambda_\alpha(\Sigma)}{\lambda_0(\Sigma)}\right)^M = \frac{Z_\beta(M \times \Sigma)}{\lambda_0(\Sigma)^M} - 1 \ge 0. \tag{5.2}
$$

**Theorem 5.1 (General-$G$ nonsinglet wall bound and four-step spectral purity exit, `PROVED`).** *Let $G$ be any compact connected simple Lie group with $c_* := \frac{c_{\mathrm{ad}}}{4 \dim\mathfrak{g}} > 0$ (`row 2072` eq. (10)), and $\beta \ge 0$.*
1. **(Anchor-free one-wall nonsinglet bound):** *On the cubic slab $[0, n]_t \times \mathbb{T}_n^3$ ($n \ge 3$), the wall-representation weights $p_{\pi, \sigma} \ge 0$ ($\sum_{\pi, \sigma \in \widehat{G}} p_{\pi, \sigma} = 1$) of the $s$-transfer operator $D_{\mathrm{wall}}$ satisfy*
   $$
   2 H_{\mathrm{1w}}(n a; \beta) = \sum_{\pi, \sigma \in \widehat{G}} p_{\pi, \sigma} (c_\pi + c_\sigma), \qquad
   1 - p_{\mathbf{1}, \mathbf{1}} \le \frac{2}{c_*} H_{\mathrm{1w}}(n a; \beta) \quad \bigl(\text{and } 1 - p_{00} \le H_{\mathrm{1w}}(n a; \beta) \text{ for } G = \mathrm{SU}(2)\bigr). \tag{5.3}
   $$
   *In particular, for six-orientation $\mathrm{SU}(2)$ Wilson weights $(\beta, \gamma)$ (`row 2072` eqs. (9), (13)–(15)), $H_{\mathrm{1w}}^{(\gamma)}(n a) \le \frac{1}{4}$ and $\gamma \le v_{\mathrm{paid}}(\beta, n)$ ($n \ge 4$) imply $\Phi_\gamma(4n; 256) \le \frac{1}{8} + 2^{-22} < \frac{255}{162}$.*
2. **(All-sector four-step telescope and time-doubling squaring on periodic four-tori):** *For every integer $N \ge 1$, $q \ge 2$, and $k \ge 1$:*
   $$
   \Theta_\beta(2^k n; \Sigma) \le \bigl(\Theta_\beta(n; \Sigma)\bigr)^{2^k}, \qquad
   0 \le \Phi_\beta(N; q) \le \sum_{r=0}^{3} q^{4 - r} \log\bigl(1 + \Theta_\beta(N; \Sigma_r)\bigr) \le \sum_{r=0}^{3} q^{4 - r} \, \Theta_\beta(N; \Sigma_r). \tag{5.4}
   $$
3. **(Explicit C12 exit thresholds covering neutral states):** *At $N = 4 n$ ($k = 2$ doublings $n \to 2n \to 4n$):*
   - *For $q = 256$: if $\Theta_\beta(n; \Sigma_r) \le \frac{1}{256}$ for $r \in \{0, 1, 2, 3\}$, then $\Phi_\beta(4n; 256) \le \frac{16843009}{16777216} < \frac{85}{54} = \frac{256 - 1}{162}$.*
   - *For $q = L^3$ with any integer $L \ge 13$ ($q \ge 2197$): if $\Theta_\beta(n; \Sigma_r) \le \frac{1}{q}$ for $r \in \{0, 1, 2, 3\}$, then $\Phi_\beta(4n; q) \le 1 + \frac{1}{q} + \frac{1}{q^2} + \frac{1}{q^3} < 2 < \frac{122}{9} \le \frac{q - 1}{162}$.*

*Proof.* (1) Combine Theorem 3.1(2) ($2 H_{\mathrm{1w}} = 4 H_{\mathrm{2w}}$) with row 2072 eq. (1) and `Compact connected simple groups` (`4 H_{2w} = \sum_{\pi,\sigma} p_{\pi,\sigma}(c_\pi + c_\sigma)$). For $(\pi, \sigma) \ne (\mathbf{1}, \mathbf{1})$, at least one label is nontrivial with $c_\pi \ge c_*$, giving $c_\pi + c_\sigma \ge c_*$ and (5.3); for $\mathrm{SU}(2)$, $l + m$ is even so $(l, m) \ne (0, 0)$ gives $c_l + c_m \ge 2$. Since $H_{\mathrm{1w}}^{(\gamma)}(n a) \le \frac{1}{4} \iff H_{\mathrm{2w}}^{(\gamma)}(n a) \le \frac{1}{8}$, row 2072's six-orientation bounds apply directly.

(2) For nonnegative numbers $x_\alpha := (\lambda_\alpha / \lambda_0)^n \ge 0$, $\sum_{\alpha \ge 1} x_\alpha^2 \le (\sum_{\alpha \ge 1} x_\alpha)^2$; induction on $k \ge 1$ proves the first inequality in (5.4). For any $\Sigma$ and $q \ge 1$, $\|y\|_{\ell^q} \le \|y\|_{\ell^1}$ applied to $y_\alpha := \lambda_\alpha(\Sigma)^N \ge 0$ gives $Z_\beta(q N \times \Sigma) = \sum_{\alpha \ge 0} y_\alpha^q \le (\sum_{\alpha \ge 0} y_\alpha)^q = Z_\beta(N \times \Sigma)^q$, so $q \log Z_\beta(N \times \Sigma) - \log Z_\beta(q N \times \Sigma) \ge 0$. Conversely, $Z_\beta(q N \times \Sigma) \ge \lambda_0(\Sigma)^{q N}$ and $Z_\beta(N \times \Sigma) = \lambda_0(\Sigma)^N(1 + \Theta_\beta(N; \Sigma))$, so
$$
0 \le q \log Z_\beta(N \times \Sigma) - \log Z_\beta(q N \times \Sigma) \le q \log\bigl(1 + \Theta_\beta(N; \Sigma)\bigr) \le q \, \Theta_\beta(N; \Sigma).
$$
By axis-permutation symmetry of $Z_\beta$, $\Phi_\beta(N; q)$ telescopes identically as
$$
\Phi_\beta(N; q) = \sum_{r=0}^{3} q^{3 - r} \Bigl[ q \log Z_\beta(N \times \Sigma_r) - \log Z_\beta(q N \times \Sigma_r) \Bigr],
$$
which gives (5.4).

(3) If $\Theta_\beta(n; \Sigma_r) \le \frac{1}{q}$, (5.4) at $N = 4 n = 2^2 n$ gives $\Theta_\beta(4n; \Sigma_r) \le q^{-4}$, so $\Phi_\beta(4n; q) \le \sum_{r=0}^3 q^{4-r} q^{-4} = 1 + q^{-1} + q^{-2} + q^{-3}$. At $q = 256$ this equals $\frac{256^3 + 256^2 + 256 + 1}{256^3} = \frac{16843009}{16777216} < \frac{85}{54}$ (since $16843009 \times 54 = 909522486 < 85 \times 16777216 = 1426063360$); for $q \ge 2197$, $1 + q^{-1} + q^{-2} + q^{-3} < 2 < \frac{2196}{162} = \frac{122}{9}$. $\square$

### 5.2 Complete Anchor-Free Calibrated Consumer Bridge (`PROVED`)

We now assemble Theorem 3.1(3) (exact anchor-free P3 start $\le \beta_K$) with the stopped one-wall slab recurrence along $\mathbb{T}_{R_{\mathrm{box}}}^3$ (`H-P4-1W`), landing at $m = J$ on the exact isotropic cube $[0, R_{\mathrm{box}}] \times \mathbb{T}_{R_{\mathrm{box}}}^3$ with **zero** anchor parameter, **zero** channel parameter $\gamma$, and **zero** spatial-period mismatch across the $J$ scale steps.

Fix $G = \mathrm{SU}(2)$ on the calibrated trajectory $\beta_K = \operatorname{betaAt}(L, M, K, g_0)$ along `Inputs L M g₀ K ν S` ($L \ge 13$ odd, $\lim_{j \to \infty}\frac{\beta_{K_j}}{K_j \log L} = g_1 = \frac{11}{3\pi^2}$, `PurIo.lean`). Preregister $q := L^3 \ge 2197 \ge 256$ and $\delta_{\mathrm{IR}} := \delta_{\mathrm{UV}} := \frac{q-1}{162}$ ($\delta_{\mathrm{IR}} + \delta_{\mathrm{UV}} = \frac{q-1}{81}$, **C12**). For $L_{\mathrm{step}} := L^{r_0}$ ($r_0 \in \mathbb{N}_{>0}$) and $J \ge 1$, set $N_{\mathrm{box}}(J) := L_{\mathrm{step}}^J$ and define the anchor-free one-wall scale sequence on $\mathbb{T}_{N_{\mathrm{box}}(J) a_{K_j}}^3$:
$$
\mathcal{K}_{j, J}(m) := H_{\mathrm{1w}}\!\bigl(L_{\mathrm{step}}^m a_{K_j},\; N_{\mathrm{box}}(J) a_{K_j};\; \beta_{K_j}\bigr) \qquad (m = 0, 1, \dots, J). \tag{5.5}
$$
Note that at $m = 0$, **Theorem 3.1(3) proves unconditionally $\mathcal{K}_{j, J}(0) \le \beta_{K_j}$ for all $j, J$**, and at $m = J$, $\mathcal{K}_{j, J}(J) = H_{\mathrm{1w}}\bigl(N_{\mathrm{box}}(J) a_{K_j}, N_{\mathrm{box}}(J) a_{K_j}; \beta_{K_j}\bigr)$ is the isotropic cubic one-wall stiffness.

- **Hypothesis `H-P4-1W` (Anchor-free band step, OPEN; C15 paid):** There exist $r_0 \in \mathbb{N}_{>0}$ ($L_{\mathrm{step}} = L^{r_0}$), $h_{\mathrm{exit}} > 0$, $\eta_0 \in (0, \frac{1}{3}]$, $J_0 \in \mathbb{N}_{>0}$, and $j_0 \in \mathbb{N}$ such that for every $j \ge j_0$, $J \ge J_0$, and $m \in \{1, \dots, J\}$,
  $$
  \mathcal{K}_{j, J}(m) \le \max\!\Bigl(h_{\mathrm{exit}},\; \mathcal{K}_{j, J}(m - 1) - \kappa_{\mathrm{net}} \log L_{\mathrm{step}}\Bigr), \qquad \kappa_{\mathrm{net}} := \left(\frac{2}{3} + \eta_0\right) g_1. \tag{5.6}
  $$
- **Hypothesis `H-M4-1W` (Isotropic one-wall cubic exit, OPEN):** There exist $C_{\mathrm{exit}} \in \mathbb{N}_{>0}$ and $j_1 \ge j_0$ such that for every $j \ge j_1$, if $H_{\mathrm{1w}}(N_{\mathrm{box}} a_{K_j}, N_{\mathrm{box}} a_{K_j}; \beta_{K_j}) \le h_{\mathrm{exit}}$, then every even integer $N \in [C_{\mathrm{exit}} N_{\mathrm{box}},\, C_{\mathrm{exit}} N_{\mathrm{box}} + 2 L^{K_j}]$ satisfies $\Phi_{\beta_{K_j}}(N; q) \le \frac{q - 1}{162}$ *(for example via row 2072's local oscillation (11) with $h_{\mathrm{exit}} = \frac{1}{4}$, or Theorem 5.1(3)'s $\Theta_{\beta_{K_j}}(n; \Sigma_r) \le \frac{1}{q}$ at $N = 4 n$)*.
- **Hypothesis `H-M2b` (`UV-RATE`, OPEN):** Row 2048 §4.4: $|\Phi_{K+1}(n_0) - \Phi_K(n_0)| \le C_U (n_0 L^{k_T})^4 L^{-2(K - k_T)}$ for all $K \ge k_T$ and $n_0 \in \mathbb{N}_{>0}$.

**Theorem 5.2 (Anchor-free P4 + M4 + M2b imply `CubicSeedAlong`, `HasMassGap`, and `HasUniqueVacuum`, `PROVED`).** *Assume `Inputs L M g₀ K ν S` ($L \ge 13$ odd) together with `H-P4-1W`, `H-M4-1W`, and `H-M2b`. Then there exists a fixed even integer $n_0 \ge 2$, chosen before all finer cutoffs (**C12**), such that $\Phi_{\beta_{K_j}}(n_0 L^{K_j}; L^3) \le \frac{L^3 - 1}{81}$ for all sufficiently large $j$, establishing `CubicSeedAlong L M g₀ n₀ (L^3) K`, `HasMassGap (centredOf S) (gapRate (2 * L^3 * n₀))`, and `HasUniqueVacuum (centredOf S)`.*

*Proof.* For each $j \ge j_1$, set $J_j := \max\bigl(J_0,\, \lceil \beta_{K_j} / (\kappa_{\mathrm{net}} \log L_{\mathrm{step}})\rceil\bigr)$ and $N_{\mathrm{box}, j} := L_{\mathrm{step}}^{J_j} \le \max\bigl(L_{\mathrm{step}}^{J_0},\, L_{\mathrm{step}} \exp(\beta_{K_j}/\kappa_{\mathrm{net}})\bigr)$. By Theorem 3.1(3), $\mathcal{K}_{j, J_j}(0) \le \beta_{K_j} \le \max(h_{\mathrm{exit}}, \beta_{K_j})$. Applying `H-P4-1W` inductively across $m = 1, \dots, J_j$ (`stoppedRecurrenceIter` in `BandP4.lean`) gives
$$
H_{\mathrm{1w}}\!\bigl(N_{\mathrm{box}, j} a_{K_j}, N_{\mathrm{box}, j} a_{K_j}; \beta_{K_j}\bigr) = \mathcal{K}_{j, J_j}(J_j) \le \max\!\Bigl(h_{\mathrm{exit}},\; \beta_{K_j} - J_j \kappa_{\mathrm{net}} \log L_{\mathrm{step}}\Bigr) = h_{\mathrm{exit}},
$$
since $J_j \kappa_{\mathrm{net}} \log L_{\mathrm{step}} \ge \beta_{K_j}$ makes the second argument $\le 0 < h_{\mathrm{exit}}$. Define $n_{0, j} := 2 \lceil C_{\mathrm{exit}} N_{\mathrm{box}, j} / (2 L^{K_j}) \rceil \in 2\mathbb{Z}_{>0}$, so $N_j := n_{0, j} L^{K_j} \in [C_{\mathrm{exit}} N_{\mathrm{box}, j},\, C_{\mathrm{exit}} N_{\mathrm{box}, j} + 2 L^{K_j}]$ and `H-M4-1W` gives $\Phi_{K_j}(n_{0, j}) \le \frac{q-1}{162}$. With $r := \frac{g_1}{\kappa_{\mathrm{net}}} = \frac{3}{2 + 3\eta_0}$ and $\varepsilon := \frac{9\eta_0}{4(2 + 3\eta_0)} > 0$, $4(r + \varepsilon) - 6 = -\frac{9\eta_0}{2 + 3\eta_0} =: -\sigma < 0$. Since $\frac{\beta_{K_j}}{K_j \log L} \to g_1$, $n_{0, j} \le C_1 L^{(r + \varepsilon - 1) K_j} + 2$ for large $j$, and summing `H-M2b` from $K_j$ to any $K \ge K_j$ gives $|\Phi_K(n_{0, j}) - \Phi_{K_j}(n_{0, j})| \le C_2 (L^{-\sigma K_j} + L^{-2 K_j}) \to 0$. Freezing $n_0 := n_{0, j_*}$ at one index $j_* \ge j_1$ ($K_{j_*} \ge k_T$) where $C_2(L^{-\sigma K_{j_*}} + L^{-2 K_{j_*}}) \le \frac{q-1}{162}$ yields $\Phi_{K_j}(n_0) \le \frac{q-1}{162} + \frac{q-1}{162} = \frac{q-1}{81}$ for every $j \ge j_*$. Applying `CubicSeed.massGap_of_cubic` (`ym4d-term/GapChain/CubicSeed.lean` line 205) finishes the proof. $\square$

---
## 6. Missing Band Lemma, Stop Analysis, Admissibility Audit, and Verification

### 6.1 Exact Statement of the Missing Band Lemma (`GUESSED`, Open)

With P3 (`Theorem 3.1(3)`), exact cross-wall decoupling (`Theorem 3.1(2)`), exact $L$-slab sewing (`Theorem 3.2`), continuum Frullani scaling (`Theorem 4.1`), dual-sector exit bounds (`Theorem 5.1`), and the anchor-free Form-A consumer bridge (`Theorem 5.2`) all proved, the entire engine leaf P4 reduces to one parameter-free finite-volume lattice inequality on the calibrated trajectory:

**Open Lemma `P4-1W-BAND` (Anchor-free one-wall $L$-slab sewing gain across the calibrated band).** *On the Sussman-Alpoge calibrated $\mathrm{SU}(2)$ trajectory $\beta_{K_j} = \operatorname{betaAt}(L, M, K_j, g_0)$ ($L \ge 13$ odd, $g_1 = \frac{11}{3\pi^2}$), there exist $r_0 \in \mathbb{N}_{>0}$ ($L_{\mathrm{step}} = L^{r_0}$), $h_{\mathrm{exit}} > 0$, $\eta_0 \in (0, \frac{1}{3}]$, $J_0 \in \mathbb{N}_{>0}$, and $j_0 \in \mathbb{N}$ such that for every $j \ge j_0$, every $J \ge J_0$, and every $m \in \{1, \dots, J\}$ ($d := L_{\mathrm{step}}^{m-1}$, $N_{\mathrm{box}} := L_{\mathrm{step}}^J$, spatial torus $\mathbb{T}_{N_{\mathrm{box}} a_{K_j}}^3$):*
1. *Whenever $H_{\mathrm{1w}}(d a_{K_j}, N_{\mathrm{box}} a_{K_j}; \beta_{K_j}) > h_{\mathrm{exit}} + (\frac{2}{3} + \eta_0) g_1 \log L_{\mathrm{step}}$, the zero-source interior cut measure $P_{d, (L_{\mathrm{step}} - 1)d}$ of (3.5) satisfies*
   $$
   \frac{d}{N_{\mathrm{box}}^3} \Bigl( u_d(\mathbf{1}; \beta_{K_j}) - L_{\mathrm{step}} \, \mathbb{E}_{z \sim P_{d, (L_{\mathrm{step}} - 1)d}}\bigl[u_d(z; \beta_{K_j})\bigr] \Bigr) \ge \left(\frac{2}{3} + \eta_0\right) g_1 \log L_{\mathrm{step}}; \tag{6.1}
   $$
2. *Whenever $H_{\mathrm{1w}}(d a_{K_j}, N_{\mathrm{box}} a_{K_j}; \beta_{K_j}) \le h_{\mathrm{exit}} + (\frac{2}{3} + \eta_0) g_1 \log L_{\mathrm{step}}$, $H_{\mathrm{1w}}(L_{\mathrm{step}} d a_{K_j}, N_{\mathrm{box}} a_{K_j}; \beta_{K_j}) \le h_{\mathrm{exit}}$.*

*(Alternative cubic step-scaling variant: replace the fixed spatial torus $N_{\mathrm{box}} a_{K_j}$ in (5.5) by the co-moving cube $H_{\mathrm{1w}}(L_{\mathrm{step}}^m a_{K_j}, L_{\mathrm{step}}^m a_{K_j}; \beta_{K_j})$; both variants share the exact anchor-free P3 bound $\le \beta_{K_j}$ at $m = 0$ and the exact isotropic endpoint at $m = J$.)*

### 6.2 Why Current Non-Perturbative Methods Stop at `P4-1W-BAND` (`ARGUED`)

1. **Doob / minorization contraction (`Theorem 4.2(2)`):** Equation (4.3) contracts any running ceiling whenever $P_{d, (L-1)d} \ge \lambda_{d, L} Q_{d, L}$. However, the microscopic layerwise minorization factor $1 - q_0 = e^{-2 B_e} = e^{-6 \beta N_{\mathrm{box}}^3}$ decays exponentially in spatial volume, so $\lambda_{d, L}$ becomes exponentially small once $d \ge 2$ and $N_{\mathrm{box}}$ grows. Replacing $Q_{d, L}$ by a multiscale trial measure requires controlling the Radon-Nikodym ratio $T^{(L-1)d}(z, \mathbf{1}) / k_d(0, z)$ on typical slices $z$ at order-one effective coupling, where no polymer expansion converges.
2. **Section-score / local Fisher isolation (`Theorem 2.2` and `Theorem 4.2(1)`):** Isolating $p = 0$ longitudinal section scores $J_{t,s}$ on moving internal planes incurs the $\Theta(b N_t^2)$ rough-pin start cost of Theorem 2.2(1), is capped per section at $10 b A$ independently of $d$ by Theorem 2.2(2), and misses the stationary-cut curvature contrast $\mathcal{C}_m$ that carries $100\%$ of $g_1(G)\log 2$ at $L = 2$ (Theorem 4.2(1)).
3. **Saddle / cumulant expansion of $u_d(z)$ under $P_{d, (L-1)d}$:** At weak effective coupling $H_{\mathrm{1w}}(d a) \gg 1$, $P_{d, (L-1)d}$ concentrates in a Gaussian neighborhood of the flat orbit of $\mathbf{1}$, and Theorem 4.1 gives the full decrement $g_1(G) \log L_{\mathrm{step}}$ with zero wall penalty. Once $H_{\mathrm{1w}}(d a)$ enters the order-one band $[h_{\mathrm{exit}}, y_{\mathrm{pert}}]$, rough non-abelian vortices and Gribov copies on slice $z$ give $O(1)$ non-Gaussian fourth-and-higher cumulants to $u_d(z) = -\partial_\theta^2 \log k_d(0, z)$, and no functional inequality (Brascamp-Lieb or Bakry-Emery) applies because $-\log k_d(0, z)$ is non-convex on $G^{3 N_{\mathrm{box}}^3}$.

### 6.3 Restatement Audit and Admissibility Checklist K1–K10 (`PROVED` / `ARGUED`)

- **Restatement standing of `P4-1W-BAND`: R1 (engine target, NOT R2 equivalent to the mass gap; `ARGUED`).** Unlike an unstepped endpoint bound $H_{\mathrm{1w}}(N_{\mathrm{box}} a) \le h_{\mathrm{exit}}$ or an unstepped purity bound $\Theta_\beta(n; \Sigma_r) \le \frac{1}{q}$ (both R2 if assumed directly at one infrared box), `P4-1W-BAND` asks for a scale-by-scale decrement down to a fixed positive threshold $h_{\mathrm{exit}} > 0$ with up to almost $\frac{1}{3} g_1$ loss per step. An asymptotically free gauge-matter theory whose infrared fixed point $g_*^2$ satisfies $0 < g_*^{-2} < h_{\mathrm{exit}}$ obeys `P4-1W-BAND` despite having zero mass gap (its running stiffness crosses below $h_{\mathrm{exit}}$ before stalling at $g_*^{-2}$, while `H-M4-1W` fails due to gapless neutral matter modes). Conversely, an IR fixed point with $g_*^{-2} > h_{\mathrm{exit}}$ violates (6.1) near $g_*^{-2}$.

| # | Requirement (`row 2048` §3.9) | How the anchor-free $H_{\mathrm{1w}}$ architecture meets it | Standing |
|---|---|---|---|
| K1 | Annealed: no supremum over pins or slab ends | $H_{\mathrm{1w}}(d a, S; \beta)$ has fixed smooth outer boundaries ($e^{-d a^2 E H}$ and $\mathbf{1}$) and integrates every interior slice $z$ with exact Gibbs law $P_{d, (L-1)d}$ in (3.6). | `PROVED` |
| K2 | Calibrated trajectory; excludes two-Wilson coexistence | Stated directly on $\beta_{K_j} = \operatorname{betaAt}(L, M, K_j, g_0)$ for the pure Wilson weight; two-Wilson coexistence weights (`row 1953`) stall at their transition and lie outside the hypothesis. | `PROVED` |
| K3 | Reads the Wilson weight quantitatively | Uses exact character-Casimir moments (`Theorem 5.1`), unit-slab unitary bound $\le \beta$ (`Theorem 3.1(3)`), and $g_1(G) = \frac{11 c_H}{24\pi^2}$ (`Theorem 4.1`). | `PROVED` |
| K4 | Centre-free (valid for $G_2, F_4, E_8$) | Theorems 3.1, 3.2, 4.1, 4.2, and 5.1 hold for every compact connected simple $G$ using only $\mathfrak{z}(\mathfrak{g}) = \{0\}$ and $c_H > 0$; no center twist or neutral projection enters. | `PROVED` |
| K5 | Fails for AF theory with IR fixed point above $h_{\mathrm{exit}}$ | Stalling at $g_*^{-2} > h_{\mathrm{exit}}$ forces $H_{\mathrm{1w}}(d a) - H_{\mathrm{1w}}(L d a) \to 0$, violating (6.1). | `ARGUED` |
| K6 | Uses positivity of the measure in the band | Theorems 3.1(3), 4.2(2), and 5.1 require positive Gibbs weights and trace-class positivity $T_\Sigma \ge 0$, $p_{\pi,\sigma} \ge 0$. | `PROVED` |
| K7 | Fails as a proof for 4D $\mathrm{U}(1)$ and 5D $\mathrm{SU}(2)$ | For 4D $\mathrm{U}(1)$, $\operatorname{ad}_H = 0 \implies c_H = 0, g_1 = 0$, and in the Coulomb phase $H_{\mathrm{1w}} \to \beta_{\mathrm{eff}}(\infty) > h_{\mathrm{exit}}$. For 5D $\mathrm{SU}(2)$, radial scaling gives power $h^{-1} - (Lh)^{-1}$ with zero $\log L$ (`row 2064` eq. (9)). | `CITED` / `PROVED` |
| K8 | Gain written as fraction of $g_1$ with threshold $> 2/3$ | Net rate $(\frac{2}{3} + \eta_0) g_1$ feeds `M2b`'s $L^{-2}$ carry with strict negative exponent $-\frac{9\eta_0}{2 + 3\eta_0} < 0$ (`Theorem 5.2`). | `PROVED` |
| K9 | Exact at order-one coupling; nothing numerical load-bearing | All theorems in Sections 2–5 are exact analytical or rational derivations; no Monte Carlo or floating-point output enters any proof. | `PROVED` |
| K10 | Not equivalent to parent; first estimate written out | Proves exact non-perturbative theorems (`Proposition 2.1`, `Theorem 2.2`, `Theorem 3.1`, `Theorem 3.2`, `Theorem 4.1`, `Theorem 4.2`, `Theorem 5.1`, `Theorem 5.2`) and resolves the unanchored factor-of-$2$ mismatch. | `PROVED` |

### 6.4 Replay Instructions and Verification Standing

All scripts and formal files are in `ym4d-p4-band-carbon/`:
- `ym4d-p4-band-carbon/verify_p4_band.py`: pure standard-library exact `fractions.Fraction` suite (`python3 -IB`, `OPENBLAS_NUM_THREADS=1`, runtime $< 1$ s, no sample arrays written):
  1. `PASS:Check1_MultiSlabWeylAndOneWall`: multi-slab Weyl identity $\frac{M^2 + 2}{6}$ for $1 \le M \le 40$ (`Proposition 2.1`) and $H_{\mathrm{1w}} = 2 H_{\mathrm{2w}}$ chain rule (`Theorem 3.1`).
  2. `PASS:Check2_RoughPinMagneticInflation`: exact rational reconstruction of row 2067's spanning-tree + discrete-Poisson + Cayley transverse frame $k_y = C(\xi_y - \xi_0)$ on $\mathbb{Z}_{p_1} \times \mathbb{Z}_{p_2}$ for all $2 \le p_1, p_2 \le 6$, confirming $k_y \in \operatorname{span}_{\mathbb{Q}}(\mathbf{1}, j)$, plaquette holonomies $\pm j$, $\frac{1}{A}\sum_e |Q_e^\perp|^2 \ge \frac{1}{12}$, and coefficient $\frac{(N_t - 1)(N_t - 2)}{36}$ for $3 \le N_t \le 32$ (`Theorem 2.2`).
  3. `PASS:Check3_OneWallSewingAndGaussianSplit`: exact $L$-slab classical voltage-divider cancellation for $L \in \{2, 3, 4, 5, 13\}$ (`Theorem 3.2`) and exact $2 \times 2$ rational matrix jet check of $\mathcal{V}^{\mathrm{Gauss}} + \mathcal{C}^{\mathrm{Gauss}}$ time-origin invariance (`Theorem 4.2(1)`).
  4. `PASS:Check4_FrullaniZeroWallLossMargins`: exact rational Frullani bounds $> \frac{4199}{4928}$ at $m = 0$ (margin $\frac{2741}{14784} > \frac{11}{60}$) and $> \frac{9127}{9856} > \frac{37}{40}$ at $m = 1$ (margin $\frac{7669}{29568} > \frac{1}{4}$), plus geometric telescoping across $L \in \{2, 3, 13\}$ (`Theorem 4.1`).
  5. `PASS:Check5_DualSectorExitAndC12Carry`: four-step spectral purity telescope $\frac{16843009}{16777216} < \frac{85}{54}$ at $q = 256$ and $< 2 < \frac{122}{9}$ at $q = 13^3 = 2197$ (`Theorem 5.1`), plus Form-A carry exponents (`Theorem 5.2`).
- `ym4d-p4-band-carbon/BandP4.lean`: written for **Lean 4.36.0** (`import Init` only, `set_option autoImplicit false`, explicit binder types, `Int.ofNat`, zero `native_decide`), containing nine theorems (`multiSlabWeylAndOneWall`, `roughPinMagneticInflation`, `evenRowPlaquetteCount`, `frullaniZeroWallLossBounds`, `dualSectorExitAndCarry`, `maxInt_spec`, `stoppedRecurrenceStep`, `stoppedRecurrenceIter`, `c12EvenSide`) with `#print axioms` on each.
- `ym4d-p4-band-carbon/replay.sh` and `ym4d-p4-band-carbon/replay.txt`: `sh ym4d-p4-band-carbon/replay.sh` passes all five exact Python suites (`TOTAL: PASS=5 FAIL=0`) and records that Lean 4.36.0 kernel replay is pending on the Mac mini. Nothing here is called Lean-checked until that replay runs.

---

## 7. Summary

1. **Audit of prior formulations (`PROVED` by hand):**
   - **Proposition 2.1** generalizes row 2068 Proposition 2.1 to $M$-slab unanchored periodic stacks ($\lim_{\beta\to\infty}\beta^{-1} h_d^{\mathrm{unanch}}(w_{\mathrm{cl}}) = \frac{M^2 + 2}{6}$, cross-checked against row 2072's $\mathrm{SU}(2)$ Bessel series at $M = 1$) and shows that a single-line temporal anchor admits punctured Weyl configurations of total action $\le 12 \beta$.
   - **Theorem 2.2** proves via Schatten-$n$ singular-value majorization that row 2071's full-face starting ceiling blows up at rough pins as $\sup_{w_0} h_0^F(w_0) \ge \frac{b(N_t-1)(N_t-2)}{36}$ for all $b > 0$, while each section score obeys $\mathbb{E}[J_{t,s}^2 \mid y] \le 10 b A$ independently of $d$.
2. **Anchor-free whole-band monotone and consumer architecture (`PROVED` by hand for every compact connected simple $G$):**
   - **Theorem 3.1** proves exact cross-wall decoupling $\partial_{\theta_-}\partial_{\theta_+} W(0, 0) = 0$ and the all-coupling identity $H_{\mathrm{1w}}(\Lambda; \beta) = 2 H_{\mathrm{2w}}(\Lambda; \beta)$ (explaining why unanchored two-wall stiffness runs at only $\frac{1}{2} g_1 \log L < \frac{2}{3} g_1 \log L$ while $H_{\mathrm{1w}}$ recovers the full $g_1 \log L$ slope with exact anchor-free P3 bound $H_{\mathrm{1w}}(a, S; \beta) \le b$).
   - **Theorem 3.2** proves the exact stationary-cut $L$-slab sewing identity $H_{\mathrm{1w}}(d a, S) - H_{\mathrm{1w}}(L d a, S) = \frac{d}{n A}\bigl(u_d(\mathbf{1}) - L \mathbb{E}_{P_{d, (L-1)d}}[u_d]\bigr)$.
   - **Theorem 4.1** proves via Frullani radial scaling that $H_{\mathrm{1w}}^{\mathrm{Gauss}}(h) - H_{\mathrm{1w}}^{\mathrm{Gauss}}(L h)$ achieves $100\%$ of $g_1(G)\log L$ as $h \Lambda_{\mathrm{UV}} \to \infty$ with zero finite-wall loss (fraction $> \frac{9127}{9856} > \frac{37}{40}$ already at the second dyadic step $m = 1$). **Theorem 4.2** proves time-origin shift invariance of $\mathcal{V}^{\mathrm{Gauss}} + \mathcal{C}^{\mathrm{Gauss}}$ and the general-$G$ Doob running-ceiling contraction on $H_{\mathrm{1w}}$.
   - **Theorem 5.1** addresses row 2072's neutral-state exit gap for every compact connected simple $G$ by combining $1 - p_{\mathbf{1},\mathbf{1}} \le \frac{2}{c_*} H_{\mathrm{1w}}$ with an exact four-step reflection-positive spectral purity telescope $\Phi_\beta(N; q) \le \sum_{r=0}^3 q^{4-r}\Theta_\beta(N; \Sigma_r)$ ($\Theta_\beta(n; \Sigma_r) \le \frac{1}{256} \implies \Phi_\beta(4n; 256) \le \frac{16843009}{16777216} < \frac{255}{162}$). **Theorem 5.2** proves the complete anchor-free C12/C15 bridge into `CubicSeed.massGap_of_cubic`.
3. **Still open:** `Lemma P4-1W-BAND` (order-one $L$-slab sewing gain (6.1) on the calibrated trajectory), the isotropic exit `H-M4-1W`, `H-M2b` (`UV-RATE`), and the Clay Yang-Mills mass gap.

RESULT: Row 2078 (Carbon, author only, unchecked; P4 on the calibrated band and the Clay Yang-Mills mass gap remain OPEN). PROVED by hand: Proposition 2.1 (multi-slab Weyl classical limit (M^2 + 2)/6 on unanchored stacks and 12*beta punctured-defect bound on single-line anchors); Theorem 2.2 (all-coupling rough-pin blowup sup h_0^F >= b*(N_t - 1)*(N_t - 2)/36 refuting b_K + O(1) full-face P3 start, and d-independent section ceiling E[J_{t,s}^2 | y] <= 10*b*A); Theorem 3.1 (exact all-coupling cross-wall decoupling and H_1w = 2*H_2w for every compact connected simple G, restoring full g_1*log(L) slope from (1/2)*g_1*log(L) with exact anchor-free P3 bound H_1w(a, S; beta) <= b); Theorem 3.2 (exact stationary-cut L-slab sewing identity for H_1w); Theorem 4.1 (Frullani scaling giving 100% of g_1(G)*log(L) with zero continuum wall loss, fraction > 9127/9856 at m = 1); Theorem 4.2 (Gaussian variance-concavity shift split and general-G running-ceiling contraction with u_f(1) = 0); Theorem 5.1 (general-G nonsinglet bound 1 - p_{1,1} <= (2/c_*)*H_1w and four-step periodic spectral purity telescope Theta <= 1/256 => Phi(4n; 256) <= 16843009/16777216 < 255/162); Theorem 5.2 (anchor-free C12/C15 Form-A bridge into Theorem CUB). Isolated parameter-free open obligation Lemma P4-1W-BAND (eq. (6.1)). Exact Python checks PASS=5 FAIL=0 (`ym4d-p4-band-carbon/verify_p4_band.py`); Lean 4.36.0 `Init` file `ym4d-p4-band-carbon/BandP4.lean` written (9 theorems, no native_decide), Mac mini kernel replay pending.
