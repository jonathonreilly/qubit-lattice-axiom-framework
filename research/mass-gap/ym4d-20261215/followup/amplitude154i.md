# AM154i. Plaquette tails and polar products between arbitrary endpoint states

22 December 2026 UTC. OpenAI Codex. Working proof. Keep the isotropic four-dimensional SU(2) Wilson cylinder of [TP153i §1](tube153i.md), probability Haar, spatial torus of side $s$, infinite stationary time, positive normalized transfer $P$ on the row probability $\mu$, $E=-\log P$ in lattice steps. Use $P$ with the vertex projection, including both spatial half weights before the Perron change. Denote by $L_b$ the range of $\mathbf1_{[0,b]}(E)$. It has finite dimension for every finite cutoff and finite $b$.

## 1. A bound for whole slabs

In an interval $[a,b]$ of positive integer length use any nonnegative face weights $u_f\le1/8$, on spatial faces including either end and on temporal faces of the interval. Put $h_f=1-\operatorname{ReTr}U_f/2$. For arbitrary unit second-norm endpoint functions,
$$
 \mathbb E\left[|v(X_a)z(X_b)|\exp(\beta\sum_f u_f h_f)\right]
              \le \exp(4\sum_f u_f).                                      \tag{1}
$$
The bound also holds with the face sum replaced by its conditional mean given any record containing both endpoint rows. No quotient of two small prior probabilities occurs.

Indeed let $K$ be the stationary path kernel marked by the exponential, from $a$ to $b$. Its operator norm bounds the pairing. At fixed cutoff it is Hilbert–Schmidt by boundedness of the continuous unmarked density and the mark. Glue $2n$ copies alternating orientations in $\operatorname{Tr}(K^*K)^n$. The endpoint Perron factors cancel exactly, leaving the ordinary time torus divided by the Perron value to power $2n(b-a)$. Each face gets total coefficient at most $1/4$, since only the end spatial faces can be doubled. In [TM138 (1)](tails138.md) choose each face independently with probability four times its total coefficient, use Jensen and apply the moment at $1/4$ to the chosen set. The resulting factor is at most $\exp(8n\sum u_f)$ by multiplying the expected factors of two. The unmarked normalized trace tends to one by simplicity and compactness. Take the $2n$th root and let $n$ tend to infinity. Conditional Jensen proves the variant. This extends the marked crossing argument of [AC24](crossing24.md) to mixed face lists and non-symmetric intervals.

For a function $B$ of row zero and $v\in L_x,z\in L_y$,
$$
 \langle v,B z\rangle_\mu
 =\mathbb E\big[\overline{(P^{-p}v)(X_{-p})}\ B(X_0)
                             (P^{-q}z)(X_q)\big],                       \tag{2}
$$
for nonnegative integers $p,q$. Use the Markov property in both directions and the inverse **only on the two finite bands**. For unit inputs the product of endpoint norms costs at most $e^{px+qy}$. In particular the spatial exponential moment under $|v(X_0)|^2$ costs at most $e^{2x+4\sum u_f}$ for $p=q=1$. The same move need not represent a mark using links at other times.

Here is the failure of a possible shortcut. In counting coordinates use the symmetric positive matrix with entries $1,d,d,1-e$ in row order, $0<e<1/4$, $0<d<e^2$, normalized by its Perron value $\lambda$. Mark changes of state. The marked norm is $d/\lambda$. In the stationary Markov law tilted at the first endpoint by the square of the unit second eigenfunction the probability of a change is at least $e/(2\lambda)$. The second site has tilted probability at least $1/2$ by orthogonality to the leading unit vector, and the transition there has escape $1-(1-e)/\lambda$. The energy tends to zero as $e\to0$ even with $d=\exp(-1/e)$. Hence no constant times the marked norm suffices in general. This is a control outside the Wilson model.

## 2. The exceptional lists with both ends retained

Use [TA153i (1)](array153i.md), $K=w^2$, $r=J/(\beta K)$,
$H=\lfloor\min(w/8,\sqrt\beta/w)\rfloor\to\infty$, $rH\to\infty$, $\log(2N)=o(rH)$. Use its $N$ separated boxes in the geometry of [TU153i §1](uniform153i.md). Let $p=H$, $q=\lfloor\rho H\rfloor$, $0<\rho\le1$ fixed. Use the enlarged squares with margin $\lceil\sqrt\rho H\rceil$, the free longitudinal links strictly between $-p,q$, and the exterior $\mathcal F$ of [TR153i §1](relative153i.md). It includes the relative section records at every interior time and all temporal rails. Any row-zero $S$ of TR is allowed. Denote the array of polar products at zero by $\mathbf W$ and product probability Haar by $\nu$.

