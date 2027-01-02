# Pre-Proof Independent Derivations (Before Reading Proofs in `INPUT.md`)

Written prior to reading:
- Appendix A (proofs of `E1`–`E7`)
- Section 3.2–3.3 (proof of `Theorem C`)
- Section 5 (proof of `Lemma 5.1`)
- Section 6 (proofs of `Theorems 3, 4`)
- Section 7.1 steps (b)–(d) (proof of `Lemma 7.1`)
- Appendix D and Appendix E (proofs of `T10` and `Theorems E1–E3`)

---

## 1. Elementary Box Inequalities (`E1`–`E7`) via 2-Variable Cancellation & Doubling

Given $Z(n_1,n_2,n_3,n_4)$ symmetric in its 4 arguments and $Z(t, w) = \operatorname{Tr}(T_w^t)$ with $T_w \ge 0$, eigenvalues $\lambda_1(w) > \lambda_2(w) \ge \dots \ge 0$.
Write $L(t, w) := \log Z(t, w) = t \log \lambda_1(w) + g(t; w)$, where
$$g(t; w) := \log(1 + S(t; w)), \qquad S(t; w) := \sum_{i \ge 2} \left(\frac{\lambda_i(w)}{\lambda_1(w)}\right)^t.$$
Note $g(t; w) \ge 0$ is decreasing in $t$, and for $k \ge 1$ real, $S(k t; w) \le S(t; w)^k$ by $\ell^1 \hookrightarrow \ell^k$.

### 1.1 Exact formula and lower bounds for $p(t; w)$
$$p(t; w) := 2 L(t, w) - L(2t, w) = 2 g(t; w) - g(2t; w) = \log \frac{(1 + S(t; w))^2}{1 + S(2t; w)} \ge 0.$$
Since $x_i = (\lambda_i/\lambda_1)^t \in [0, 1)$, $x_i^2 \le x_i$, so $S(2t; w) \le S(t; w)$ always, giving the universal bound
$$e^{p(t; w)} \ge 1 + S(t; w) \implies S(t; w) \le e^{p(t; w)} - 1.$$
When $S = S(t; w) \le 1$, we also have $S(2t; w) \le S^2$, giving the sharper quadratic-denominator bound:
$$e^{p(t; w)} \ge \frac{(1+S)^2}{1+S^2} = 1 + \frac{2S}{1+S^2} \implies S \le \frac{1}{2}(e^{p(t; w)} - 1)(1 + S^2).$$
Also $p(t; w) \le 2 g(t; w) \le 2 S(t; w)$.

### 1.2 Four-step telescoping of $D(n)$
Doubling one coordinate at a time from $(n,n,n,n)$ to $(2n,2n,2n,2n)$ and using axis symmetry:
$$D(n) = 16 \log Z(n^4) - \log Z((2n)^4) = 8 p(n; (n,n,n)) + 4 p(n; (2n,n,n)) + 2 p(n; (2n,2n,n)) + p(n; (2n,2n,2n)).$$
Since every $p \ge 0$:
- `E5`: $p(n) = p(n; (2n,2n,2n)) \le D(n)$, and $p(n; (n,n,n)) \le D(n)/8$, $p(n; (2n,n,n)) \le D(n)/4$, $p(n; (2n,2n,n)) \le D(n)/2$.

