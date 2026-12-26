# Row 1764 (`gap-largen-fgtyp-neon`): Refutation of `(FG-typ)` and `(FG)` for $SU(N)$ at Large Rank by $\mathbb{Z}_N$ Center-Winding Metastability

**Task metadata**
- Model / runner: Gemini 4 Neon (xhigh), laptop agy
- Commit pin: `e4b7c6f33`
- Ladder / rung: `LANGEVIN`, rung `LV5b` (reads `library/ladders/LANGEVIN.md`, `library/gap-purity-crux-card.md`, `library/gap-largen-lv5-fable.md` [row 1746], and `library/gap-largen-lv5-fable-check-astra62.md` [check 1759])
- Research-stage working state. No scientific or audit status is granted here.
- Claim labels: `PROVED` (written in full here), `CITED` (exact reference; `UNVERIFIED` if not directly checked), `ARGUED`, `GUESSED`.

## 0. Plan and Summary of Findings

The task asks to solve rung `LV5b`: fix $\lambda \in [1, 2]$, $L = 2$, and a stiff kernel $a > 0$; either give finitely many explicit tests on $V$ (and in an annealed version on $U$) defining a good set $G$ with an explicit uniform Poincaré lower bound $\gamma(V) \ge \gamma_f > 0$ on $G$ for all $N \ge N_0$ and all volumes, or prove that no such finite test set exists.

**Main outcome: `(FG-typ)` and `(FG)` are REFUTED for $SU(N)$ at large rank.** No non-empty good set $G$ exists for stiff finite kernels $a > a_0(\lambda)$, and no set $G$ of non-vanishing $\mu'$-measure exists for any finite kernel $a \ge 7/5$ at any $\lambda > 0$. The mechanism is **$\mathbb{Z}_N$ center-winding metastability** forced by $\det(U_e) = 1$ ($\operatorname{Tr}(\mathfrak{su}(N)) = 0$): on a single coarse link $c_0$, the integer winding number $W(V_{c_0}^* W_{c_0}(U)) = \frac{1}{2\pi}\sum_{k=1}^N \theta_k \in \mathbb{Z}$ shifts by $\pm 1$ under a single-link center multiplication $U_{e_0} \mapsto e^{\pm 2\pi i / N} U_{e_0}$ at an action cost of only $O(1)$ (uniform in $N$ and volume), while its continuous $SU(N)$ gradient vanishes identically unless an eigenvalue enters an arc around $-1$, an event of probability $\le C e^{-\kappa N}$.

Summary of proved results (all written in full below):

1. **Lemma CW and Lemma WIND-GEN (`PROVED`, §2):** Construct an explicit smooth $2\pi$-periodic odd cutoff $g_\varepsilon$ with $g_\varepsilon(\theta) = \theta$ on $[-\pi+\varepsilon, \pi-\varepsilon]$ and $|g_\varepsilon'(\theta)-1| \le 1 + 8\pi/\varepsilon$. Because every $X \in \mathfrak{su}(N)$ is traceless, $W_\varepsilon(Y) = \frac{1}{2\pi}\operatorname{Tr}(g_\varepsilon(Y))$ has zero gradient whenever no eigenvalue of $Y$ lies within $\varepsilon$ of $-1$. For any word $Y(U)$ of length $\ell$ whose single-link center shift $T_{e_0}^{\pm 1}$ satisfies $\Psi(T_{e_0} U) + \Psi(T_{e_0}^{-1} U) - 2\Psi(U) \ge -2\alpha$, the test function $H(U) = \cos(\pi W_\varepsilon(Y(U)))$ obeys
   $$\gamma(\nu) \le \ell \, e^\alpha \left(1 + \frac{8\pi}{\varepsilon}\right)^2 \nu(Y \in B_\varepsilon)$$
   whenever $\nu(Y \in B_{2\varepsilon}) \le 1/2$ and $N \ge \lceil 2\pi/\varepsilon \rceil$.
2. **Lemma TAIL (`PROVED`, §3):** Elementary Fubini + deterministic rank-1 $SU(N)$ shift bound (no random-matrix or Riemann–Hilbert imports) for $\nu_{a,B}(dY) \propto \exp(N\operatorname{Re}\operatorname{Tr}(Y(aI_N + B))) dY$ with $\|B\|_{\mathrm{op}} \le \beta_0$:
   $$\nu_{a,B}(B_{2\varepsilon}) \le 2 s^2 e^{\pi^2(a+\beta_0)} \exp\!\left(-2N\big[a((1-s^2)\cos(2\varepsilon)-s^2) - \beta_0 - \log(1/s)\big]\right).$$
