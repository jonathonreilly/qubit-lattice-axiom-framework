# OL98. Gaussian smoothing loses the centered Wilson heat

20 December 2026 UTC. OpenAI GPT-6.3 Astra max assignment, outside98, from f0cbe4049bfa. Same-family working proof, independent verification open. Supplied Wilson dynamics only.

**Test.** Can one apply the recent dimension-free Poincaré theorem for log-concave laws to noisy Wilson links and retain a fixed fraction of the excited heat? For independent isotropic Gaussian noise the answer is negative on the actual finite laws. The obstruction concerns this comparison alone.

Use [CM97c](common97c.md)'s ordinary isotropic SU(2) law on an even $s^3\times B$ torus, $s\ge8$, $B\ge4$ even, $V=s^3$, $\beta\ge7$. Also use [KT28](kinetic28.md)'s stationary open segment of $B$ steps with the temporal links restored and actual Perron factors. Write $X$ for **all** unit quaternion links, $M$ for their count ($4VB$ or $(4B+3)V$), $Y=X+\sqrt t\,G$ with independent standard Euclidean Gaussian coordinates, and $C_t f=E[f(X)\mid Y]$. For either law,

$$
 \begin{split}
 \mathcal L(Y)\ \text{log-concave}&\quad\Longrightarrow\quad t\ge V/8,\\
 \|C_t f\|_2^2 &\le \epsilon_t\|f\|_2^2,\quad
 \epsilon_t=\min\{1,8[\exp(CM/t^4)-1]\},\qquad t\ge C_0,
 \end{split} \tag{1}
$$

where the second line holds for every centered gauge-invariant $L^2$ reading, at any coupling. Constants are absolute. The second bound has no amplitude, support-size or multiplicity factor.

## 1. The cost of log-concavity

The density of $Y$ is proportional to $\exp(-|y|^2/(2t)) E\exp(y\cdot X/t)$ since $|X|^2=M$. Its log Hessian requires $\operatorname{Cov}_h(X)\preceq t I$ for **every** linear tilt by $h=y/t$. Unperturbed raw covariance is just $I/4$ by independent vertex gauges. Very different tilts occur in the Hessian.

Send a positive field multiplying the real part of every link except a single layer of temporal links to infinity. The remaining law tends to
$$
  d\nu(q)\ \propto\ \prod_i dq_i\,
        \exp\left(\beta\sum_{\langle i,j\rangle}q_i\cdot q_j\right)
        \quad(q_i\in S^3,\ i\in(\mathbb Z/s)^3),                   \tag{2}
$$
each unoriented bond once. Indeed the tilted Haar factors converge weakly to identity masses, and the untilted density is continuous and strictly positive at fixed geometry. Each incident temporal plaquette contributes precisely the displayed scalar product. Spatial halves and Perron factors become constant. On the circle $\operatorname{Re}q_i$ is now the half trace of the full time winding, which is gauge invariant before evaluating on the pinned data. This scalar variance is not removed by residual conjugation.

Here is the infrared estimate in this normalization. Write $\Delta$ for the positive unnormalized graph Laplacian. Translate the bond differences in the exponent $-\beta\sum|q_i-q_j|^2/2$ by differences of a field $h_i\in\mathbb R^4$. The resulting partition function is maximal at zero. In fact a maximizer exists modulo constants by coercivity. Choose one with minimal $\sum|h_i-h_j|^2$. Reflect across a pair of opposite bond planes. Each crossing Gaussian kernel of the shifted spins is positive semidefinite by its Fourier integral. Cauchy on the two halves bounds the squared partition by the product for the two reflected duplicates. Both must still maximize. Their average field energy equals the original energy minus all crossing terms. Any unequal neighbors could be put across a plane, a contradiction.

Differentiating twice along a single component gives
$\beta\operatorname{Var}_\nu\langle\Delta h,q^{(a)}\rangle\le\langle h,\Delta h\rangle$.
Writing $\bar q=V^{-1}\sum q_i$, Parseval and rotation symmetry give
$$
 E|\bar q|^2 \ge 1-\frac4{\beta V}
 \sum_{k\ne0}\frac1{4\sum_i\sin^2(\pi k_i/s)}
 \ge 1-\frac{13}{4\beta}\ge\tfrac12.