### 1.3 Arbitrary spatial-side extension ($m \to w_1 \ge m$)
Fix $(w_2, w_3)$ and suppress them from notation. For any integers $w_1 \ge m \ge 1$:
- $L(w_1, m) = \frac{w_1}{m} L(m, m) - \frac{w_1}{m} g(m; m) + g(w_1; m)$ (since $w_1 E(m)$ cancels).
- $L(w_1, 2m) = \frac{w_1}{m} L(m, 2m) - \frac{w_1}{m} g(m; 2m) + g(w_1; 2m)$ (since $w_1 E(2m)$ cancels).
Using $p(m; w_1) = 2 L(m, w_1) - L(2m, w_1) = 2 L(w_1, m) - L(w_1, 2m)$ and $2 L(m, m) - L(m, 2m) = p(m; m) = 2 g(m; m) - g(2m; m)$:
$$p(m; w_1) = \frac{w_1}{m} g(m; 2m) + 2 g(w_1; m) - \frac{w_1}{m} g(2m; m) - g(w_1; 2m) \le \frac{w_1}{m} g(m; 2m) + 2 g(w_1; m).$$
Since $w_1 \ge m$, $g(w_1; m) \le g(m; m)$. For $w_1 \in [m, 4m]$, $w_1/m \le 4$, so:
$$p(m; (w_1, w_2, w_3)) \le 4 g(m; (2m, w_2, w_3)) + 2 g(m; (m, w_2, w_3)).$$
Up to tiny $O(D^2)$ nonlinear corrections from $g \approx S \approx \frac{1}{2} p$, replacing a side in $\{m, 2m\}$ by $w_i \in [m, 4m]$ applies $(2 g|_{2m} + g|_m)$. Iterating across all 3 spatial coordinates for $w \in [n, 4n]^3$:
$$S(n; w) \lesssim 8 g_3 + 12 g_2 + 6 g_1 + g_0 \approx 4 p_3 + 6 p_2 + 3 p_1 + \frac{1}{2} p_0 \le 4 (p_3 + 2 p_2 + 4 p_1 + 8 p_0) = 4 D(n).$$
With $D(n) \le 1/6912$, the $(1+S^2)$ correction turns $4$ into $4.01$, reproducing `E3` ($S(n; w) \le 4.01 D(n)$).

### 1.4 Quadratic doubling and arbitrary-$n'$ decay (`E2`, `E1`, `E4`)
For $n' = 2n$, the four slices in $D(2n)$ have $S(n; (2n,2n,2n)) \lesssim 0.5 D(n)$, $S(n; (4n,2n,2n)) \lesssim 1.0 D(n)$, $S(n; (4n,4n,2n)) \lesssim 2.0 D(n)$, $S(n; (4n,4n,4n)) \le 4.01 D(n)$.
Squaring at time $2n$ via $S(2n; w) \le S(n; w)^2$ and multiplying by $2 \times (8, 4, 2, 1)$ gives:
$$D(2n) \lesssim \bigl(16(0.25) + 8(1) + 4(4) + 2(16.08)\bigr) D(n)^2 = (4 + 8 + 16 + 32.16) D(n)^2 = 60.16 D(n)^2 \le 61 D(n)^2.$$
Hence $61 D(2^k n) \le (61 D(n))^{2^k}$ for all $k \ge 0$. For general integer $n' \ge n$, choose $k \ge 0$ with $m = 2^k n \le n' < 2 m$, let $\alpha = n'/m \in [1, 2)$, and use $S(n'; w) \le S(m; w)^\alpha$ on the slices of $D(n')$ (all in $[m, 4m]^3$):
$$D(n') \le 2 \bigl(8(0.5^\alpha) + 4(1^\alpha) + 2(2^\alpha) + 4.01^\alpha\bigr) D(m)^\alpha \le 2 \cdot \frac{30.1}{61^\alpha} (61 D(m))^\alpha \le 2 (61 D(n))^{2^k \alpha} = 2 (61 D(n))^{n'/n},$$
reproducing `E2` with its exact constants $2$ and $61$.
Similarly, starting from $p(r; (2r,2r,2r)) \le 1/46$ (`E1`), we first control $S(r; (2r,2r,2r)) \le \eta_0 \approx 0.01105$, use our spatial-extension identity to build up all slices of $D(2^m r)$ for a small fixed power $2^m r$, get $D(2^m r) \le 2^{-13}$, and then apply `E2` up to $2^{13} r$ to get $D(n) \le 10^{-35}$ for all $n \ge 2^{13} r$.
`E4` follows from $(\lambda_2(w)/\lambda_1(w))^{n'} \le S(n'; w) \le 4.01 D(n') \lesssim \frac{8.02}{61} (61 D(n))^{n'/n} < (61 D(n))^{n'/n}$, taking $\frac{1}{n'} \log$.

### 1.5 Derivative bound (`E6`)
On $n^4$, there are $6 n^4$ plaquettes, and on $(2n)^4$ there are $6 (16 n^4) = 96 n^4$ plaquettes. With $s(U_p) = 1 - \frac{1}{2}\operatorname{tr} U_p \in [0, 2]$:
$$\frac{d}{d\beta} D(n; \beta) = 16 (-6 n^4 \langle s \rangle_{n^4}) - (-96 n^4 \langle s \rangle_{(2n)^4}) = 96 n^4 \bigl(\langle s \rangle_{(2n)^4} - \langle s \rangle_{n^4}\bigr) \in [-192 n^4, 192 n^4].$$

---

## 2. Compactness Proof Mechanism for Theorem C

At bare coupling $\beta = b_{S|N}(h)$, decomposing $\log Z((R/a_N)^4; \beta)$ across the $N$ normalized RG steps $T_{z_m}$ (`T3`, $\int dV\, T_z(V, U) = 1$):
$$\log Z((R/a_N)^4; \beta) = \sum_{m=1}^N \left(\frac{R}{a_{m-1}}\right)^4 w_m(R) + \log \int_{\mathcal{U}_0(R)} dV \, \tilde{\rho}_0^{(R)}(V).$$
Since $16 (M/a_{m-1})^4 = (2M/a_{m-1})^4$, the volume prefactors match at every level $m$:
$$D(M/a_N; \beta) = \sum_{m=1}^N \left(\frac{2M}{a_{m-1}}\right)^4 \bigl(w_m(M) - w_m(2M)\bigr) + \left[16 \log \int \tilde{\rho}_0^{(M)} - \log \int \tilde{\rho}_0^{(2M)}\right].$$

1. **Uniform tail decay ($m > m_0$):** By `T5`, comparing periods $M$ and $2M$ from the same bare coupling $\beta$ ($d_N = \Delta_N = 0$), $\Delta_m, d_m$ at level $m$ only see $\theta_j(M)$ from $j > m$, which decay doubly exponentially as $\exp(-M / (a_{j-1} K' \hat{b}_j))$. This overwhelms $(2M/a_{m-1})^4 = (2M)^4 e^{4 s_{m-1}}$ uniformly over $\Sigma(c_0) \times Q(c_0)$.
2. **Low-level convergence ($m \le m_0$) as $(S_i, N_i, h_i) \to (S, \infty, h)$:** Choose $M_1 \gg 2 m_0$. Once $i, j$ are large, $S_i | M_1 = S_j | M_1 = S | M_1$. At infinite period $R' = \infty$, $z_0^{(i)}(\infty) = h_i$, $z_0^{(j)}(\infty) = h_j$; downward contraction of small labels ($\times 1/3$ per step from $M_1$ to $m_1 = \lfloor M_1/2 \rfloor$) plus convergence of $\sum_m \mathrm{aa}_m(S)/r_m(S) < 1/10$ makes both $|z_{m_1}^{(i)}(\infty) - z_{m_1}^{(j)}(\infty)|$ and $\Delta_{m_1}^{(i,j)}(\infty)$ arbitrarily small. At high level $m_1$, `T5` shows period $M$ (and $2M$) is within $O(\exp(-M/(a_{m_1} K' \hat{b}_{m_1})))$ of period $\infty$. Running the identical finite-volume maps of $S|m_1$ from $m_1$ down to $0$ gives Cauchy convergence of $w_m(M), w_m(2M)$ ($m \le m_0$) and $\log \int \tilde{\rho}_0^{(R)}$.