Let $Y_j=\mathbb E[\sum_f d_{jf}\beta |1-U_f|^2\mid\mathcal F]$ with the deterministic list weights of TR and TA §2. They have $\sum_f d_{jf}\le C J$ and $\sum_j d_{jf}\le C$ on each face. The latter count includes both neighbors of each transverse plane. With $A_j=\{Y_j>MJ\}$ and a sufficiently large absolute $M$, for every set $I$ and arbitrary unit endpoint functions,
$$
 \mathbb E\left[|v(X_{-p}) z(X_q)|\prod_{j\in I}1_{A_j}\right]
                  \le e^{-c J|I|}.                                     \tag{3}
$$
Use (1) conditionally with $u_f=2a\sum_{j\in I}d_{jf}$ for small fixed $a>0$, then charge $\exp(-aMJ|I|)$. This allows $M$ to be fixed before $\rho$.

Write $k_{\mathcal F}$ for the density of $\mathbf W$ given this exterior. For small fixed $\rho$,
$$
 \sup_{\|v\|_2,\|z\|_2\le1}
 \mathbb E\left[|v(X_{-p})z(X_q)|\,\|k_{\mathcal F}-1\|_\infty\right]
 \le C N e^{-(3-C\sqrt\rho)rq}+e^{-cJ}.                               \tag{4}
$$
For $\rho=1$ the first term may be replaced by $CN e^{-c rH}$. Indeed the TR score at $Y_j\le MJ$ is at most $\beta K(1/p+1/q)(1+C\sqrt\rho)$, and at equal lengths at most $C\beta K/H$. Its changing axes preserve all recorded relative data. Multiplication of the $2J$ Fourier matrices as in TA (6) gives the first exponential per good box. On every box a rotation only at zero preserves the same records and gives density error at most $B=C(1+r^{-3/2})$ by TA §3. Conditional independence now bounds the error by
$(1+\delta)^N\prod_j(1+B1_{A_j})-1$ with $\delta$ the good error. Expand and use (3). The endpoint pairing of the empty term is at most one. Since $B=O(1+H^{3/2})$, $J/(rH)\to\infty$, the total exceptional correction is at most $e^{-cJ}$ after decreasing $c$. All arguments allow omission of the relative data. In particular (4) bounds the sum over simultaneous failures without a product of marginal probabilities.

## 3. Uniform action on an entire band

Let $F(S,u)$ be a scalar or finite matrix function with $\sup_S\int\|F(S,u)\|_{\rm op}\,d\nu(u)\le1$ and $\bar F(S)$ its Haar integral. With spectral cutoffs acting componentwise,
$$
 \|\mathbf1_{[0,x]}(E)\,[F(S,\mathbf W)-\bar F(S)]\,
                   \mathbf1_{[0,y]}(E)\|_{\rm op}
 \le e^{px+qy}\big(CN e^{-(3-C\sqrt\rho)rq}+e^{-cJ}\big).            \tag{5}
$$
Use (2), then condition on $\mathcal F$ and apply (4) to the Euclidean lengths of the endpoint vectors, after normalization. For unbounded multipliers the left means the compressed form. Absolute integrability follows from the same estimate with the constant term retained. Thus for any fixed $0<\eta<3$, $y\le(3-\eta)r$ and $x\le c_0\eta^3 r$ with small enough absolute $c_0$, the bound is $e^{-c\eta^3 rH}$ eventually. Take $\rho$ a small multiple of $\eta^2$. Here centering uses **Haar**. This proves suppression with side data even between arbitrary states of the indicated two bands. It does not replace the vacuum conditional mean of TR by its Haar counterpart on every rare record.

There is a stronger norm consequence without paying for the number of tests. Let $x\le c_1 r$ for sufficiently small absolute $c_1$. For any finite orthonormal family $f_j$ in $L^2(\nu)$ and arbitrary $v_j\in L_x$,
$$
 \left|\,\left\|\sum_j f_j(\mathbf W)v_j\right\|_2^2-\sum_j\|v_j\|_2^2\,\right|
                  \le e^{-c rH}\sum_j\|v_j\|_2^2 .                      \tag{6}
$$
In (2) expand the square with $p=q=H$, then condition. At density one, integration in $u$ gives the sum of inner products of the two endpoint lists and its expectation is $\sum\|v_j\|^2$. The difference is bounded by $\|k_{\mathcal F}-1\|_\infty$ times the product of their Euclidean lengths by Haar Cauchy and orthonormality. Use (4) with equal lengths. This argument even allows a family $f_j(S,u)$ orthonormal in $u$ for each $S$. Applying a separate entrywise bound would have lost a factor depending on the number of tests. On class functions and neutral inputs with no side dependence the products remain neutral.

All the uniformities in (3)–(6) concern the stated geometries and scale windows. These results do not bound the low spectral dimension from above or establish the physical rate.