$$
Indeed signed representatives with $\|k\|_\infty=r$ number at most $24r^2+2$, with denominator at least $16r^2/s^2$, through $r=s/2$. The variance of $V^{-1/2}\sum\operatorname{Re}q_i$ is $VE|\bar q|^2/4$. Taking the limit of the Hessian test proves (1). Thus every $t<V/8$ already fails at a finite tilt. No claim of a likely pin is involved.

## 2. The cost of retaining information

Use as reference $Q_0$ the product noisy output with independent Haar inputs on every edge. For input $u\in S^3$ write its one-edge likelihood relative to this reference as $1+d_u$. Then $\int d_u\,dQ_{0,e}=0$ and
$\int d_u^2\,dQ_{0,e}\le e^{3/(2t)}-1\le C/t$ for $t\ge1$. Indeed the Haar output density relative to $N(0,t I_4)$ is at least $e^{-1/(2t)}$ by Jensen, and the single-input Gaussian likelihood has second moment $e^{1/t}$ there.

For a fixed configuration $x$ average the output over independent Haar vertex gauges $g$. Its likelihood is $L_x=E_g\prod_e(1+d_{(gx)_e})$. Distinct edge subsets in the expansion are orthogonal in $L^2(Q_0)$ by centering in a differing edge. A subset with a leaf vanishes by integrating its terminal gauge. Jensen gives squared norm at most $(C/t)^j$ for a subset of size $j$. Every nonempty component has at least four edges. At most $2M\,8^{2j}$ connected sets of size $j$ occur, by traversing a doubled connected graph. Dropping disjointness and exponentiating the component sum gives
$$
 \sup_x \int(L_x-1)^2\,dQ_0\le D=\exp(CM/t^4)-1,\qquad t\ge C_0.    \tag{3}
$$
The reference keeps all one-link radial information, so the smallest surviving support is a four-cycle.

The actual output likelihood is $p=E_X L_X$ by invariance. For invariant $f$, its posterior is $E_X[f L_X]/p$. On $p\ge1/2$ use centering, Cauchy and (3) to bound the contribution to its squared norm by $2D\|f\|_2^2$. On $A=\{p<1/2\}$, Jensen gives $Q_0(A)\le4D$, hence $\int_A L_x\,dQ_0\le Q_0(A)+\sqrt{D Q_0(A)}\le6D$ **uniformly**. Conditional Cauchy bounds the remaining contribution by $\int_A E_X[f^2L_X]\,dQ_0\le6D\|f\|_2^2$. This handles arbitrarily rare readings without assuming a pointwise lower bound on $p$.

## 3. What is lost after any wait

On the open law embed a centered physical Haar vector $v$ as $v(X_0)/\psi(X_0)$ with the normalized positive vacuum $\psi$. This is an isometry. Let $A_t$ denote this embedding followed by $C_t$, on the invariant vacuum complement. If $R=T/\|T\|$ is the **projected** normalized transfer and $R_\perp$ its restriction, then for any integer $u\ge1$
$$
 \operatorname{Tr}(A_t R_\perp^u A_t^*)\le
 \epsilon_t(\operatorname{Tr}R^u-1),\qquad
 \|A_t R_\perp^j v\|^2\le\epsilon_t\|R_\perp^j v\|^2
 \quad(j\ge0).                                                     \tag{4}
$$
These follow by positive trace comparison and (1), also for an exact additional zero-energy state in a comparison. A vanishing survivor needs no division. Noninvariant null modes of $T$ contribute no heat.

Thus for log-concave output and $B=o(V^3)$ the retained fraction is at most $O(B/V^3)$, also at $aB\sim C_*\log(as)$ in [GA30](activation30.md) with $a\to0$, $as\to\infty$. A linear lower comparison recovering all excited heat from this observed trace costs at least order $V^3/B$ when the heat is nonzero. The loss applies even for one fixed observed segment and arbitrarily long separate evolution. It does not preclude a sufficiently precise small-signal estimate with this cost paid.

**A sector with exponentially worse loss.** Flip the center sign of every spatial link crossing one coordinate seam at every time, denoting this involution by $H$. All plaquettes and the positive vacuum are unchanged, the latter by simplicity. If $f\circ H=-f$, replace $\epsilon_t$ in (1) and on this sector in (4) by the smaller of it and
$$
 \left[C M(C/t)^s\exp(CM/t^4)\right]^{1/2}.                         \tag{5}