3. **Theorem 1 — Every-background collapse for stiff finite kernels (`PROVED`, §4.1):** For every $\lambda > 0$, $L \ge 1$, $M = LM' \ge 3$, and every finite $a > 0$ with $\Delta_1(a,\lambda) := a - \frac{1}{2} - \frac{1}{2}\log(4a) - \frac{12}{\lambda} > 0$ (in particular, for every $\lambda \in [1,2]$ and every $a \ge \frac{12}{\lambda} + 3$, hence $a \ge 15$ on all of $[1,2]$ and $a \ge 9$ at $\lambda = 2$), there exist explicit $C_1'(a,\lambda,L)$ and $N_1(a,\lambda)$ such that for **every** $V \in SU(N)^{E(\Lambda')}$, every $M'$ with $LM' \ge 3$, and every $N \ge N_1$,
   $$\gamma(V) \le C_1' \, e^{-\Delta_1 N}.$$
   Hence $\sup_V \gamma(V) \to 0$ exponentially in $N$. No non-empty good set $G$ exists, by finitely many tests on $V$ or by any other rule.
4. **Theorem 2 — Typical-background collapse for all finite kernels $a \ge 7/5$ (`PROVED`, §4.2):** Using the exact marginal law $\rho_a$ of $V_{c_0}^* W_{c_0}(U)$ under the joint law $\hat\mu$, for **every** $\lambda > 0$, $L \ge 1$, $M = LM' \ge 3$, and every $a > 1/2$ with $\Delta_0(a) := a - \frac{1}{2} - \frac{1}{2}\log(4a) > 0$ (which holds for all $a \ge 7/5 = 1.4$, proved by rational arithmetic; also for $a \ge 67/50$), there exist explicit $C_2'(a,\lambda,L)$ and $N_2(a)$ such that for all $N \ge N_2$ and all $M'$,
   $$\mu'\!\left\{V : \gamma(V) \le C_2' \, e^{-\Delta_0 N / 2}\right\} \ge 1 - e^{-\Delta_0 N / 2}.$$
   Hence `(FG)` of row 1746 §7.1 fails for every $a \ge 7/5$ and every $\lambda > 0$ (even in the strong-coupling window $\lambda > 256/3$). No set $G$ with $\limsup_{N\to\infty}\mu'(G) > 0$ satisfies `(FG-typ)`.
5. **Theorem 3 — Conditional gauge-invariant collapse for all $a \in [0, +\infty]$, including the hard kernel and pure Wilson theory (`PROVED`, §4.3):** Applying Lemma WIND-GEN to a single fine plaquette $U_{p_*}$ containing a non-coarse link $e_*$ gives, for every $\lambda > 0$, every $a \in [0, +\infty]$, every $V$, every $L \ge 2$, every $M = LM' \ge 3$, and every $N \ge \lceil 2\pi/\varepsilon \rceil$ with $\mu_V(U_{p_*} \in B_{2\varepsilon}) \le 1/2$,
   $$\gamma(V) \le \gamma_{\mathrm{gauge}}(V) \le 4 e^{24\pi^2/\lambda}\left(1 + \frac{8\pi}{\varepsilon}\right)^2 \mu_V(U_{p_*} \in B_\varepsilon).$$
   Thus even for the hard kernel $a = +\infty$ or pure Wilson theory $a = 0$, any regime where a single fine plaquette develops a spectral gap at $-1$ with $\mu_V(U_{p_*} \in B_\varepsilon) \to 0$ forces the fully gauge-invariant Poincaré constant $\gamma_{\mathrm{gauge}}(V) \to 0$. Proving $\mu_V(U_{p_*} \in B_\varepsilon) \to 0$ at $\lambda \in [1,2]$ for $a = 0$ or $a = +\infty$ remains open here (`ARGUED`).
6. **Theorem 4 — Annealed obstruction for tests on $(U, V)$ (`PROVED`, §5):** Any annealed event $\Omega_V \subset SU(N)^{E(\Lambda)}$ with $\mu_V(\Omega_V^c) \le \frac{1}{16} e^{-2\pi^2(a+12/\lambda)}$ still suffers the exact same exponential collapse of $\gamma(\mu_V(\cdot \mid \Omega_V))$. Any small-field spectral test set $\Omega_\eta(V) = \{\max_p\|1-U_p\|_{\mathrm{op}} \le \eta,\ \max_c\|1-V_c^*W_c\|_{\mathrm{op}} \le \eta\}$ with $\eta \in (0,2)$ that contains a configuration at margin $\eta - 2\pi/N$ is disconnected for $N > 2\pi/\eta$, so $\gamma(\mu_V(\cdot \mid \Omega_\eta(V))) = 0$. Conversely, any annealed test that pins $W(V_c^* W_c(U)) = 0$ on all coarse links has $\mu_V$-probability at most $\exp(-q_*(a,\lambda) M'^4)$, exponentially small in volume.
7. **Lemma R-cond and Proposition P11 (`PROVED`, §6):** Two exact supplements directly answering check 1759. Lemma R-cond upgrades row 1746's Lemma R to a conditional one-link bound uniform in $V$, $U_{-\mathcal{I}}$, and $a \in [0,+\infty]$: for $\eta < \sqrt{2\lambda'/(24+\lambda')}$, the global small-field set $\{\max_p\|1-U_p\|_{\mathrm{op}} \le \eta\}$ has $\mu_V$-probability $\le e^{-q_N(\lambda,\eta) M'^4}$ and a positive density of disjoint stars fails with probability $\ge 1 - e^{-q_N M'^4/8}$. Proposition P11 shows that the odd 2D plane $P_{11} = \{y_3=1, y_4=1\}$ is completely decoupled from all coarse lines, so Bakry–Émery with $Q = E$ fails on $\mu_V$ for all $\lambda \le 48$, every $V$, every $N \ge 2$, and every $a \in [0,+\infty]$.
8. **Twins, Purity Campaign Audit, and Novelty (§7–§8):** Every proof step is checked against its compact $U(1)$, $SU(2)$, and $U(N)$ twins and across dimensions $d \in \{2,3,4,5\}$. The center-winding obstruction is specific to $SU(N)$ at large $N$: it is void for $U(1)$, $U(N)$, and $SU(2)$, and kinematic in dimension. Comparison against `library/open-registry.md`, `library/ladders/LANGEVIN.md`, row 1746, and check 1759 confirms no prior record of this obstruction on file.

---

## 1. Exact Setup and Notation

We match row 1746 (`library/gap-largen-lv5-fable.md` §3.1) and check 1759 (`library/gap-largen-lv5-fable-check-astra62.md` §1) verbatim.

- **Lattices.** Fix dimension $d = 4$, block factor $L \ge 1$ (target case $L = 2$), coarse side $M' \ge 1$ with fine side $M := LM' \ge 3$ (for $L = 2$, $M' \ge 2$ and $M \ge 4$). Let $\Lambda := (\mathbb{Z}/M\mathbb{Z})^4$ be the fine periodic torus with oriented edge set $E(\Lambda)$ ($|E(\Lambda)| = 4M^4$) and unoriented plaquette set $P(\Lambda)$ ($|P(\Lambda)| = 6M^4$). Let $\Lambda' := (L\mathbb{Z}/M\mathbb{Z})^4 \cong (\mathbb{Z}/M'\mathbb{Z})^4$ be the coarse torus with coarse link set $E(\Lambda')$, $n_c := |E(\Lambda')| = 4M'^4$. Because $M \ge 3$, every fine link $e \in E(\Lambda)$ belongs to exactly $6$ distinct fine plaquettes, and every fine plaquette contains $e$ at most once.
- **Coarse paths.** For a coarse link $c = (x, x + Le_\mu) \in E(\Lambda')$, let $e_1(c), \dots, e_L(c)$ be the $L$ consecutive fine links along the straight segment from $x$ to $x + Le_\mu$, and put $W_c(U) := U_{e_1(c)} U_{e_2(c)} \cdots U_{e_L(c)} \in SU(N)$. Distinct coarse links have pairwise disjoint fine-link sets.
- **Group, traces, and metric.** Let $N \ge 2$, $\tau(A) := \frac{1}{N}\operatorname{Tr}(A)$, $\|A\|_{\mathrm{HS}}^2 := \operatorname{Tr}(A^* A)$, $|A|^2 := \tau(A^* A)$, and $\|A\|_{\mathrm{op}}$ be the spectral (operator) norm on $\mathbb{C}^{N \times N}$. Equip $\mathfrak{su}(N) = \{X \in \mathbb{C}^{N \times N} : X^* = -X,\ \operatorname{Tr}(X) = 0\}$ with the bi-invariant link inner product
  $$\langle X, Y \rangle := -N \operatorname{Tr}(XY) = N \operatorname{Tr}(X^* Y) = N^2 \operatorname{Re}\tau(X^* Y), \qquad \|X\|_{\mathrm{metric}}^2 := N \|X\|_{\mathrm{HS}}^2 = N^2 |X|^2.$$
  Equip $SU(N)^{E(\Lambda)}$ with the product Riemannian metric and normalized Haar measure $dU = \prod_{e \in E(\Lambda)} dU_e$. For $F \in C^\infty(SU(N)^{E(\Lambda)}, \mathbb{R})$, $|\nabla_U F(U)|^2 = \sum_{e \in E(\Lambda)} |\nabla_e F(U)|^2$ is the squared Riemannian gradient norm in this product metric.
- **Laws.** Fix $\lambda > 0$ and $a > 0$. The Wilson log-density is $\Phi(U) := \frac{2N}{\lambda} \sum_{p \in P(\Lambda)} \operatorname{Re}\operatorname{Tr}(U_p)$. The Wilson law is $\mu(dU) = Z_\Phi^{-1} e^{\Phi(U)} dU$. The single-matrix Gross–Witten density on $SU(N)$ is
  $$\rho_a(d\xi) := \frac{1}{z_a} e^{a N \operatorname{Re}\operatorname{Tr}(\xi)} d\xi, \qquad z_a := \int_{SU(N)} e^{a N \operatorname{Re}\operatorname{Tr}(\xi)} d\xi.$$
  The joint law on $SU(N)^{E(\Lambda)} \times SU(N)^{E(\Lambda')}$ is
  $$\hat\mu(dU, dV) := \mu(dU) \, z_a^{-n_c} \exp\!\left(a N \sum_{c \in E(\Lambda')} \operatorname{Re}\operatorname{Tr}\!\left(V_c^* W_c(U)\right)\right) dV.$$
  Its coarse marginal is $\mu'(dV)$, and its conditional law given $V \in SU(N)^{E(\Lambda')}$ is $\mu_V(dU) = Z_V^{-1} e^{\Psi_V(U)} dU$, where
  $$\Psi_V(U) := \Phi(U) + a N \sum_{c \in E(\Lambda')} \operatorname{Re}\operatorname{Tr}\!\left(V_c^* W_c(U)\right).$$
  The hard-kernel limit $a = +\infty$ is the conditional law of $\mu$ on the submanifold $\{U \in SU(N)^{E(\Lambda)} : W_c(U) = V_c\ \forall c \in E(\Lambda')\}$.
- **Poincaré constant.** For any probability measure $\nu$ on $SU(N)^{E(\Lambda)}$,
  $$\gamma(\nu) := \inf \left\{ \frac{\int |\nabla_U F|^2 \, d\nu}{\operatorname{Var}_\nu(F)} : F \in C^\infty(SU(N)^{E(\Lambda)}, \mathbb{R}),\ \operatorname{Var}_\nu(F) > 0 \right\},$$
  and $\gamma(V) := \gamma(\mu_V)$. Write $\gamma_{\mathrm{gauge}}(V)$ for the infimum over smooth $F$ that are invariant under all fine gauge transformations $U_{(x,y)} \mapsto g_x U_{(x,y)} g_y^{-1}$, $g \in SU(N)^\Lambda$; trivially $\gamma(V) \le \gamma_{\mathrm{gauge}}(V)$.

---

## 2. The Smooth Center-Winding Observable and Master Inequality

### 2.1 Explicit cutoff and spectral winding functional (`PROVED`)

Define $\phi : \mathbb{R} \to [0, \infty)$ by $\phi(u) := \exp(-1/(u(1-u)))$ for $u \in (0, 1)$ and $\phi(u) := 0$ for $u \notin (0, 1)$. Put $I_0 := \int_0^1 \phi(u) \, du$ and
$$\chi(t) := 1 - \frac{1}{I_0} \int_0^t \phi(u) \, du \qquad (t \in \mathbb{R}).$$

**Claim 2.1 (`PROVED`).** $\chi \in C^\infty(\mathbb{R})$, $\chi(t) = 1$ for $t \le 0$, $\chi(t) = 0$ for $t \ge 1$, $\chi(t) \in [0, 1]$ everywhere, and $0 \le -\chi'(t) \le 8$ for all $t \in \mathbb{R}$.

*Proof.* Since $\phi \in C^\infty(\mathbb{R})$ is non-negative and supported on $[0, 1]$, $\chi$ is smooth, decreasing, equal to $1$ on $(-\infty, 0]$, and equal to $0$ on $[1, \infty)$. On $(0, 1)$, $u(1-u) \le 1/4$, so $\phi(u) \le e^{-4}$. On $[1/4, 3/4]$ (length $1/2$), $u(1-u) \ge 3/16$, so $\phi(u) \ge e^{-16/3}$ and therefore $I_0 \ge \frac{1}{2} e^{-16/3}$. Hence for every $t \in \mathbb{R}$,
$$0 \le -\chi'(t) = \frac{\phi(t)}{I_0} \le \frac{e^{-4}}{\frac{1}{2} e^{-16/3}} = 2 e^{4/3}.$$
Since $e < 11/4$, we have $e^4 < (11/4)^4 = 14641/256 < 64 = 4^3$, so $e^{4/3} < 4$ and $2 e^{4/3} < 8$. $\square$

Fix $\varepsilon \in (0, \pi/4)$. Define $g_\varepsilon : [-\pi, \pi] \to \mathbb{R}$ by
$$g_\varepsilon(\theta) := \theta \cdot \chi\!\left(\frac{|\theta| - (\pi - \varepsilon)}{\varepsilon}\right),$$
and extend $g_\varepsilon$ to $\mathbb{R}$ by $2\pi$-periodicity. Because $\chi$ vanishes to all orders at $t = 1$, $g_\varepsilon$ and all its derivatives vanish at $\theta = \pm \pi$, so $g_\varepsilon \in C^\infty(\mathbb{R})$ is $2\pi$-periodic and odd. For $|\theta| \le \pi - \varepsilon$, $g_\varepsilon(\theta) = \theta$ and $g_\varepsilon'(\theta) = 1$. For $\theta \in (\pi - \varepsilon, \pi)$ (and by evenness of $g_\varepsilon'$ on $(-\pi, -\pi + \varepsilon)$),
$$g_\varepsilon'(\theta) - 1 = \Big(\chi\!\left(\tfrac{\theta - (\pi-\varepsilon)}{\varepsilon}\right) - 1\Big) + \frac{\theta}{\varepsilon} \chi'\!\left(\tfrac{\theta - (\pi-\varepsilon)}{\varepsilon}\right),$$
so Claim 2.1 gives
$$\big|g_\varepsilon'(\theta) - 1\big| \le 1 + \frac{8\pi}{\varepsilon} \qquad \forall \theta \in \mathbb{R}. \tag{2.1}$$

For any $Y \in SU(N)$, write its eigenvalues as $e^{i\theta_1(Y)}, \dots, e^{i\theta_N(Y)}$ with principal angles $\theta_k(Y) \in (-\pi, \pi]$. Define the cut-neighborhood event
$$B_\varepsilon := \big\{Y \in SU(N) : \exists k \in \{1, \dots, N\} \text{ with } |\theta_k(Y)| > \pi - \varepsilon\big\}$$
and the smooth center-winding functional
$$W_\varepsilon(Y) := \frac{1}{2\pi} \operatorname{Tr}\!\left(g_\varepsilon(Y)\right) = \frac{1}{2\pi} \sum_{k=1}^N g_\varepsilon(\theta_k(Y)).$$

### 2.2 Lemma CW: properties of $W_\varepsilon$ (`PROVED`)

Let $N \ge 2$ and $\varepsilon \in (0, \pi/4)$. Let $z := e^{2\pi i / N} I_N \in Z(SU(N))$.

1. **(Smoothness and derivative.)** $W_\varepsilon \in C^\infty(SU(N), \mathbb{R})$, and for every $Y \in SU(N)$ and $X \in \mathfrak{su}(N)$,
   $$D_X W_\varepsilon(Y) := \left.\frac{d}{dt}\right|_{t=0} W_\varepsilon(Y e^{tX}) = \frac{1}{2\pi} \operatorname{Tr}\!\left(-i\big(g_\varepsilon'(Y) - I_N\big) X\right). \tag{2.2}$$
2. **(Gradient bound.)** In the link metric $\langle X_1, X_2 \rangle = -N\operatorname{Tr}(X_1 X_2)$ on $\mathfrak{su}(N)$,
   $$|\nabla_Y W_\varepsilon(Y)|^2 \le \frac{1}{4\pi^2 N} \sum_{k=1}^N \big(g_\varepsilon'(\theta_k(Y)) - 1\big)^2 \le \frac{1}{4\pi^2}\left(1 + \frac{8\pi}{\varepsilon}\right)^2 \mathbf{1}_{B_\varepsilon}(Y). \tag{2.3}$$
   In particular, $\nabla_Y W_\varepsilon(Y) = 0$ identically on $SU(N) \setminus B_\varepsilon$.
3. **(Integrality off $B_\varepsilon$.)** For every $Y \in SU(N) \setminus B_\varepsilon$, $W_\varepsilon(Y) = \frac{1}{2\pi}\sum_{k=1}^N \theta_k(Y) \in \mathbb{Z}$.
4. **(Center-shift equivariance.)** If $N \ge \lceil 2\pi/\varepsilon \rceil$ and $Y \in SU(N) \setminus B_{2\varepsilon}$, then $z^{\pm 1} Y \in SU(N) \setminus B_\varepsilon$ and
   $$W_\varepsilon(z^{\pm 1} Y) = W_\varepsilon(Y) \pm 1. \tag{2.4}$$

*Proof.* (1) Since $g_\varepsilon \in C^\infty(\mathbb{R})$ is $2\pi$-periodic, its Fourier series $g_\varepsilon(\theta) = \sum_{m \in \mathbb{Z}} \hat g_m e^{im\theta}$ converges absolutely together with all termwise derivatives. Hence $W_\varepsilon(Y) = \frac{1}{2\pi}\sum_{m \in \mathbb{Z}} \hat g_m \operatorname{Tr}(Y^m)$ is $C^\infty$ on $U(N)$ and $SU(N)$. Differentiating $Y(t) = Y e^{tX}$ term by term using $\left.\frac{d}{dt}\right|_{t=0}\operatorname{Tr}(Y(t)^m) = m\operatorname{Tr}(Y^m X)$ and $g_\varepsilon'(\theta) = \sum_{m\in\mathbb{Z}} i m \hat g_m e^{im\theta}$ gives
$$D_X W_\varepsilon(Y) = \frac{1}{2\pi}\sum_{m\in\mathbb{Z}} m \hat g_m \operatorname{Tr}(Y^m X) = \frac{1}{2\pi}\operatorname{Tr}\!\left(-i g_\varepsilon'(Y) X\right).$$
Because $X \in \mathfrak{su}(N)$ has $\operatorname{Tr}(X) = 0$, we have $\operatorname{Tr}(-i I_N X) = 0$, proving (2.2).

(2) Let $X \in \mathfrak{su}(N)$ have $\|X\|_{\mathrm{metric}} = 1$, so $\operatorname{Tr}(X^* X) = 1/N$. Since $g_\varepsilon'(Y) - I_N$ is Hermitian, Hilbert–Schmidt Cauchy–Schwarz applied to (2.2) yields
$$|D_X W_\varepsilon(Y)|^2 \le \frac{1}{4\pi^2} \operatorname{Tr}\!\left((g_\varepsilon'(Y) - I_N)^2\right) \operatorname{Tr}(X^* X) = \frac{1}{4\pi^2 N} \sum_{k=1}^N \big(g_\varepsilon'(\theta_k(Y)) - 1\big)^2.$$
For $|\theta_k(Y)| \le \pi - \varepsilon$, $g_\varepsilon'(\theta_k(Y)) - 1 = 0$; for $|\theta_k(Y)| > \pi - \varepsilon$, (2.1) bounds $(g_\varepsilon'(\theta_k(Y)) - 1)^2 \le (1 + 8\pi/\varepsilon)^2$. Taking the supremum over unit $X$ gives (2.3).

(3) On $SU(N) \setminus B_\varepsilon$, every $\theta_k(Y) \in [-\pi + \varepsilon, \pi - \varepsilon]$, so $g_\varepsilon(\theta_k(Y)) = \theta_k(Y)$. Since $\exp(2\pi i W_\varepsilon(Y)) = \prod_{k=1}^N e^{i\theta_k(Y)} = \det(Y) = 1$, $W_\varepsilon(Y) \in \mathbb{Z}$.

(4) If $Y \in SU(N) \setminus B_{2\varepsilon}$ and $N \ge 2\pi/\varepsilon$, then $|\theta_k(Y)| \le \pi - 2\varepsilon$ and $2\pi/N \le \varepsilon$, so every shifted angle $\theta_k(Y) \pm 2\pi/N$ lies in $[-\pi + \varepsilon, \pi - \varepsilon]$. Thus no angle crosses $\pm \pi$, the principal angles of $z^{\pm 1} Y$ are exactly $\theta_k(Y) \pm 2\pi/N$, $z^{\pm 1} Y \in SU(N) \setminus B_\varepsilon$, and
$$W_\varepsilon(z^{\pm 1} Y) = \frac{1}{2\pi} \sum_{k=1}^N \left(\theta_k(Y) \pm \frac{2\pi}{N}\right) = W_\varepsilon(Y) \pm 1. \qquad \square$$

### 2.3 Lemma WIND-GEN: master center-winding Poincaré bound (`PROVED`)

Let $\nu(dU) = Z^{-1} e^{\Psi(U)} dU$ be a smooth positive probability measure on $SU(N)^{E(\Lambda)}$ (or a conditional measure on a measurable subset; see Theorem 4 for the restricted case). Let $Y : SU(N)^{E(\Lambda)} \to SU(N)$ be a link-word of length $\ell \ge 1$ of the form $Y(U) = A_0 U_{e_1}^{s_1} A_1 \cdots U_{e_\ell}^{s_\ell} A_\ell$, where $e_1, \dots, e_\ell \in E(\Lambda)$ are pairwise distinct links, $s_r \in \{+1, -1\}$, and $A_0, \dots, A_\ell \in SU(N)$ are fixed. Suppose one link $e_0 \in \{e_1, \dots, e_\ell\}$ has the single-link center shift $T_{e_0}^{\pm 1}(U)$ (multiplying $U_{e_0}$ by $z^{\pm 1}$ and fixing all other links) satisfying:
- **(a)** $Y(T_{e_0}^{\pm 1}(U)) = z^{\pm s} Y(U)$ with $s \in \{+1, -1\}$;
- **(b)** there exists $\alpha \ge 0$ such that for all $U \in SU(N)^{E(\Lambda)}$,
  $$\Psi(T_{e_0}^{+1}(U)) + \Psi(T_{e_0}^{-1}(U)) - 2\Psi(U) \ge -2\alpha. \tag{2.5}$$

Put $H(U) := \cos(\pi W_\varepsilon(Y(U))) \in [-1, 1]$. Then for every $\varepsilon \in (0, \pi/4)$ and every $N \ge \lceil 2\pi/\varepsilon \rceil$:
1. **(Dirichlet energy.)**
   $$\int |\nabla_U H|^2 \, d\nu \le \frac{\ell}{4}\left(1 + \frac{8\pi}{\varepsilon}\right)^2 \nu(Y \in B_\varepsilon). \tag{2.6}$$
2. **(Center-shift comparison.)** For every measurable $E \subset SU(N)^{E(\Lambda)}$,
   $$\frac{1}{2}\Big(\nu(T_{e_0}(E)) + \nu(T_{e_0}^{-1}(E))\Big) \ge e^{-\alpha} \nu(E). \tag{2.7}$$
3. **(Poincaré upper bound.)** If $\nu(Y \in B_{2\varepsilon}) \le 1/2$, then $\operatorname{Var}_\nu(H) \ge \frac{1}{4} e^{-\alpha}$ and
   $$\gamma(\nu) \le \ell \, e^\alpha \left(1 + \frac{8\pi}{\varepsilon}\right)^2 \nu(Y \in B_\varepsilon). \tag{2.8}$$

*Proof.* (1) For any tangent $v = (v_e)$ on $SU(N)^{E(\Lambda)}$, only $v_{e_1}, \dots, v_{e_\ell}$ enter $Y(U)$. Transporting each $v_{e_r}$ across the unitaries to the right of $Y$ yields $Y(t) = Y \exp(t \sum_{r=1}^\ell \tilde v_r + O(t^2))$, where $\tilde v_r \in \mathfrak{su}(N)$ satisfies $\|\tilde v_r\|_{\mathrm{metric}} = \|v_{e_r}\|_{\mathrm{metric}}$ by bi-invariance. By Cauchy–Schwarz, $\|\sum_{r=1}^\ell \tilde v_r\|_{\mathrm{metric}}^2 \le \ell \sum_{r=1}^\ell \|v_{e_r}\|_{\mathrm{metric}}^2 \le \ell \|v\|_{\mathrm{metric}}^2$. By the chain rule and $|\sin(\pi W_\varepsilon)| \le 1$,
$$|\nabla_U H(U)|^2 \le \ell \pi^2 |\nabla_Y W_\varepsilon(Y(U))|^2 \le \frac{\ell}{4}\left(1 + \frac{8\pi}{\varepsilon}\right)^2 \mathbf{1}_{B_\varepsilon}(Y(U)),$$
using (2.3). Integrating against $\nu$ gives (2.6).

(2) Both $T_{e_0}$ and $T_{e_0}^{-1}$ preserve Haar measure $dU$. By the arithmetic–geometric mean inequality $\frac{1}{2}(e^x + e^y) \ge e^{(x+y)/2}$ and (2.5),
$$\frac{1}{2}\Big(\nu(T_{e_0}(E)) + \nu(T_{e_0}^{-1}(E))\Big) = \frac{1}{Z}\int_E e^{\Psi(U)} \cdot \frac{1}{2}\!\left(e^{\Psi(T_{e_0} U) - \Psi(U)} + e^{\Psi(T_{e_0}^{-1} U) - \Psi(U)}\right) dU \ge e^{-\alpha} \nu(E).$$

(3) Partition $\{Y \notin B_{2\varepsilon}\} = A_{\mathrm{even}} \sqcup A_{\mathrm{odd}}$, where $A_{\mathrm{even}} := \{Y \notin B_{2\varepsilon} : W_\varepsilon(Y) \in 2\mathbb{Z}\}$ and $A_{\mathrm{odd}} := \{Y \notin B_{2\varepsilon} : W_\varepsilon(Y) \in 2\mathbb{Z} + 1\}$. By Lemma CW(3), $H = +1$ on $A_{\mathrm{even}}$ and $H = -1$ on $A_{\mathrm{odd}}$. Since $\nu(A_{\mathrm{even}}) + \nu(A_{\mathrm{odd}}) = 1 - \nu(Y \in B_{2\varepsilon}) \ge 1/2$, at least one of these sets has measure $\ge 1/4$. Without loss of generality assume $\nu(A_{\mathrm{even}}) \ge 1/4$, so $p_+ := \nu(H = +1) \ge 1/4$. By hypothesis (a) and Lemma CW(4), both $T_{e_0}(A_{\mathrm{even}})$ and $T_{e_0}^{-1}(A_{\mathrm{even}})$ lie in $\{Y \notin B_\varepsilon : W_\varepsilon(Y) \in 2\mathbb{Z}+1\} \subset \{H = -1\}$. Applying (2.7) to $E = A_{\mathrm{even}}$ gives $p_- := \nu(H = -1) \ge e^{-\alpha} \nu(A_{\mathrm{even}}) \ge \frac{1}{4} e^{-\alpha}$. (If instead $\nu(A_{\mathrm{odd}}) \ge 1/4$, the roles of $p_+$ and $p_-$ swap.) Because $\{H = +1\}$ and $\{H = -1\}$ are disjoint, $p_+ + p_- \le 1$, and
$$\operatorname{Var}_\nu(H) = \inf_{m \in \mathbb{R}} \mathbb{E}_\nu[(H - m)^2] \ge \inf_{m \in \mathbb{R}}\big(p_+(1-m)^2 + p_-(-1-m)^2\big) = \frac{4 p_+ p_-}{p_+ + p_-} \ge 4 p_+ p_- \ge \frac{1}{4} e^{-\alpha}.$$
Dividing (2.6) by $\operatorname{Var}_\nu(H) \ge \frac{1}{4} e^{-\alpha}$ yields (2.8). $\square$

---

## 3. Elementary Tail Bound at $-1$ (Lemma TAIL)

**Lemma TAIL (`PROVED`).** Fix $N \ge 2$, $a > 0$, $\beta_0 \ge 0$, and any matrix $B \in \mathbb{C}^{N \times N}$ with $\|B\|_{\mathrm{op}} \le \beta_0$. Let
$$\nu_{a, B}(dY) := \frac{1}{Z_{a,B}} \exp\!\left(\Psi_{a,B}(Y)\right) dY, \qquad \Psi_{a,B}(Y) := N \operatorname{Re}\operatorname{Tr}\!\left(Y(a I_N + B)\right)$$
on $SU(N)$. Then for every $\varepsilon \in (0, \pi/4)$ and every $s \in (0, 1)$,
$$\nu_{a,B}(B_{2\varepsilon}) \le 2 s^2 e^{\pi^2(a + \beta_0)} \exp\!\left(-2N\Big[a\big((1-s^2)\cos(2\varepsilon) - s^2\big) - \beta_0 - \log(1/s)\Big]\right). \tag{3.1}$$
In particular, if $a > 1/2$ and $\Delta := a - \frac{1}{2} - \frac{1}{2}\log(4a) - \beta_0 > 0$, then setting $s := (4a)^{-1/2} \in (0, 1)$ and $\varepsilon := \min\!\left(\frac{1}{4}, \sqrt{\frac{\Delta}{4a}}\right) \in (0, \pi/4)$ gives
$$\nu_{a,B}(B_{2\varepsilon}) \le \frac{1}{2a} e^{\pi^2(a + \beta_0)} e^{-\Delta N} \qquad \forall N \ge 2. \tag{3.2}$$

*Proof.* **Step 1 (Sphere probability).** Let $w$ be uniformly distributed on the unit sphere $S^{2N-1} \subset \mathbb{C}^N$, and fix any unit vector $v_1 \in S^{2N-1}$. We prove $\Pr_w(|\langle w, v_1 \rangle|^2 \ge 1 - s^2) = s^{2N-2}$. By unitary invariance, take $v_1 = e_1$ and write $w = Z / \|Z\|_2$, where $Z = (Z_1, \dots, Z_N)$ has i.i.d. standard complex Gaussian coordinates $Z_j = X_j + i Y_j$ ($X_j, Y_j \sim \mathcal{N}(0, 1/2)$ i.i.d.). Then $U := |Z_1|^2 \sim \mathrm{Exp}(1)$ and $V := \sum_{j=2}^N |Z_j|^2 \sim \mathrm{Gamma}(N-1, 1)$ are independent. Integrating $U$ first gives
$$\Pr_w\!\left(|\langle w, e_1 \rangle|^2 \ge 1 - s^2\right) = \Pr\!\left(U \ge \frac{1-s^2}{s^2} V\right) = \mathbb{E}_V\!\left[\exp\!\left(-\frac{1-s^2}{s^2} V\right)\right] = \left(1 + \frac{1-s^2}{s^2}\right)^{-(N-1)} = s^{2N-2}. \tag{3.3}$$

**Step 2 (Orthogonality).** Let $Y \in B_{2\varepsilon}$. Pick a unit eigenvector $v_1$ of $Y$ with $Y v_1 = e^{i\theta_1} v_1$ and $|\theta_1| > \pi - 2\varepsilon$, so $-\cos\theta_1 > \cos(2\varepsilon) > 0$. For any $w \in S^{2N-1}$ with $|\langle w, v_1 \rangle|^2 \ge 1 - s^2$, decompose $w = \alpha v_1 + \beta u$, where $\alpha = \langle v_1, w \rangle$, $u \perp v_1$, $\|u\|_2 = 1$, $|\alpha|^2 \ge 1 - s^2$, and $|\beta|^2 = 1 - |\alpha|^2 \le s^2$. Since $Y$ is unitary and $Y v_1 = e^{i\theta_1} v_1$, we have $\langle v_1, Y u \rangle = e^{i\theta_1} \langle Y v_1, Y u \rangle = 0$ and $\langle u, Y v_1 \rangle = 0$. Therefore $\langle w, Y w \rangle = |\alpha|^2 e^{i\theta_1} + |\beta|^2 \langle u, Y u \rangle$, and since $|\operatorname{Re}\langle u, Y u \rangle| \le 1$,
$$-\operatorname{Re}\langle w, Y w \rangle = |\alpha|^2(-\cos\theta_1) - |\beta|^2\operatorname{Re}\langle u, Y u \rangle \ge (1 - s^2)\cos(2\varepsilon) - s^2. \tag{3.4}$$

**Step 3 (Deterministic rank-1 $SU(N)$ shift).** For fixed $w \in S^{2N-1}$ and $\sigma \in \{+1, -1\}$, put $P_w := w w^*$, $Q_w := I_N - P_w$, $M := a I_N + B$, and
$$D_w^{(\sigma)} := -P_w + e^{i \sigma \pi / (N-1)} Q_w.$$
Then $D_w^{(\sigma)}$ is unitary with $\det(D_w^{(\sigma)}) = (-1)(e^{i\sigma\pi/(N-1)})^{N-1} = (-1)(-1) = 1$, so $D_w^{(\sigma)} \in SU(N)$. Define the measurable set
$$E_{w,\sigma} := \Big\{Y \in SU(N) : -\operatorname{Re}\langle w, Y w \rangle \ge (1-s^2)\cos(2\varepsilon) - s^2,\quad -\sigma \operatorname{Im}\operatorname{Tr}(Q_w Y M) \ge 0\Big\}.$$
Expand $D_w^{(\sigma)} - I_N = -2 P_w + (e^{i\sigma\pi/(N-1)} - 1) Q_w$. For every $Y \in E_{w,\sigma}$,
$$\begin{aligned}
\Psi_{a,B}(D_w^{(\sigma)} Y) - \Psi_{a,B}(Y)
&= -2N \operatorname{Re}\langle w, Y M w \rangle - N\!\left(1 - \cos\frac{\pi}{N-1}\right)\operatorname{Re}\operatorname{Tr}(Q_w Y M) \\
&\quad - \sigma N \sin\!\left(\frac{\pi}{N-1}\right)\operatorname{Im}\operatorname{Tr}(Q_w Y M).
\end{aligned}$$
Bound the three terms separately:
- First term: $-2N\operatorname{Re}\langle w, Y(aI_N + B) w \rangle = -2aN\operatorname{Re}\langle w, Yw \rangle - 2N\operatorname{Re}\langle Y^* w, B w \rangle \ge 2aN((1-s^2)\cos(2\varepsilon)-s^2) - 2N\beta_0$, because $\|Y^* w\|_2 = \|w\|_2 = 1$ and $\|B\|_{\mathrm{op}} \le \beta_0$.
- Second term: $\operatorname{rank}(Q_w) = N - 1$ and $\|Y\|_{\mathrm{op}} = 1$ imply $|\operatorname{Re}\operatorname{Tr}(Q_w Y M)| \le (N-1)\|M\|_{\mathrm{op}} \le (N-1)(a+\beta_0)$. Since $1 - \cos x \le x^2/2$ and $N/(2(N-1)) \le 1$ for all $N \ge 2$,
  $$-N\!\left(1 - \cos\frac{\pi}{N-1}\right)\operatorname{Re}\operatorname{Tr}(Q_w Y M) \ge -N \cdot \frac{\pi^2}{2(N-1)^2} \cdot (N-1)(a+\beta_0) \ge -\pi^2(a+\beta_0).$$
- Third term: for all $N \ge 2$, $\pi/(N-1) \in (0, \pi]$, so $\sin(\pi/(N-1)) \ge 0$; hence $-\sigma N\sin(\pi/(N-1))\operatorname{Im}\operatorname{Tr}(Q_w Y M) \ge 0$ on $E_{w,\sigma}$.

Combining the three terms, every $Y \in E_{w,\sigma}$ obeys $\Psi_{a,B}(D_w^{(\sigma)} Y) - \Psi_{a,B}(Y) \ge \Gamma$, where $\Gamma := 2N[a((1-s^2)\cos(2\varepsilon)-s^2) - \beta_0] - \pi^2(a+\beta_0)$. Because $D_w^{(\sigma)} \in SU(N)$ is independent of $Y$, left-invariance of Haar measure $dY$ gives
$$\nu_{a,B}(E_{w,\sigma}) = \frac{1}{Z_{a,B}}\int_{E_{w,\sigma}} e^{\Psi_{a,B}(Y)} dY \le e^{-\Gamma} \frac{1}{Z_{a,B}}\int_{E_{w,\sigma}} e^{\Psi_{a,B}(D_w^{(\sigma)} Y)} dY = e^{-\Gamma} \nu_{a,B}(D_w^{(\sigma)} E_{w,\sigma}) \le e^{-\Gamma}. \tag{3.5}$$

**Step 4 (Tonelli / Fubini).** For every $Y \in B_{2\varepsilon}$ and every $w \in S^{2N-1}$ with $|\langle w, v_1 \rangle|^2 \ge 1 - s^2$, (3.4) holds and at least one of $\sigma \in \{+1, -1\}$ satisfies $-\sigma\operatorname{Im}\operatorname{Tr}(Q_w Y M) \ge 0$, so $Y \in E_{w,+} \cup E_{w,-}$. By (3.3),
$$s^{2N-2} \mathbf{1}_{B_{2\varepsilon}}(Y) \le \mathbb{E}_{w \in S^{2N-1}}\!\left[\mathbf{1}_{E_{w,+}}(Y) + \mathbf{1}_{E_{w,-}}(Y)\right] \qquad \forall Y \in SU(N).$$
Integrating against $\nu_{a,B}(dY)$, applying Tonelli's theorem, and substituting (3.5) yields
$$s^{2N-2} \nu_{a,B}(B_{2\varepsilon}) \le \mathbb{E}_w\!\left[\nu_{a,B}(E_{w,+}) + \nu_{a,B}(E_{w,-})\right] \le 2 e^{-\Gamma}.$$
Dividing by $s^{2N-2} = s^{-2} e^{-2N\log(1/s)}$ proves (3.1).

**Step 5 (Specialization (3.2)).** Assume $a > 1/2$ and $\Delta = a - \frac{1}{2} - \frac{1}{2}\log(4a) - \beta_0 > 0$. Then $s = (4a)^{-1/2} \in (0, 1/\sqrt{2}) \subset (0, 1)$, $2 s^2 = 1/(2a)$, and $\log(1/s) = \frac{1}{2}\log(4a)$. Using $\cos(2\varepsilon) \ge 1 - 2\varepsilon^2$,
$$(1-s^2)\cos(2\varepsilon) - s^2 \ge (1-s^2)(1 - 2\varepsilon^2) - s^2 = 1 - 2s^2 - 2\varepsilon^2 + 2s^2\varepsilon^2 \ge 1 - 2s^2 - 2\varepsilon^2.$$
Multiplying by $a$ and subtracting $\beta_0 + \log(1/s)$ gives
$$a\big((1-s^2)\cos(2\varepsilon) - s^2\big) - \beta_0 - \log(1/s) \ge a - \frac{1}{2} - 2a\varepsilon^2 - \beta_0 - \frac{1}{2}\log(4a) = \Delta - 2a\varepsilon^2.$$
Since $\varepsilon = \min(1/4, \sqrt{\Delta/(4a)}) \in (0, \pi/4)$, we have $2a\varepsilon^2 \le \Delta/2$, so the exponent in (3.1) is at least $2N(\Delta/2) = \Delta N$, giving (3.2). $\square$

---

## 4. Refutation of `(FG-typ)` and `(FG)` for $SU(N)$

### 4.1 Theorem 1: Every-background collapse for stiff finite kernels (`PROVED`)

Fix $\lambda > 0$, $L \ge 1$, and any finite kernel strength $a > 1/2$ satisfying
$$\Delta_1(a, \lambda) := a - \frac{1}{2} - \frac{1}{2}\log(4a) - \frac{12}{\lambda} > 0. \tag{4.1}$$
Set $\varepsilon_1 := \min\!\left(\frac{1}{4}, \sqrt{\frac{\Delta_1}{4a}}\right)$, $C_1 := \frac{1}{2a} e^{\pi^2(a + 12/\lambda)}$, and
$$N_1(a, \lambda) := \max\!\left(\left\lceil \frac{2\pi}{\varepsilon_1} \right\rceil,\ \left\lceil \frac{1}{\Delta_1}\log(2 C_1) \right\rceil\right).$$
Then for **every** $N \ge N_1(a, \lambda)$, **every** torus side $M = LM' \ge 3$, and **every** coarse background $V \in SU(N)^{E(\Lambda')}$,
$$\gamma(V) \le L \, e^{2\pi^2(a + 12/\lambda)}\left(1 + \frac{8\pi}{\varepsilon_1}\right)^2 C_1 \, e^{-\Delta_1 N}. \tag{4.2}$$

**Explicit window for $\lambda \in [1, 2]$ (`PROVED`).** Condition (4.1) holds for every $\lambda \in [1, 2]$ and every $a \ge \frac{12}{\lambda} + 3$ (in particular, for every $a \ge 15$ across all $\lambda \in [1, 2]$, and for every $a \ge 9$ at $\lambda = 2$).

*Proof of the explicit window.* On $[1/2, \infty)$, the derivative of $a \mapsto a - \frac{1}{2}\log(4a)$ is $1 - \frac{1}{2a} > 0$, so $\Delta_1(a, \lambda)$ increases strictly in $a$. At $a_*(\lambda) := \frac{12}{\lambda} + 3 \in [9, 15]$ for $\lambda \in [1, 2]$, we have $4 a_*(\lambda) \le 60$. Since $e > 5/2$, $e^5 > (5/2)^5 = 3125/32 > 60$, so $\log(4 a_*(\lambda)) \le \log 60 < 5$ and therefore
$$\Delta_1(a_*(\lambda), \lambda) = 3 - \frac{1}{2} - \frac{1}{2}\log(4 a_*(\lambda)) > \frac{5}{2} - \frac{5}{2} = 0.$$
By monotonicity, $\Delta_1(a, \lambda) > 0$ for all $a \ge \frac{12}{\lambda} + 3$. $\square$

*Proof of Theorem 1.* Fix any coarse link $c_0 \in E(\Lambda')$, let $e_0 := e_L(c_0)$ be its last fine link, and set $Y(U) := V_{c_0}^* W_{c_0}(U) = V_{c_0}^* U_{e_1(c_0)} \cdots U_{e_L(c_0)}$.

**Step 1 (Verify Lemma WIND-GEN).** $Y(U)$ is a word of length $\ell = L$ in $L$ distinct fine links, and $Y(T_{e_0}^{\pm 1}(U)) = z^{\pm 1} Y(U)$. Under $T_{e_0}^{\pm 1}$, only the single coarse term $c_0$ and the $6$ distinct fine plaquettes $p \ni e_0$ (each containing $e_0$ once, as $M \ge 3$) change. Reorienting each $p \ni e_0$ so that $U_{e_0}$ enters with power $+1$ (using $\operatorname{Re}\operatorname{Tr}(U_p^{-1}) = \operatorname{Re}\operatorname{Tr}(U_p)$), put $M_{e_0}(U, V) := a V_{c_0}^* W_{c_0}(U) + \frac{2}{\lambda} \sum_{p \ni e_0} U_p(U)$. Because $e^{2\pi i / N} + e^{-2\pi i / N} - 2 = -2(1 - \cos(2\pi/N))$ is real,
$$\frac{\Psi_V(T_{e_0} U) + \Psi_V(T_{e_0}^{-1} U) - 2\Psi_V(U)}{2} = -N\!\left(1 - \cos\frac{2\pi}{N}\right)\operatorname{Re}\operatorname{Tr}(M_{e_0}(U, V)).$$
Since $V_{c_0}^* W_{c_0}$ and the six $U_p$ are unitary, $\operatorname{Re}\operatorname{Tr}(M_{e_0}) \le (a + 12/\lambda)N$. Using $1 - \cos(2\pi/N) \le 2\pi^2/N^2$ (note that if $\operatorname{Re}\operatorname{Tr}(M_{e_0}) < 0$, the right-hand side is positive), we obtain (2.5) with
$$\alpha := 2\pi^2\!\left(a + \frac{12}{\lambda}\right). \tag{4.3}$$

**Step 2 (Bound $\mu_V(Y \in B_{2\varepsilon_1})$ conditionally on $U_{-e_0}$).** Fix $V$ and all links $U_{-e_0} = (U_e)_{e \ne e_0}$. Write $A_{\mathrm{pre}} := V_{c_0}^* U_{e_1(c_0)} \cdots U_{e_{L-1}(c_0)} \in SU(N)$ (equal to $V_{c_0}^*$ if $L = 1$), so $Y = A_{\mathrm{pre}} U_{e_0}$ and $U_{e_0} = A_{\mathrm{pre}}^* Y$. Each of the $6$ plaquettes $p \ni e_0$ has the form $U_p = U_{e_0} S_p$ with $S_p \in SU(N)$ depending only on $U_{-e_0}$, so $\operatorname{Re}\operatorname{Tr}(U_p) = \operatorname{Re}\operatorname{Tr}(Y \tilde S_p)$ with $\tilde S_p := S_p A_{\mathrm{pre}}^* \in SU(N)$. Put $B := \frac{2}{\lambda}\sum_{p \ni e_0} \tilde S_p$; then $B$ depends only on $(U_{-e_0}, V)$ and satisfies $\|B\|_{\mathrm{op}} \le 12/\lambda$. By Haar invariance of $U_{e_0} \mapsto A_{\mathrm{pre}} U_{e_0}$, the conditional law of $Y$ under $\mu_V$ given $U_{-e_0}$ is exactly $\nu_{a, B}$. Applying Lemma TAIL (3.2) with $\beta_0 = 12/\lambda$ gives
$$\mu_V(Y \in B_{2\varepsilon_1} \mid U_{-e_0}) \le C_1 e^{-\Delta_1 N}$$
for every $U_{-e_0}$ and every $V$. Integrating over $U_{-e_0}$ yields $\mu_V(Y \in B_{2\varepsilon_1}) \le C_1 e^{-\Delta_1 N}$.

**Step 3 (Conclude).** For $N \ge N_1(a, \lambda)$, we have $N \ge \lceil 2\pi/\varepsilon_1 \rceil$ and $\mu_V(Y \in B_{2\varepsilon_1}) \le C_1 e^{-\Delta_1 N} \le 1/2$. Since $B_{\varepsilon_1} \subset B_{2\varepsilon_1}$, Lemma WIND-GEN (2.8) with $\ell = L$ and $\alpha$ from (4.3) proves (4.2). $\square$

**Corollary 1.1 (`PROVED`).** Under condition (4.1) (in particular, for every $\lambda \in [1, 2]$, $L = 2$, and every stiff kernel $a \ge \frac{12}{\lambda} + 3$), $\sup_{V \in SU(N)^{E(\Lambda')}} \gamma(V) \le C_1' e^{-\Delta_1 N} \to 0$ as $N \to \infty$, even at fixed volume $M' = 2$. Hence **no non-empty good set $G \subset SU(N)^{E(\Lambda')}$** — defined by finitely many tests on $V$ or by any other rule — satisfies `(FG-typ)`.

### 4.2 Theorem 2: Typical-background collapse for all finite kernels $a \ge 7/5$ (`PROVED`)

Fix **any** $\lambda > 0$, **any** $L \ge 1$, and **any** finite $a > 1/2$ satisfying
$$\Delta_0(a) := a - \frac{1}{2} - \frac{1}{2}\log(4a) > 0. \tag{4.4}$$
Set $\varepsilon_0 := \min\!\left(\frac{1}{4}, \sqrt{\frac{\Delta_0}{4a}}\right)$, $C_0 := \frac{1}{2a} e^{\pi^2 a}$, and
$$N_2(a) := \max\!\left(\left\lceil \frac{2\pi}{\varepsilon_0} \right\rceil,\ \left\lceil \frac{2}{\Delta_0}\log(2 C_0) \right\rceil\right).$$
Then for every $N \ge N_2(a)$ and every torus side $M = LM' \ge 3$,
$$\mu'\!\left\{V \in SU(N)^{E(\Lambda')} : \gamma(V) \le L \, e^{2\pi^2(a + 12/\lambda)}\left(1 + \frac{8\pi}{\varepsilon_0}\right)^2 C_0 \, e^{-\Delta_0 N / 2}\right\} \ge 1 - e^{-\Delta_0 N / 2}. \tag{4.5}$$

**Explicit range of $a$ (`PROVED`).** Condition (4.4) holds for every $a \ge 7/5 = 1.4$ (and in fact for every $a \ge 67/50 = 1.34$).

*Proof of explicit range.* Since $a \mapsto \Delta_0(a)$ increases strictly on $[1/2, \infty)$, check $a = 7/5$: we need $e^{9/5} > 4(7/5) = 28/5$, i.e., $e^{9/10} > \sqrt{28/5}$. From the Taylor series of $e^x$, $e^{9/10} > 1 + \frac{9}{10} + \frac{81}{200} + \frac{729}{6000} = \frac{4853}{2000}$, and $\left(\frac{4853}{2000}\right)^2 = \frac{23551609}{4000000} > \frac{22400000}{4000000} = \frac{28}{5}$. (At $a = 67/50$, the degree-7 Taylor partial sum of $e^{168/100}$ exceeds $5.3636 > 5.36 = 4 \cdot 67/50$.) $\square$

*Proof of Theorem 2.* Fix one coarse link $c_0 \in E(\Lambda')$ and put $Y(U, V) := V_{c_0}^* W_{c_0}(U)$. Under the joint law $\hat\mu(dU, dV)$, conditionally on $U$, the variable $V_{c_0} \in SU(N)$ has density $z_a^{-1} \exp(aN\operatorname{Re}\operatorname{Tr}(V_{c_0}^* W_{c_0}(U)))$ against Haar measure. By Haar invariance (and $\operatorname{Re}\operatorname{Tr}(Y) = \operatorname{Re}\operatorname{Tr}(Y^*)$), conditionally on $U$, the law of $Y = V_{c_0}^* W_{c_0}(U)$ is exactly $\rho_a = \nu_{a, 0}$, independent of $U$. Integrating over $U \sim \mu$ and disintegrating $\hat\mu(dU, dV) = \mu'(dV)\,\mu_V(dU)$ gives the exact identity
$$\int_{SU(N)^{E(\Lambda')}} \mu_V(Y \in B_{2\varepsilon_0}) \, \mu'(dV) = \hat\mu(Y \in B_{2\varepsilon_0}) = \rho_a(B_{2\varepsilon_0}).$$
Applying Lemma TAIL (3.2) with $B = 0$ ($\beta_0 = 0$) gives $\rho_a(B_{2\varepsilon_0}) \le C_0 e^{-\Delta_0 N}$. By Markov's inequality, the set
$$E_N := \left\{V \in SU(N)^{E(\Lambda')} : \mu_V(Y \in B_{2\varepsilon_0}) \le C_0 e^{-\Delta_0 N / 2}\right\}$$
satisfies $\mu'(E_N^c) \le \rho_a(B_{2\varepsilon_0}) / (C_0 e^{-\Delta_0 N / 2}) \le e^{-\Delta_0 N / 2}$. For every $N \ge N_2(a)$ and every $V \in E_N$, we have $N \ge \lceil 2\pi/\varepsilon_0 \rceil$ and $\mu_V(Y \in B_{\varepsilon_0}) \le \mu_V(Y \in B_{2\varepsilon_0}) \le C_0 e^{-\Delta_0 N / 2} \le 1/2$. Applying Lemma WIND-GEN (2.8) with $\ell = L$ and $\alpha = 2\pi^2(a + 12/\lambda)$ (verified in Theorem 1, Step 1, for every $V$) gives (4.5). $\square$

**Corollary 2.1 (`PROVED`).** For **every** $\lambda > 0$ (including $\lambda \in [1, 2]$ and even the strong-coupling window $\lambda > 256/3$), **every** $L \ge 1$, **every** $M = LM' \ge 3$, and **every** finite kernel $a \ge 7/5$:
1. Statement `(FG)` of row 1746 §7.1 ($\mu'\{V : \gamma(V) < \gamma_f\} \le n_c e^{-\kappa N}$) is **FALSE** for every $\gamma_f > 0$. Indeed, for every $\gamma_f > 0$ and all sufficiently large $N$, $\mu'\{V : \gamma(V) < \gamma_f\} \ge 1 - e^{-\Delta_0 N / 2} \to 1$.
2. No family of sets $G_N \subset SU(N)^{E(\Lambda')}$ with $\limsup_{N\to\infty} \mu'(G_N) > 0$ (in particular, no good set compatible with `(FG-rar)`) can satisfy $\inf_{V \in G_N} \gamma(V) \ge \gamma_f > 0$ uniformly in $N \ge N_0$.

**Remark 4.1 (`ARGUED`, `CITED` `UNVERIFIED`).** In the single-matrix Gross–Witten–Wadia model $\rho_a(dY) \propto e^{aN\operatorname{Re}\operatorname{Tr}(Y)} dY$ (Gross–Witten 1980; Wadia 1980; `UNVERIFIED` as to exact large-deviation theorem numbers), the limiting spectral density loses support at $-1$ at the exact threshold $a = 1$, so $\rho_a(B_{2\varepsilon}) \le e^{-\kappa(a) N}$ is expected for all $a > 1$. Theorem 2 proves this from scratch for all $a \ge 7/5$ (and $a \ge 67/50$). By contrast, Proposition S of row 1746 requires $2aL < 1$ (so $a < 1/4$ for $L = 2$), well below $a = 1$, where the spectrum covers all of $S^1$ and no $\mathbb{Z}_N$ barrier exists. Thus Theorem 2 is completely consistent with Proposition S.

### 4.3 Theorem 3: Gauge-invariant single-plaquette obstruction for all $a \in [0, +\infty]$ (`PROVED`)

Theorems 1 and 2 use $Y = V_{c_0}^* W_{c_0}(U)$ and therefore require finite $a$ (their variance lower bound contains $e^{-2\pi^2 a}$, which vanishes as $a \to +\infty$ at fixed $N$). Using a single fine plaquette $U_{p_*}$ containing a non-coarse link removes all dependence on $a$, covering both the **hard kernel $a = +\infty$** and **pure 4D $SU(N)$ Wilson theory $a = 0$**, with a **fully gauge-invariant** test function.

**Theorem 3 (Theorem WIND-P, `PROVED`).** Fix $\lambda > 0$, $L \ge 2$, $M = LM' \ge 3$, $a \in [0, +\infty]$, and any $V \in SU(N)^{E(\Lambda')}$. Choose any fine link $e_* \in E(\Lambda)$ that does not lie on any coarse line (a fraction $1 - L^{-3} = 7/8$ of all fine links for $L = 2$), and let $p_* \in P(\Lambda)$ be one of the $6$ fine plaquettes containing $e_*$. For every $\varepsilon \in (0, \pi/4)$ and every $N \ge \lceil 2\pi/\varepsilon \rceil$, if $\mu_V(U_{p_*} \in B_{2\varepsilon}) \le 1/2$, then
$$\gamma(V) \le \gamma_{\mathrm{gauge}}(V) \le 4 \, e^{24\pi^2 / \lambda} \left(1 + \frac{8\pi}{\varepsilon}\right)^2 \mu_V(U_{p_*} \in B_\varepsilon). \tag{4.6}$$

*Proof.* Put $Y(U) := U_{p_*}$ (oriented so $U_{e_*}$ enters with power $+1$; word length $\ell = 4$ in distinct links, as $M \ge 3$). The observable $H_{p_*}(U) := \cos(\pi W_\varepsilon(U_{p_*}))$ is a class function of a closed Wilson loop, hence invariant under all fine gauge transformations $SU(N)^\Lambda$. Because $e_*$ lies on no coarse line, the single-link center shift $T_{e_*}^{\pm 1}$ fixes $W_c(U)$ for every $c \in E(\Lambda')$ — preserving both the soft kernel term for every finite $a \ge 0$ and the hard constraint $W_c(U) = V_c$ at $a = +\infty$. Only the $6$ fine plaquettes $p \ni e_*$ change under $T_{e_*}^{\pm 1}$, each multiplying by $z^{\pm 1}$ when oriented with $e_*$ positively. Hence
$$\frac{\Psi_V(T_{e_*} U) + \Psi_V(T_{e_*}^{-1} U) - 2\Psi_V(U)}{2} = -N\!\left(1 - \cos\frac{2\pi}{N}\right) \frac{2}{\lambda} \sum_{p \ni e_*} \operatorname{Re}\operatorname{Tr}(U_p) \ge -\frac{24\pi^2}{\lambda}.$$
Thus Lemma WIND-GEN applies with $\ell = 4$ and $\alpha = 24\pi^2 / \lambda$. In the hard-kernel case $a = +\infty$, the constraint submanifold $\mathcal{M}_V = \{W_c(U) = V_c\ \forall c\}$ factors as $SU(N)_{e_*} \times \mathcal{M}_{-e_*}$ because $e_*$ is unconstrained; hence $T_{e_*}^{\pm 1}$ preserves the induced reference volume measure on $\mathcal{M}_V$, and the intrinsic gradient of $H_{p_*}|_{\mathcal{M}_V}$ is the orthogonal projection of the ambient gradient, so $|\nabla_{\mathcal{M}_V} H_{p_*}|^2 \le |\nabla_U H_{p_*}|^2$ (with equality if $p_*$ lies in an odd plane disjoint from all coarse lines). Because $H_{p_*}$ is fully gauge-invariant, its Rayleigh quotient bounds $\gamma_{\mathrm{gauge}}(V)$ from above, giving (4.6). $\square$

**Reading of Theorem 3 (`ARGUED`).** In 4D $SU(\infty)$ Wilson lattice gauge theory ($a = 0$), the bulk first-order phase transition sits near $\lambda_c \approx 2.78$ ($\beta_c / N^2 \approx 0.72$), so $\lambda \in [1, 2]$ lies on the weak-coupling side where a single plaquette is expected to have a spectral gap around $-1$ with $\mu_\lambda(U_{p_*} \in B_{2\varepsilon}) \to 0$ as $N \to \infty$ (the same holds for the hard kernel $a = +\infty$ at flat or typical $V$, where pinning $W_c$ only stiffens nearby plaquettes). Whenever $\mu_V(U_{p_*} \in B_{2\varepsilon}) \to 0$ as $N \to \infty$, Theorem 3 forces $\gamma_{\mathrm{gauge}}(V) \to 0$ — even at fixed finite volume $M = 4$ and even for pure Wilson theory $a = 0$. Proving $\mu_V(U_{p_*} \in B_{2\varepsilon}) \to 0$ at $\lambda \in [1, 2]$ for $a = 0$ or $a = +\infty$ is **not proved here**: our one-link shift in Lemma TAIL requires the target term ($2/\lambda$ for $p_*$) to dominate the remaining $5$ staples ($10/\lambda$), which fails for a single plaquette in $d = 4$. Thus for $a \in [0, 7/5)$ and $a = +\infty$, Theorem 3 is an exact conditional obstruction, while Theorems 1 and 2 are unconditional refutations for finite $a \ge 7/5$ (typical $V$) and $a \ge \frac{12}{\lambda} + 3$ (all $V$).

---

## 5. Annealed Version: Tests on Both $U$ and $V$ (`PROVED`)

The task also asks about an annealed version in which finitely many explicit tests on $(U, V)$ define a good set $\Omega_V \subset SU(N)^{E(\Lambda)}$, and one asks for a uniform Poincaré constant $\gamma(\mu_V(\cdot \mid \Omega_V)) \ge \gamma_f > 0$ on the conditioned law $\mu_V(\cdot \mid \Omega_V)$. Theorem 4 rules out all three ways an annealed test set can interact with center winding.

**Theorem 4 (Annealed obstruction trichotomy, `PROVED`).** Fix $\lambda > 0$, $L = 2$ (or any $L \ge 1$ for (a), (b)), $M = LM' \ge 3$, $a > 0$, and $V \in SU(N)^{E(\Lambda')}$. Let $\alpha := 2\pi^2(a + 12/\lambda)$, $\varepsilon \in (0, \pi/4)$, $c_0 \in E(\Lambda')$, $Y := V_{c_0}^* W_{c_0}(U)$, and $q_*(a, \lambda) := e^{-\alpha} / (1 + e^{-\alpha}) > 0$.

- **(a) High-probability annealed sets still collapse.** Let $\Omega_V \subset SU(N)^{E(\Lambda)}$ be **any** measurable event (regardless of what tests define it) with $\mu_V(\Omega_V^c) \le \frac{1}{16} e^{-\alpha}$. Whenever $N \ge \lceil 2\pi/\varepsilon \rceil$ and $\mu_V(Y \in B_{2\varepsilon}) \le 1/2$, the restricted law $\nu := \mu_V(\cdot \mid \Omega_V)$ satisfies
  $$\gamma(\nu) \le \frac{64}{9} L \, e^\alpha \left(1 + \frac{8\pi}{\varepsilon}\right)^2 \mu_V(Y \in B_\varepsilon). \tag{5.1}$$
  In particular, under the hypotheses of Theorem 1 ($a > a_0(\lambda)$, every $V$) or Theorem 2 ($a \ge 7/5$, $\mu'$-probability $\ge 1 - e^{-\Delta_0 N/2}$), $\gamma(\mu_V(\cdot \mid \Omega_V)) \le C'' e^{-\kappa N} \to 0$ as $N \to \infty$.
- **(b) Small-field spectral test sets are disconnected ($\gamma = 0$).** Fix any $\eta \in (0, 2)$ and consider the annealed small-field set
  $$\Omega_\eta(V) := \left\{U \in SU(N)^{E(\Lambda)} : \max_{p \in P(\Lambda)} \|I_N - U_p\|_{\mathrm{op}} \le \eta,\quad \max_{c \in E(\Lambda')} \|I_N - V_c^* W_c(U)\|_{\mathrm{op}} \le \eta\right\}.$$
  Suppose $N > 2\pi / \eta$ and $\Omega_\eta(V)$ contains at least one configuration $U^{(0)}$ with margin $\max_p \|I_N - U_p^{(0)}\|_{\mathrm{op}} < \eta - \frac{2\pi}{N}$ and $\max_c \|I_N - V_c^* W_c(U^{(0)})\|_{\mathrm{op}} < \eta - \frac{2\pi}{N}$ (for example, at $V \equiv I_N$, $U^{(0)} \equiv I_N$). Then $\Omega_\eta(V)$ splits into at least two open-and-closed subsets of strictly positive $\mu_V$-measure, and therefore
  $$\gamma\!\left(\mu_V(\cdot \mid \Omega_\eta(V))\right) = 0. \tag{5.2}$$
- **(c) Pinning the center-winding sector costs exponential probability in the volume.** Let $L = 2$ and $M' \ge 2$. For every $N \ge \lceil 2\pi/\varepsilon \rceil$ and every $V \in SU(N)^{E(\Lambda')}$,
  $$\mu_V\!\left(\forall c \in E(\Lambda'),\ V_c^* W_c(U) \notin B_{2\varepsilon} \text{ and } W_\varepsilon(V_c^* W_c(U)) = 0\right) \le \big(1 - q_*(a, \lambda)\big)^{M'^4} \le e^{-q_*(a, \lambda) M'^4}. \tag{5.3}$$

*Proof.* **(a)** Set $H(U) := \cos(\pi W_\varepsilon(Y(U)))$. From the proof of Lemma WIND-GEN(3), since $\mu_V(Y \in B_{2\varepsilon}) \le 1/2$, we have $\max(\mu_V(H = +1), \mu_V(H = -1)) \ge 1/4$ and $\min(\mu_V(H = +1), \mu_V(H = -1)) \ge \frac{1}{4} e^{-\alpha}$. Because $\mu_V(\Omega_V^c) \le \frac{1}{16} e^{-\alpha} \le \frac{1}{16}$, intersecting with $\Omega_V$ gives
$$\nu(H = +1) \ge \mu_V(\{H = +1\} \cap \Omega_V) \ge \mu_V(H = +1) - \mu_V(\Omega_V^c),$$
and similarly for $H = -1$, so $\max(\nu(H = +1), \nu(H = -1)) \ge \frac{3}{16}$ and $\min(\nu(H = +1), \nu(H = -1)) \ge \frac{3}{16} e^{-\alpha}$. Hence $\operatorname{Var}_\nu(H) \ge 4 \cdot \frac{3}{16} \cdot \frac{3}{16} e^{-\alpha} = \frac{9}{64} e^{-\alpha}$. On the other hand, $\mu_V(\Omega_V) \ge 1 - \frac{1}{16} > \frac{1}{2}$, so by (2.6),
$$\int |\nabla_U H|^2 \, d\nu \le \frac{1}{\mu_V(\Omega_V)} \int |\nabla_U H|^2 \, d\mu_V \le \frac{L}{2}\left(1 + \frac{8\pi}{\varepsilon}\right)^2 \mu_V(Y \in B_\varepsilon).$$
Dividing the two bounds gives (5.1).

**(b)** On $\Omega_\eta(V)$, every $U$ satisfies $\|I_N - Y(U)\|_{\mathrm{op}} \le \eta < 2$. For any eigenvalue $e^{i\theta}$ of $Y(U)$ with $\theta \in (-\pi, \pi]$, $2(1 - \cos\theta) = |1 - e^{i\theta}|^2 \le \eta^2$, so $\cos\theta \ge 1 - \eta^2/2 > -1$ and $|\theta| \le \arccos(1 - \eta^2/2) < \pi$. Put
$$\varepsilon_\eta := \frac{1}{2}\min\!\left(\frac{\pi}{4},\ \pi - \arccos\!\left(1 - \frac{\eta^2}{2}\right)\right) > 0.$$
Then $|\theta_k(Y(U))| \le \pi - 2\varepsilon_\eta < \pi - \varepsilon_\eta$ for every $U \in \Omega_\eta(V)$ and every $k$, so $\Omega_\eta(V) \cap \{Y \in B_{\varepsilon_\eta}\} = \varnothing$. Consider the globally smooth test function $H(U) := \cos(\pi W_{\varepsilon_\eta}(Y(U))) \in C^\infty(SU(N)^{E(\Lambda)}, \mathbb{R})$. By Lemma CW(2)–(3), on all of $\Omega_\eta(V)$ we have $\nabla_U H(U) = 0$ identically and $W_{\varepsilon_\eta}(Y(U)) = \frac{1}{2\pi}\sum_{k=1}^N \theta_k(Y(U)) \in \mathbb{Z}$.

Now set $U^{(1)} := T_{e_0}(U^{(0)})$. Because $|1 - e^{2\pi i / N}| = 2\sin(\pi/N) < 2\pi/N$, the triangle inequality gives $\|I_N - z M\|_{\mathrm{op}} \le \|I_N - M\|_{\mathrm{op}} + 2\pi/N$ for every unitary $M$. Applying this to $Y(U^{(0)})$ and to the $6$ plaquettes touching $e_0$ shows that both $U^{(0)}$ and $U^{(1)}$ lie in the interior of $\Omega_\eta(V)$. Moreover, put $y := \pi/N$; since $N > 2\pi/\eta$ and $\eta < 2$, we have $y < \eta/2 < 1 < \pi/2$, so $1 - \cos y = 2\sin^2(y/2) \le y^2/2 < y$ and hence $1 - y < \cos y = \sin(\pi/2 - y)$. Every eigenvalue $e^{i\theta_k}$ of $Y(U^{(0)})$ obeys $x := |\theta_k|/2 \in [0, \pi/2]$ and
$$\sin x = \frac{1}{2}|1 - e^{i\theta_k}| < \frac{\eta}{2} - y < 1 - y < \sin\!\left(\frac{\pi}{2} - y\right).$$
By strict monotonicity of $\sin$ on $[0, \pi/2]$, $x < \frac{\pi}{2} - y$, i.e., $|\theta_k| + 2\pi/N < \pi$. Thus no eigenvalue of $Y(U^{(0)})$ crosses $\pm \pi$ under $Y(U^{(0)}) \mapsto z Y(U^{(0)})$, and therefore $W_{\varepsilon_\eta}(Y(U^{(1)})) = W_{\varepsilon_\eta}(Y(U^{(0)})) + 1$, giving $H(U^{(1)}) = -H(U^{(0)}) \in \{+1, -1\}$. Because $U^{(0)}$ and $U^{(1)}$ lie in the interior of $\Omega_\eta(V)$ and $H$ is locally constant on $\Omega_\eta(V)$, both $\{U \in \Omega_\eta(V) : H(U) = +1\}$ and $\{U \in \Omega_\eta(V) : H(U) = -1\}$ contain non-empty open balls in $SU(N)^{E(\Lambda)}$ and thus carry strictly positive $\mu_V$-measure. Consequently $\operatorname{Var}_{\mu_V(\cdot \mid \Omega_\eta(V))}(H) > 0$ while $\int_{\Omega_\eta(V)} |\nabla_U H|^2 \, d\mu_V = 0$, proving (5.2).

**(c)** For $L = 2$ and $M' \ge 2$, consider the $M'^4$ coarse links $c_x := (x, x + 2e_1)$ in direction $1$, indexed by coarse sites $x \in \Lambda' = (2\mathbb{Z}/2M'\mathbb{Z})^4$. Their second-half fine links are $e_2(c_x) = (x + e_1, x + 2e_1)$, whose basepoints have coordinates $(x_1 + 1, x_2, x_3, x_4) \equiv (1, 0, 0, 0) \pmod 2$. Two distinct parallel links in direction $1$ lie in a common fine plaquette only if their $x_1$-coordinates match and they differ by $\pm 1 \pmod{2M'}$ in one transverse coordinate ($y_2, y_3,$ or $y_4$). Because $2M'$ is even, two even residues modulo $2M'$ can never differ by $\pm 1 \pmod{2M'}$. Hence no fine plaquette and no coarse link contains two edges from $\mathcal{J} := \{e_2(c_x) : x \in \Lambda'\}$. Condition $\mu_V$ on all links $U_{-\mathcal{J}}$ outside $\mathcal{J}$: the $M'^4$ variables $(U_e)_{e \in \mathcal{J}}$ are conditionally independent. For each $x \in \Lambda'$, let $\nu_x$ be the conditional law of $U_{e_2(c_x)}$ given $(U_{-\mathcal{J}}, V)$, and let $E_{0,x} := \{Y_{c_x} \notin B_{2\varepsilon} \text{ and } W_\varepsilon(Y_{c_x}) = 0\}$. Since $N \ge \lceil 2\pi/\varepsilon \rceil$, both $T_{e_2(c_x)}(E_{0,x})$ and $T_{e_2(c_x)}^{-1}(E_{0,x})$ lie in $\{Y_{c_x} \notin B_\varepsilon \text{ and } W_\varepsilon(Y_{c_x}) = \pm 1\} \subset E_{0,x}^c$. By (2.7) applied to $\nu_x$ (using the same $\alpha = 2\pi^2(a + 12/\lambda)$ verified in Theorem 1, Step 1),
$$\nu_x(E_{0,x}^c) \ge \frac{1}{2}\Big(\nu_x(T_{e_2(c_x)}(E_{0,x})) + \nu_x(T_{e_2(c_x)}^{-1}(E_{0,x}))\Big) \ge e^{-\alpha} \nu_x(E_{0,x}) = e^{-\alpha}(1 - \nu_x(E_{0,x}^c)).$$
Solving gives $\nu_x(E_{0,x}) \le 1 / (1 + e^{-\alpha}) = 1 - q_*(a, \lambda)$ for every $U_{-\mathcal{J}}$ and every $x \in \Lambda'$. Multiplying over the $M'^4$ conditionally independent links in $\mathcal{J}$ and integrating over $U_{-\mathcal{J}}$ proves (5.3). $\square$

---

## 6. Two Supplements Addressing Check 1759: Conditional Lemma R and Bakry–Émery Failure on $P_{11}$

Check 1759 (`library/gap-largen-lv5-fable-check-astra62.md` lines 132–134) correctly proved that row 1746's inference "no plaquette is small" fails (in large volume at fixed $N$, some plaquettes are small with probability $\to 1$), and instructed us not to assume a small-field argument is ruled out without proof. Besides Theorem 4(b) (which kills small-field spectral conditioning at $N > 2\pi/\eta$ via disconnectedness), we prove two exact results valid for **all $N \ge 2$** (including $SU(2)$ and the hard kernel $a = +\infty$!).

### 6.1 Lemma R-cond: Conditional roughness uniform in $V$ and $a$ (`PROVED`)

Fix $N \ge 2$, $\lambda > 0$, $L = 2$, $M' \ge 2$, $a \in [0, +\infty]$, and **any** $V \in SU(N)^{E(\Lambda')}$. Put $c_N := 1 - N^{-2}$, $\lambda' := \lambda c_N$, and $b_N(\lambda) := \frac{2\lambda'}{24 + \lambda'}$. For any $\eta \in [0, \sqrt{b_N(\lambda)})$, put $q_N(\lambda, \eta) := \frac{b_N(\lambda) - \eta^2}{4 - \eta^2} > 0$. Then:
1. For every fine link $e$ not lying on a coarse line and every fixed configuration $U_{-e}$ of all other fine links,
   $$\frac{1}{6} \sum_{p \ni e} \mathbb{E}_{\mu_V}\!\left[\tau|I_N - U_p|^2 \;\middle|\; U_{-e}\right] \ge b_N(\lambda), \qquad \mu_V\!\left(\max_{p \ni e} \|I_N - U_p\|_{\mathrm{op}} > \eta \;\middle|\; U_{-e}\right) \ge q_N(\lambda, \eta). \tag{6.1}$$
2. Let $\mathcal{I} := \{e = (y, y + e_1) : y_1, y_2, y_3, y_4 \text{ all odd}\}$. Then $|\mathcal{I}| = M'^4$, no link in $\mathcal{I}$ lies on a coarse line, no fine plaquette contains two links of $\mathcal{I}$, and
   $$\mu_V\!\left(\max_{p \in P(\Lambda)} \|I_N - U_p\|_{\mathrm{op}} \le \eta\right) \le \big(1 - q_N(\lambda, \eta)\big)^{M'^4} \le e^{-q_N(\lambda, \eta) M'^4}. \tag{6.2}$$
   Moreover, with $\mu_V$-probability at least $1 - \exp(-q_N(\lambda, \eta) M'^4 / 8)$, at least $\frac{1}{2} q_N(\lambda, \eta) M'^4$ pairwise disjoint $6$-plaquette stars $\{p \ni e\}$ ($e \in \mathcal{I}$) contain a plaquette violating $\|I_N - U_p\|_{\mathrm{op}} \le \eta$.

*Proof.* (1) Fix a non-coarse link $e$ and all other links $U_{-e}$. Because $e$ appears in no $W_c(U)$, the conditional law $\nu_e$ of $U_e$ given $(U_{-e}, V)$ is $\nu_e(dU_e) \propto \exp(\frac{2N}{\lambda}\sum_{p \ni e} \operatorname{Re}\operatorname{Tr}(U_p)) dU_e$ for every $a \in [0, +\infty]$. Reorient each $p \ni e$ so $U_e$ enters positively, put $f(U_e) := \sum_{p \ni e} \operatorname{Re}\operatorname{Tr}(U_p)$, and let $(X_j)_{j=1}^{N^2-1}$ be an orthonormal basis of $\mathfrak{su}(N)$ in the link metric $\langle X, Y \rangle = -N\operatorname{Tr}(XY)$. As checked in check 1759 (line 123), $\sum_j X_j^2 = -c_N I_N$, so $\Delta_e f = -c_N f$, and $\sum_j (D_{e, X_j} f)^2 = |\pi(\sum_{p \ni e} h_p)|^2$ where $\pi$ is the traceless skew-Hermitian projection and $h_p$ is the plaquette holonomy based at $e$. Integration by parts on $SU(N)$ in $U_e$ alone gives
$$6 \bar w_e := \sum_{p \ni e} w_p = \frac{2}{\lambda'} \mathbb{E}_{\nu_e}\!\left|\pi\!\left(\sum_{p \ni e} h_p\right)\right|^2, \qquad w_p := \mathbb{E}_{\nu_e}[\operatorname{Re}\tau(U_p)].$$
Using Cauchy–Schwarz on the $6$ terms, $|\pi(h_p)|^2 \le 1 - (\operatorname{Re}\tau h_p)^2$, Jensen's inequality $\mathbb{E}[(\operatorname{Re}\tau U_p)^2] \ge w_p^2$, and concavity of $x \mapsto 1 - x^2$ ($\frac{1}{6}\sum_{p \ni e} (1 - w_p^2) \le 1 - \bar w_e^2$), we obtain without needing lattice symmetry:
$$\bar w_e \le \frac{12}{\lambda'}(1 - \bar w_e^2) \le \frac{24}{\lambda'}(1 - \bar w_e).$$
(The last step uses $1 - \bar w_e^2 = (1 - \bar w_e)(1 + \bar w_e) \le 2(1 - \bar w_e)$ since $\bar w_e \in [-1, 1]$.) Rearranging gives $2(1 - \bar w_e) \ge \frac{2\lambda'}{24 + \lambda'} = b_N(\lambda)$. Since $X_e := \frac{1}{6}\sum_{p \ni e} \tau|I_N - U_p|^2 = 2 - \frac{1}{3}\sum_{p \ni e}\operatorname{Re}\tau(U_p) \in [0, 4]$ satisfies $\mathbb{E}_{\nu_e}[X_e] = 2(1 - \bar w_e) \ge b_N(\lambda)$, and $X_e \le \eta^2$ on $S_e := \{\max_{p \ni e}\|I_N - U_p\|_{\mathrm{op}} \le \eta\}$, we get
$$b_N(\lambda) \le \eta^2 \nu_e(S_e) + 4(1 - \nu_e(S_e)) \implies \nu_e(S_e^c) \ge \frac{b_N(\lambda) - \eta^2}{4 - \eta^2} = q_N(\lambda, \eta).$$

(2) On $\mathbb{Z}_{2M'}^4$, there are $M'$ odd residues per coordinate, so $|\mathcal{I}| = M'^4$. No link in $\mathcal{I}$ has even transverse coordinates, so none lies on a coarse line. Because $2M'$ is even, two odd residues modulo $2M'$ never differ by $\pm 1 \pmod{2M'}$, so no fine plaquette contains two links from $\mathcal{I}$ (and the $M'^4$ stars $\{p \ni e\}_{e \in \mathcal{I}}$ are pairwise disjoint). Conditionally on $(U_{-\mathcal{I}}, V)$, the indicators $\mathbf{1}_{S_e^c}$ ($e \in \mathcal{I}$) are independent Bernoulli variables with success probabilities $\ge q_N(\lambda, \eta)$. Thus the probability that all $M'^4$ succeed in $S_e$ is at most $(1 - q_N)^{M'^4} \le e^{-q_N M'^4}$, proving (6.2). The lower-tail Chernoff bound $\Pr(\mathrm{Bin}(K, q) < Kq/2) \le e^{-Kq/8}$ (proved by Markov on $e^{-t X}$ with $t = \log 2$: $\mathbb{E}[e^{-tX}] = (1 - q + q/2)^K = (1 - q/2)^K \le e^{-Kq/2}$, multiplied by $e^{t Kq/2} = 2^{Kq/2} = e^{(\frac{1}{2}\log 2) Kq}$ gives $e^{-(\frac{1 - \log 2}{2}) Kq} \le e^{-Kq/8}$ since $\frac{1 - \log 2}{2} > 0.15 > 1/8$) gives the positive-density failure statement after integrating over $U_{-\mathcal{I}}$. $\square$

**Reading (`PROVED` consequence).** For $\lambda \in [1, 2]$ and $N \ge 2$, $b_N(\lambda) \ge 2/33$ at $\lambda = 1$ ($\to 2/25 = 0.080$ as $N \to \infty$) and $b_N(\lambda) \ge 2/17$ at $\lambda = 2$ ($\to 4/26 \approx 0.154$ as $N \to \infty$). While some plaquettes are small (check 1759), for **every** $V$ and **every** $a \in [0, +\infty]$, the global small-field event at any threshold $\eta < \sqrt{b_N(\lambda)}$ has probability exponentially small in volume, and a uniformly positive density of plaquettes fails simultaneously with probability $1 - e^{-c M'^4}$.

### 6.2 Proposition P11: Failure of Bakry–Émery with $Q = E$ for every $V$ and $a \in [0, +\infty]$ (`PROVED`)

Fix $L = 2$, $M' \ge 2$ (so $M = 2M' \ge 4$ is even), $N \ge 2$ (even or odd), $a \in [0, +\infty]$, and **any** $V \in SU(N)^{E(\Lambda')}$. Then there exist a configuration $U^* \in SU(N)^{E(\Lambda)}$ satisfying $W_c(U^*) = V_c$ for every $c \in E(\Lambda')$ and a non-zero tangent vector $v$ supported strictly off all coarse lines such that
$$\frac{\mathcal{G}^{\Psi_V}_N E(U^*, v)}{E(v)} = -1 + \frac{48}{\lambda}. \tag{6.3}$$
Hence Bakry–Émery curvature with $Q = E$ fails on $\mu_V$ (and on the hard-kernel manifold $\{W_c = V_c\}$) for all $\lambda \le 48$, uniformly in $V$, $N \ge 2$, and $a$.

*Proof.* Consider the 2D odd plane $P_{11} := \{y \in \mathbb{Z}_M^4 : y_3 = 1,\ y_4 = 1\}$. Let $e$ be any fine link lying inside $P_{11}$ (direction $\mu \in \{1, 2\}$). Every one of the $6$ fine plaquettes containing $e$ consists exclusively of links that have either $y_3 = 1$ or $y_4 = 1$ as a transverse coordinate; therefore **zero** coarse-line links appear in any plaquette touching $P_{11}$. Let $D := \operatorname{diag}(-1, -1, 1, \dots, 1) \in SU(N)$ and $X := \sqrt{N/2}\operatorname{diag}(i, -i, 0, \dots, 0) \in \mathfrak{su}(N)$, so $|X|^2 = \tau(X^* X) = 1$ and $D X = -X$. Construct $U^*$ as follows:
- On every coarse link $c \in E(\Lambda')$, set $U^*_{e_1(c)} = I_N$ and $U^*_{e_2(c)} = V_c$ (so $W_c(U^*) = V_c$ identically).
- Inside $P_{11}$ ($y_3 = y_4 = 1$): set $U^*_{(y, y+e_1)} = D$ if $y_2$ is odd and $I_N$ if $y_2$ is even; set $U^*_{(y, y+e_2)} = D$ for all $y \in P_{11}$.
- Adjacent to $P_{11}$: for every $y$ with $y_2$ even and $(y_3, y_4) \in \{(0,1), (2,1), (1,0), (1,2)\}$, set $U^*_{(y, y+e_1)} = D$. (None of these is a coarse-line link, because $y_3 = 1$ or $y_4 = 1$ is an odd transverse coordinate.)
- Set $U^*_e = I_N$ on all remaining fine links.

Check every plaquette $p$ touching a link of $P_{11}$:
- Every $(1,2)$ plaquette in $P_{11}$ has one $e_1$-link equal to $D$, one equal to $I_N$, and both $e_2$-links equal to $D$, so $U^*_p = D \cdot D \cdot I_N \cdot D = D$.
- Every $(1,3)$ and $(1,4)$ plaquette touching $(y, y+e_1) \subset P_{11}$ has its two transverse links equal to $I_N$, and exactly one of its two $e_1$-links equal to $D$ (either on $P_{11}$ if $y_2$ is odd, or on the opposite side if $y_2$ is even), so $U^*_p = D$.
- Every $(2,3)$ and $(2,4)$ plaquette touching $(y, y+e_2) \subset P_{11}$ has its $P_{11}$-link equal to $D$ and its other three links equal to $I_N$, so $U^*_p = D$.

Now set $v_{(y, y+e_1)} := (-1)^{y_1+y_2} X$ and $v_{(y, y+e_2)} := -(-1)^{y_1+y_2} X$ for $y \in P_{11}$ (well-defined because $M$ is even), and $v_e = 0$ for all other links. Since $v = 0$ on all coarse lines, the kernel second derivative vanishes identically. Since all links touching $P_{11}$ and all $v_e$ are diagonal, they commute, so for each plaquette $p$ touching $P_{11}$ we have $U^*_p = D$, $S_p = \sum_{e \in \partial p} \pm v_e = s_p X$ ($s_p \in \mathbb{R}$), $X^2 = -\frac{N}{2}\operatorname{diag}(1, 1, 0, \dots, 0)$, and $D X^2 = +\frac{N}{2}\operatorname{diag}(1, 1, 0, \dots, 0)$, giving $D_v^2 \operatorname{Re}\tau(U^*_p) = \tau(D S_p^2) = s_p^2 \tau(D X^2) = s_p^2 = |S_p|^2$. Per site $y \in P_{11}$: $E(v)$ gets $1 + 1 = 2$; the single $(1,2)$ plaquette at $y$ has $S_p = 4(-1)^{y_1+y_2} X$ ($|S_p|^2 = 16$); and the $4$ out-of-plane plaquettes touching $(y, y+e_1)$ plus the $4$ touching $(y, y+e_2)$ each have $|S_p|^2 = 1$ (total $+8$). Summing over all $M^2$ sites of $P_{11}$ gives $E(v) = 2 M^2$ and $T(U^*, v) = 24 M^2$, so by (S1) of row 1746, $\mathcal{G}^{\Psi_V}_N E / E = -1 + \frac{4}{\lambda} \cdot \frac{24 M^2}{2 M^2} = -1 + \frac{48}{\lambda}$. $\square$

---

## 7. Twins and Crux Card Section 3 Audit

Every proved result is tested against its compact $U(1)$, $SU(2)$, and $U(N)$ twins, and across dimensions $d \in \{2, 3, 4, 5\}$ (crux card §3).

### 7.1 Twin table (`PROVED`)

| Statement | Compact $U(1)$ twin (charge $1$, and charge $+1/-1$ packet) | $SU(2)$ twin ($N = 2$) | $U(N)$ twin ($N \to \infty$) | Dimension $d \in \{2, 3, 4, 5\}$ |
|---|---|---|---|---|
| **Lemma CW & Lemma WIND-GEN** | **FAILS / VOID.** For charge-1 $U(1)$ ($Y = e^{i\theta}$), $\mathfrak{u}(1) = i\mathbb{R}$ is not traceless, so step (2.2) fails: $D_1 W_\varepsilon(\theta) = \frac{1}{2\pi} \ne 0$ off $B_\varepsilon$. For the charge $+1/-1$ packet $\operatorname{diag}(e^{i\theta}, e^{-i\theta}) \in SU(2)$, $\theta + (-\theta) = 0$ identically, so $W_\varepsilon \equiv 0$ and $\operatorname{Var}(H) = 0$. | **VOID.** Eigenvalues come in conjugate pairs $\{e^{i\theta}, e^{-i\theta}\}$, so $W_\varepsilon(Y) \equiv 0$ on $SU(2) \setminus \{-I_2\}$; the center element $z = -I_2$ lies directly on the cut $-1$ and cannot satisfy $N \ge 2\pi/\varepsilon$. | **FAILS / VOID.** The trace tangent $Z = \frac{i}{N} I_N \in \mathfrak{u}(N)$ has $\|Z\|_{\mathrm{metric}} = 1$ and $\operatorname{Tr}(Z) = i \ne 0$, giving $D_Z W_\varepsilon(Y) = \frac{1}{2\pi} \ne 0$ off $B_\varepsilon$; eigenvalues rotate smoothly together by $e^{it} I_N$ with no barrier at $-1$. | Holds verbatim in every $d \ge 2$; replace $6$ plaquettes per link by $2(d-1)$ and $12/\lambda$ by $4(d-1)/\lambda$. |
| **Lemma TAIL** | **VOID / DIFFERENT MECHANISM.** For $U(1)$ ($\rho_a^{U(1)}(d\theta) \propto e^{a\cos\theta} d\theta$), $\rho_a^{U(1)}(B_{2\varepsilon}) \le C e^{-c a}$, which decays in $a$, not $N$; meanwhile $\gamma(\rho_a^{U(1)}) \ge c(1+a) \to \infty$ as $a \to \infty$, opposite to $SU(N)$ at large $N$. | Valid as a tail bound at $N=2$ (gives an $O(1)$ bound since $N=2$ is fixed), but produces no exponential collapse because Lemma CW is void. | Valid on $U(N)$ (without the $e^{i\sigma\pi/(N-1)}$ factor: $D_w = -P_w + Q_w \in U(N)$ directly, no $\pi^2$ term), proving $\rho_a^{U(N)}(B_{2\varepsilon}) \le C e^{-\Delta N}$; still gives **no** Poincaré collapse on $U(N)$ because Lemma WIND-GEN fails on $U(N)$. | Same in all $d \ge 2$, with $\beta_0 = 4(d-1)/\lambda$. |
| **Theorems 1, 2, 3, 4 (Poincaré collapse)** | **VOID.** No center-winding collapse occurs for $U(1)$; stiff $a$ increases the one-link gap $\sim a$. | **VOID.** Fixed $N = 2$ has no $N \to \infty$ collapse and $W_\varepsilon \equiv 0$. | **VOID for $\gamma(V)$.** Removing $\det = 1$ removes the center-winding barrier in $\mu_V$, but re-introduces a massless 4D $U(1)$ photon in $\det(U_p)$ for the full 4D $U(N)$ theory at weak coupling (`ARGUED`). | Holds in all $d \ge 2$: replace $12/\lambda$ by $4(d-1)/\lambda$ ($24\pi^2/\lambda$ by $8(d-1)\pi^2/\lambda$ in Theorem 3, and $M'^4$ by $M'^d$ in Theorem 4(c)). **Kinematic in dimension.** |
| **Lemma R-cond** | **HOLDS.** Replace $c_N = 1 - N^{-2}$ by the charge-1 Casimir $1$ (and $\lambda'$ by $\lambda$); exact same conditional one-link integration by parts and parity packing on $\mathcal{I}$ (`PROVED`). | **HOLDS** as stated ($N = 2$, $c_2 = 3/4$, $\lambda' = 3\lambda/4$). | **HOLDS** with Casimir $c_N^{U(N)} = 1$ (since $\sum_j X_j^2 = -I_N$ on $\mathfrak{u}(N)$). | Holds in all $d \ge 2$: replace $24$ by $8(d-1)$ and $M'^4$ by $M'^d$. |
| **Proposition P11** | **HOLDS** for $U_e = \pm 1 \in U(1)$ on $P_{11}$ (same $T/E = 12$; however, $U(1)$ has no Ricci term $-E$ in $\mathcal{G} E$, so $\mathcal{G} E / E = +48/\lambda > 0$ for all $\lambda > 0$). | **HOLDS** as stated ($N = 2$, $D = -I_2$). | **HOLDS** as stated (same $D, X$). | Requires $d \ge 3$ to have a 2D plane $P_{11}$ disjoint from all coarse-line plaquette neighborhoods (in $d = 3$, use a 1D odd line $\{y_2=1, y_3=1\}$; in $d = 5$, $P_{111} = \{y_3=y_4=y_5=1\}$ gives $48 \to 56$). |

### 7.2 Crux card section 3 pre-filter and purity-campaign honesty check

This work is a **refutation of rung `LV5b` (`(FG-typ)`) and `(FG)`** on Ladder `LANGEVIN`, not a proposed proof of `(PUR-io)`. For full compliance with `library/gap-purity-crux-card.md` §3:

- **(Q1) Which two laws are compared:** Within each theorem we compare $\mu_V$ against its single-link center-shifted pushforwards $(T_{e_0}^{\pm 1})_* \mu_V$ (and in Lemma TAIL, $\nu_{a,B}$ against $(D_w^{(\sigma)})_* \nu_{a,B}$). We do not compare calibrated Wilson laws at different cutoffs on a fixed physical box.
- **(Q2) Scale of the key step:** The key step acts at the bare lattice scale (one coarse link $c_0$ or one fine plaquette $p_*$), with $1/N$ as the small angle shift $2\pi/N$ and $N$ as the large-deviation speed.
- **(Q3) Where the group and dimension enter:** The exact line reading the group is (2.2): $\operatorname{Tr}(X) = 0$ for $X \in \mathfrak{su}(N)$ together with the discrete center $z = e^{2\pi i/N} I_N$ of order $N \to \infty$. This line fails for $U(1)$, $U(N)$, and $SU(2)$. It is **insensitive to spacetime dimension**: Theorems 1–4 hold identically in 2D, 3D, 4D, and 5D $SU(N)$.
- **(Q4) Budget against $\log(625/457)$:** Not applicable; this row closes a sub-rung of Ladder `LANGEVIN` negatively rather than supplying a positive purity bound.

---

## 8. Phase 2 Novelty Check Against the Lane Record

Searched `library/open-registry.md`, `library/ladders/LANGEVIN.md`, `library/gap-largen-lv5-fable.md` (row 1746), and `library/gap-largen-lv5-fable-check-astra62.md` (check 1759):

1. **Nearest files and rows:**
   - `library/ladders/LANGEVIN.md` L14 (`LV5b`): "`(FG-typ)`: gap at backgrounds passing finitely many tests, lambda in [1,2], stiff kernel; same kind as `(PS)` with a source (`PS8w`) | open; the crux".
   - `library/gap-largen-lv5-fable.md` §3.3 (Proposition N), §4.5 (Theorem RING-N, Lemmas MC and MC′), §6.2 (Lemmas R and R2), §7.1 (`(FG)`, `(FG-typ)`, `(FG-rar)`): row 1746 studied **two-cut spectra at frustrated backgrounds** ("the bad backgrounds are those at which some loop has a two-cut conditional spectrum. The slow variable is the filling number", L236) and left `(FG-typ)` open for typical backgrounds.
   - `library/gap-largen-lv5-fable-check-astra62.md` L113–117, L132–134: checked row 1746, refuted the deduction "no plaquette is small" from Lemma R, and refuted the claimed impossibility of frozen-background designs from `(LOCBAD)` alone.
   - `library/open-registry.md`: contains no `LV5`, `FG-typ`, Gross–Witten $\mathbb{Z}_N$ center-winding, or `Tr log` Poincaré obstruction row (nearest unrelated winding hit is `GEOH-O6` at L231, about Balaban's carrier Lift).
2. **Exact difference (what is new here):**
   - Row 1746's Lemma MC used a spectral multiplier $g(\theta)$ whose derivative lived in a gap between two cuts at **frustrated** backgrounds ($V_P = -I$), leaving typical/flat backgrounds ($V \equiv I$) untouched.
   - Our Lemma CW and Theorems 1–4 instead use the **unnormalized** winding functional $W_\varepsilon(Y) = \frac{1}{2\pi}\operatorname{Tr}(g_\varepsilon(Y))$ with $g_\varepsilon'(\theta) = 1$ on the bulk $(-\pi+\varepsilon, \pi-\varepsilon)$, exploiting $\operatorname{Tr}(\mathfrak{su}(N)) = 0$ to annihilate the bulk gradient even on a **one-cut** spectrum with **zero frustration** (every $V$, including $V \equiv I_N$!).
   - Because $z = e^{2\pi i / N} I_N$ shifts normalized traces $\tau(U_\ell)$ by only $O(1/N)$ (variance $O(1/N^2)$), this obstruction is invisible to Proposition N of row 1746 yet destroys the full $SU(N)$ Langevin Poincaré constant $\gamma(V)$ exponentially in $N$ at **every** background $V$ (for $a \ge \frac{12}{\lambda} + 3$) and on typical backgrounds (for all $a \ge 7/5$ and all $\lambda > 0$).
   - Lemma R-cond directly repairs the gap flagged in check 1759 L132–134 by turning the single-plaquette expectation bound into a conditional-independence volume-exponential bound uniform in $V$ and $a \in [0, +\infty]$.

---

## 9. Exact Computational Sanity Checks (Non-Proof Reproducibility Notes)

All theorems and lemmas in §§2–6 are proved by hand in full above. As an independent sanity check only (not part of any proof step), two short in-memory `python3` scripts verified:
1. On random $SU(N)$ matrices ($N \in \{5, 10, 20\}$) with eigenangles in $[-1.5, 1.5]$, $W_\varepsilon(z^{\pm 1} Y) = W_\varepsilon(Y) \pm 1$ to $10^{-10}$, numerical directional derivatives along random $X \in \mathfrak{su}(N)$ vanish ($\le 10^{-9}$), while along $i I_N / N \in \mathfrak{u}(N)$ they equal $1/(2\pi) = 0.159155$; on a test $SU(12)$ matrix near $-1$, $D_w^{(\sigma)}$ has $\det = 1$, is unitary, and satisfies the exact lower bound of Lemma TAIL.
2. Exact `fractions.Fraction` arithmetic verified $(11/4)^4 < 64$ (for $2e^{4/3} < 8$), $(4853/2000)^2 > 28/5$ (for $\Delta_0(7/5) > 0$), $(5/2)^5 > 60$ (for $\Delta_1(\frac{12}{\lambda}+3, \lambda) > 0$ on $\lambda \in [1, 2]$), and on $\mathbb{Z}_4^4$ that the Proposition P11 configuration modifies zero coarse links and gives $E = 32$, $T = 384$, $4T/E = 48.0$.

---

## Ladder update

Proposed updates to `library/ladders/LANGEVIN.md` (the lead decides):

| Rung | Statement | Status after row 1764 | Row | Gate |
|---|---|---|---|---|
| **LV5b** | `(FG-typ)`: $\gamma(V) \ge \gamma_f > 0$ on a good set $G$ defined by finitely many tests on $V$ (or annealed on $U$), $\lambda \in [1,2]$, $L=2$, stiff kernel $a > 0$, uniform in $N \ge N_0$ and volume | **REFUTED (PROVED, author only, unchecked).** Theorem 1: for all finite $a \ge \frac{12}{\lambda}+3$ (all $a \ge 15$ on $\lambda \in [1,2]$; $a \ge 9$ at $\lambda = 2$), $\sup_V \gamma(V) \le C_1' e^{-\Delta_1 N} \to 0$ uniformly in $M' \ge 2$ — **no non-empty good set $G$ exists**. Theorem 2: for **all** finite $a \ge 7/5$ and **all** $\lambda > 0$, $\mu'\{V : \gamma(V) \le C_2' e^{-\Delta_0 N/2}\} \ge 1 - e^{-\Delta_0 N/2}$, refuting `(FG)` and ruling out any $G$ with $\limsup \mu'(G) > 0$. Theorem 4: rules out high-probability annealed sets, spectral small-field sets ($\gamma = 0$), and sector-pinned sets ($\mu_V \le e^{-q_* M'^4}$). Hard kernel $a = +\infty$ and soft $a \in [0, 7/5)$: reduced by Theorem 3 (WIND-P) to $\mu_V(U_{p_*} \in B_{2\varepsilon}) \to 0$ (open). | 1764 | cross-provider check |
| **LV5** | Fluctuation gap for $\mu_V$ | **Sup form and `(FG)` REFUTED** for all finite $a \ge 7/5$ and all $\lambda > 0$ (Theorems 1–2, unchecked); Proposition S soft window $2aL < 1$ ($a < 1/4$ for $L=2$) remains the only valid finite-$a$ regime for full $SU(N)$ Langevin Poincaré. | 1746, 1764 | cross-provider check |
| **LV5a** | Theorem B′ (floor form) | Still valid as a conditional implication (check 1759), but its hypothesis `(B1')` with $p_k \to 0$ is **vacuously unsatisfiable** on $SU(N)$ for any finite kernel $a \ge 7/5$ (Theorem 2). | 1746, 1764 | done / blocked by LV5b |
| **LV5c** | Two-cut threshold of the centre-frustrated ring | No longer needed to refute `(FG)` or `(FG-typ)` for stiff finite $a$ on $SU(N)$ (center-winding kills even $V \equiv I_N$ with a one-cut spectrum); remains relevant only if the ladder switches to $U(N)$ (planar limit only) or adds $\mathbb{Z}_N$ center-hop moves. | 1746, 1761, 1764 | reassess |
| **LV5d** | `(FG-rar)` | **Superseded / moot** for the continuous $SU(N)$ Langevin Poincaré constant at $a \ge 7/5$: by Theorem 2, the bad set $\{V : \gamma(V) < \gamma_f\}$ has $\mu'$-probability $\ge 1 - e^{-\Delta_0 N/2}$, not $\le n_c e^{-\kappa N}$. | 1764 | pause |
| **LV5e** | Fixed-$N$ polymer form | Blocked for continuous $SU(N)$ Langevin Poincaré at large $N$ and $a \ge 7/5$; survives only at fixed small rank (such as $SU(2)$, where $W_\varepsilon \equiv 0$) or with modified dynamics. | 1764 | pause |

**Reroute advice (`ARGUED`, grounded in Theorems 1–4).**
1. **Stop targeting the full continuous $SU(N)$ Langevin Poincaré constant $\gamma(V)$ (and, via Theorem 3, likely $\gamma(\mu_\lambda)$ itself at weak coupling $\lambda \in [1, 2]$) uniformly in $N \ge N_0$ for any stiff finite kernel $a \ge 7/5$.** The failure is not caused by rare bad backgrounds (second wells or two-cut rings); it happens at **every** background $V$ (including $V \equiv I_N$) from the topological $\mathbb{Z}_N$ center-winding sectors of $\det = 1$.
2. **Audit `LV1`–`LV2b` against Theorem 3 (WIND-P).** Any positive bounded-range quadratic form $Q$ satisfying inequality (6) of row 1709 on $SU(N)$ implies a rank-uniform Poincaré gap $\gamma(\mu_\lambda) \ge \gamma_0 > 0$ for pure 4D $SU(N)$ Wilson theory ($a = 0$). By Theorem 3, if $\mu_\lambda(U_{p_*} \in B_{2\varepsilon}) \to 0$ as $N \to \infty$ at $\lambda \in [1, 2]$ (as expected below the bulk transition $\lambda_c \approx 2.78$), then **no** such form $Q$ can exist on $SU(N)$ at $\lambda \in [1, 2]$! (This explains why `LV2b` could not push $Q$ past the strong-coupling side.)
3. **Three logically surviving escapes (none proved here):**
   - **(E1) Jump-diffusion dynamics on $SU(N)$:** augment the Langevin Dirichlet form with single-link discrete center-shift jumps $U_e \mapsto z^{\pm 1} U_e$ (or work directly with an $SU(N)/\mathbb{Z}_N$ / adjoint observable restriction, noting that Lemma T′'s block force $D_w \Psi_V$ varies by only $O(1)$ across center sectors while Wilson traces $\tau(U_\ell)$ vary by $O(1/N)$). Requires rebuilding finite propagation speed (row 1709 (4)) and Bakry–Émery for the jump-diffusion generator.
   - **(E2) Switch to $U(N)$ for the planar limit ONLY:** on $U(N)$ the trace tangent removes the $\mathbb{Z}_N$ center-winding barrier in $\mu_V$, so Corollary B′-planar ($N \to \infty$ before volume) is not killed by Theorems 1–4. However, 4D $U(N)$ at fixed $N$ and weak coupling has a massless $U(1)$ photon in $\det(U_p)$ and cannot reach the fixed-$N$ exponential clustering target.
   - **(E3) Fixed rank $N = 2$ ($SU(2)$):** Theorems 1–4 are completely void at $N = 2$ ($W_\varepsilon \equiv 0$). That returns directly to the $SU(2)$ purity campaign (`(PUR-io)`), where large-$N$ rank is not a parameter.

RESULT: LV5b ((FG-typ)) and (FG) REFUTED for SU(N) at large N by Z_N center-winding metastability (PROVED, author only, unchecked): for every lambda > 0, L >= 1, M = LM' >= 3, and every stiff finite kernel a > 1/2 with a - 1/2 - (1/2)log(4a) > 12/lambda (explicitly every a >= 12/lambda + 3 for lambda in [1,2], so a >= 15 on [1,2] and a >= 9 at lambda = 2), Theorem 1 proves sup_V gamma(V) <= C_1' exp(-Delta_1 N) -> 0 uniformly in V and volume (no non-empty good set G exists); for every lambda > 0 and every finite a >= 7/5, Theorem 2 proves mu'{V : gamma(V) <= C_2' exp(-Delta_0 N/2)} >= 1 - exp(-Delta_0 N/2) -> 1 (refuting (FG) and any G with limsup mu'(G) > 0); Theorem 4 refutes high-probability annealed test sets, small-field spectral sets (gamma = 0), and sector-pinned sets (prob <= exp(-q_* M'^4)); Theorem 3 (WIND-P) extends the obstruction conditionally to all a in [0, +infty] (including hard kernel and pure Wilson, fully gauge-invariant) given single-plaquette spectral gap mu_V(U_{p_*} in B_{2eps}) -> 0; Lemma R-cond and Proposition P11 close the check-1759 small-field and Q=E caveats for all N >= 2; all center-winding obstructions are VOID for compact U(1), U(N), and SU(2) and kinematic in dimension.