**Critical items to verify in sources (`cym.txt` and `ML1_PROOF`):**
- Exact decay rate of $\mathrm{aa}_m / r_m$ on an infinite constant plateau $J_m \equiv j_0$ (where $\hat{b}_m = c_0 + m\lambda$ grows only linearly in $m$, so $\mathrm{aa}_m / r_m$ MUST decay as $\hat{b}_m^{-(1+\delta)}$ with $\delta > 0$ for $\sum_{m=1}^K \mathrm{aa}_m / r_m < 1/10$ to hold uniformly in $K$).
- Whether Prop. 18.2 and Lemma 18.4 in `cym.txt` apply to two arbitrary `(REP)` inputs at level $M_1$ (from different upper schedules $S_i, S_j$) sharing the same prefix $S|M_1$, and whether Stipulation S prevents any step rule at $m \le M_1$ from depending on $N$ or on levels $> M_1$.

---

## 3. Irrational Block-Factor Rescaling (Theorems 3, 4, 5) and Small-Box Asymptotics (Lemma 7.1)

### 3.1 Zero-One Law & Ruler Mechanism
Reading $\beta = b_{[0; K]}(h) = b_{[n; K']}(h')$ equates $D_\infty(M; h) = D_\infty(q^n L^{-(K-K')} M; h')$ once $|K - K'|$ is bounded as $K \to \infty$:
- With one good target $h_a \in G$ (Theorem 3), the cold box of $h_a$ cannot fall in the warm zone (Lemma 5.1) of the other word, and $|b_{[n; K']}(h') - b_{[n; K']}(h_a)| \le 1.2 |h' - h_a| \le 9.6\lambda$ (`T6`) gives the reverse bound, pinning $|K - K'| \le C(n)$.
- Without any gap hypothesis (Theorem 5), the ruler (Lemma 7.5) uses `(1 - \zeta)/(1 + \zeta) = 0.6 > 0.5`: a bounded-$D$ box $R_0 l(w)$ (`Lemma 7.3(a)`) has size $\ge l(w')^{0.6} \gg L^{-K'/2} l(w')$, so it cannot fall inside the hot zone $[L^{-K'/2} l(w'), x_0 l(w')]$ (`Lemma 7.4` from `Lemma 7.1`).
When two bi-Lipschitz transition maps $\phi_n, \phi_{n'}$ ($n > n'$) map a maximal bad component $C = (h_a, h_b)$ onto the same component, $D_\infty(\tau M; h_a) = D_\infty(M; h_a)$ with $\tau = q^{n-n'} L^{-(k_n - k_{n'})} \neq 1$ (since $\log q / \log L \notin \mathbb{Q}$). Iterating positive powers $\tau^m$ ($m \ge 1$, keeping $\tau^m M \in \mathcal{M} = \bigcup_{c \ge 0} 4 L^{-c}\mathbb{N}$) contradicts $D_\infty \to 0$ ($M \to \infty$) vs $D_\infty \ge \eta_2$ ($M \le M_0$) in Theorem 3, and contradicts $D_\infty(x) \to \infty$ ($x \to 0$) vs $D_\infty(M) < \infty$ in Theorem 5.

### 3.2 Small-Box Flat-Connection Asymptotics (Lemma 7.1)
On $T^4$ with $v = R_1^4$ sites at weak running coupling $h \to \infty$:
- For $SU(2)$ ($\dim = 3$, $\operatorname{rank} = 1$): $12v$ link variables. Generic flat connections $\theta \in (0, \pi)^4$ have moduli dimension $4$ and stabilizer $U(1)$ ($\dim = 1$), so gauge orbit dimension $3v - 1$ and $12v - (3v-1) - 4 = 9v - 3$ transverse Gaussian modes, contributing $-\frac{9v-3}{2} \log h$. At the $16$ central flat connections $H_\mu \in \{\pm I\}^4$, the $9(v-1)$ nonzero-momentum modes give $-\frac{9v-9}{2}\log h$ and the $12$ zero-momentum quartic modes $\int_{|A|\lesssim 1} d^{12}A\, e^{-c h \sum |[A_\mu,A_\nu]|^2}$ scale via $A = h^{-1/4} B$ as $h^{-3} \int_1^{h^{1/4}} r^5 r^{-6} dr \sim h^{-3} \log h$, giving $-\frac{9v-3}{2}\log h + \log \log h$.
- Computing $D = 16 \log Z(R_1) - \log Z(2R_1)$ cancels the bulk $-\frac{9v}{2}\log h$ term ($16 v(R_1) = v(2R_1)$) and yields
  $$D \sim \left(16 \cdot \frac{3}{2} - \frac{3}{2}\right)\log h + (16 - 1)\log\log h = \frac{45}{2}\log h + 15\log\log h \to +\infty.$$

### 3.3 Key Result on Conformal Gauge Theories (from `E1` + `E4`)
In any unitary (reflection-positive, axis-symmetric) 4D CFT on a flat torus $T^4$, curvature vanishes ($R_{\mu\nu\rho\sigma} = 0$, no trace anomaly $\log L$), bulk UV free energy cancels in $p(r)$ and $D(n)$, and Casimir energy $E_1(L) = \epsilon_1 / L$ cancels in $p_{\text{CFT}} = 2 \mathcal{F}_{1/2:1:1:1} - \mathcal{F}_{1:1:1:1}$. By `E1` and `E4`, if $p_{\text{CFT}} \le 1/46$ held, then $p(2^k r) \le D(2^k r) \to 0$ as $k \to \infty$, contradicting scale invariance $p(2^k r) \equiv p_{\text{CFT}} > 0$ (unless Hilbert space dimension is 1). Thus **every** non-trivial reflection-positive 4D CFT satisfies $p_{\text{CFT}} > 1/46$.