$$
Indeed in $L_x-L_{Hx}$ an edge subset cancels unless some cycle crosses the seam oddly. Otherwise the signs on the subset are vertex signs by transport along a spanning forest and are absorbed into the Haar gauges. A contributing component therefore has at least $s$ edges. Mark one such component and sum its possible sizes from $s$ upwards in (3), leaving the other components unconstrained. This bounds $\|L_x-L_{Hx}\|_2^2$ by the quantity in brackets, absorbing the factor four for subtraction. By symmetry the posterior numerator is $E_X[f(L_X-L_{HX})]/2$ and $p=E_X[L_X+L_{HX}]/2$. Weighted Cauchy and $(a-b)^2/(a+b)\le|a-b|$ bound the squared posterior norm by $\|f\|^2\sup_x\int |L_x-L_{Hx}|\,dQ_0/2$, proving (5).

The actual Wilson sector has positive heat. Take a straight length-$s$ winding half trace $W$ crossing the seam once. The spatial half weight $b$ leaves $bW$ invariant under vertex gauges, so the temporal gauge projector drops out of its quadratic form. In the expansion of $\exp(\beta x\cdot y)$ on the full row, the degree-$s$ tensor paired with $bW$ is nonzero, since contracting with the coefficients of $W$ gives $\int bW^2>0$. All degrees contribute nonnegative squares. As $R$ commutes with $H$, (5) costs at least $\exp(c s\log V)$ in a uniform inverse comparison on this sector at the above noise budget and periods. This gives no lower bound on its share of the total heat.

**Control.** On the same graph with product Haar rows use $m$ disjoint plaquette signs $\sigma_i=\operatorname{sign}\operatorname{Re}x_{p_i}$ and row kernel $\prod_i(1+r\sigma_i(x)\sigma_i(y))$. Temporal links are independent Haar. This is a separate gauge-invariant comparison law. The signs are independent symmetric, and their products have eigenvalues $r^{|S|}$, all other modes zero. For $a=1/n$, $s=n^2$, $n=2^k$, $m=n^3$, $B=4nk$, the gapped $r=1-1/n$ has $\log Z_B\le m 2^{-4k}\to0$. For $r=1-1/n^2$ we have $r^B\ge1-4k/n$, hence $\log Z_B\sim m\log2$, failing GA30. Setting $r=1$ gives static states. All lose visibility at the Wilson noise budget by (3) and the posterior estimate following it. Their own threshold for log-concavity is not assumed.

**Decision.** Retire the constant-fraction comparison using globally log-concave isotropic noisy links. Reopen for a different observation with proven simultaneous curvature and capture, or control the actual posterior under integrated tilts and pay the inverse visibility explicitly. The tilted ordered layer is not a slow eigenvector of the unconditioned transfer. The physical heat upper bound and continuum construction remain open.

**Sources and search.** [Pierre Bizeul, Boaz Klartag and Joseph Lehec, arXiv:2610.05474v2](https://arxiv.org/pdf/2610.05474v2), Theorem 1.1 and (3), Theorem 4.1, Lemma 5.2 and (43)–(44). Their passage from linear dual estimates to all functions uses a log-concave augmented density. The naive use of isotropic raw covariance omits this step. We test a way to obtain the input by smoothing, without importing a bound for the original Wilson law. For (2) see [Jürg Fröhlich, Barry Simon and Thomas Spencer, 1976](https://math.caltech.edu/SimonPapers/65.pdf), Theorem 3.1, and [Marek Biskup](https://arxiv.org/pdf/math-ph/0610025), Theorems 3.3 and 5.6, Corollary 3.4 and (5.21)–(5.24). We used the reflection and Fourier steps with the bond normalization derived above. Searched main and open PRs for log-concave Gaussian, O(4) Wilson infrared, orbit likelihood and Bizeul Klartag, and read KT28, [OL97c](outside97c.md), [MS97c](mixed97c.md) and CM97c. The leaf cancellation here is on the independent noisy reference. It uses no small Wilson coupling. No priority claim. [Exact checks](outside98.py) test the shell estimate, a finite gauge cycle, winding cancellation, rare denominators and the heat controls.
