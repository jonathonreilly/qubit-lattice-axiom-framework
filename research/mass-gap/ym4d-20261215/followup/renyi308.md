# RV308. A one-cube vacuum test at Rényi order three halves

31 December 2026 UTC. Same-family working argument on [VG264 §§1–3](vacuum264.md), [VM263 §§2–4](median263.md) and [VP263 §§2–3](vac263.md), including their angular, conditioning and pressure inputs. [Exact certificate](renyi308.py). No empirical input, independent check or formal verification.

Use ordinary isotropic four-dimensional Wilson SU(2) with probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per face and $0<\beta<\infty$ fixed between volumes at each cutoff. On the dyadic spatial side $n$, $n/m\to\infty$ at inverse spacing $m$, let $R$ include both spatial half weights, temporal integration and division by the actual Perron value $\lambda_n$. Write $Z_t=\operatorname{Tr}R^t$. If
$$
          \limsup_m \frac{Z_{n/2}^3}{Z_{3n/4}^2}<2,                 \tag{1}
$$
the vacuum is simple in the total bounded positive-buffer match of the unselected stationary Gibbs laws of VG264. Both Perron and bulk factors cancel in (1), so the unnormalized integrals give exactly the same ratio. This is the exponential of the Rényi entropy of order $3/2$ at period $n/2$. Condition (1) implies $Z_{n/2}\le K<2$ eventually by $Z_{3n/4}\le Z_{n/2}$.

## 1. Delete a column at a continuity threshold

Suppose bounded local readings $F$ on dyadic even $\ell$-cubes, $\ell=O(m)$, $|F|\le1$, have invariant parts with variance bounded below on a subsequence. Take real gauge invariant readings. Put $w=n/64$. Use all signed orientations $Y_\sigma$ of the VM263 §2 smoothed averages on one $w$-cube. On the stationary cylinder they converge in probability to the same sequence of medians $c=c_m$, by VM263 §3 with $a=1/2$. That step needs only $K<2$ for the stationary correlation bound and for the median intervals to meet. The smaller threshold in VM263 is used later in the deletion.

On the ordinary $n^4$ torus all translates among the $64^4$ cells of
$V=\max_\sigma |Y_\sigma-c|$
agree up to $o(1)$ in second norm. Indeed (2) of VM263 applies to every shift on the cell grid, since any translation difference kills the zero Fourier atom and is bounded by two elsewhere. Take the fixed finite union over orientations and translations. Extract a weak limit of the law of $V$ at one cell. Choose a small **fixed** positive continuity point $t$ of that limit such that $|\Pi F-c|>2t$ has positive probability in the infinite law throughout the subsequence. This is possible by the assumed lower variance. Then $U=\{V>t\}$ is stationary-cylinder rare, has agreement of its indicators in all cells with probability tending to one on the ordinary torus, and has probability tending to one under the infinite law conditioned on $|\Pi F-c|>2t$ by VM263 (4). Indicator agreement follows by first allowing a fixed neighborhood of $t$, then shrinking it. No rate at the threshold is assumed.

Take $C=\lim n(\log\lambda_n-n^3P_\infty)$ on a further subsequence, finite by PE55 (1). Let $K_U$ be the single-cell marked time slab of duration $w$ in ordinary Perron units. By VM263 §4, $\liminf\|K_U\|\ge e^{-C/64}$. Let $A$ be the one-slab kernel with $U$ prohibited at **every spatial cell**. This is the hard deletion of VP263 §3. It is self-adjoint with a nonnegative kernel and $\rho=\|A\|\to1$, by testing the constant against the union of $64^3$ stationary-rare events. It need not be positive semidefinite.

On a further subsequence put
$$
 x=\lim(\operatorname{Tr}A^{32}-1),\qquad
 q=\lim(Z_{n/2}-\operatorname{Tr}A^{32}).
$$
Thus $x,q\ge0$, $1+x+q\le K$. The deleted column gives $q\ge e^{-C/2}$ by $\operatorname{Tr}K_U^{32}\ge\|K_U\|^{32}$. The pressure secants VP263 (4) give $C\le14\log(1+x)$. Explicitly the excited sum after division by $\rho^{32}$ tends to $x$. Each extension of a remaining side to infinity sends the accumulated pressure drop in $n^4$ units from $d$ to at most $2(d+\log(1+x))+o(1)$ by shortening to $n/2$ first. Start at zero and extend three sides. The initial change of the stationary pressure is $64\log\rho=o(1)$ in these units and the deleted bulk infimum is at most $P_\infty$. The hard-deletion inequalities follow by taking the penalty to infinity at fixed cutoff in the finite-penalty bound $C_m\le14\log(\operatorname{Tr}A_h^{32}/\rho_h^{32})-64\log\rho_h$ using Hilbert–Schmidt convergence. Consequently
$$
                         q\ge(1+x)^{-7}.                             \tag{2}
$$

## 2. Separate the two contributions before taking the third power

Set $L=A^{16}$ and $H=R^{16w}-L$. Both kernels are pointwise nonnegative and symmetric. The integral $\|LH\|_{\rm HS}^2=\operatorname{Tr}HL^2H$ on the full $n^4$ torus requires a $U$ somewhere and another cell with $U$ absent. In ordinary Perron units this is at most $Z_n$ times the disagreement probability, hence $o(1)$. Also $\operatorname{Tr}L^2\to1+x$ and $\limsup\operatorname{Tr}H^2\le q$ since $\operatorname{Tr}LH\ge0$ by pointwise positivity. Thus the two mixed traces in $\operatorname{Tr}(L+H)^3$ vanish by Hilbert–Schmidt Cauchy. The top eigenvalue of $L$ tends to one. Powering its remaining squared eigenvalues and using absolute eigenvalues for $H$ gives
$$
           \limsup Z_{3n/4}\le1+x^{3/2}+q^{3/2}.                     \tag{3}
$$

For $x,q\in[0,1]$ satisfying (2),
$$
             (1+x+q)^3\ge2(1+x^{3/2}+q^{3/2})^2.                     \tag{4}
$$
Indeed write $a=\sqrt x$, $b=\sqrt q$. The difference has derivative in $b$ equal to $6b$ times
$(1-b)(b^3+b^2-b+1)+2a^2(1+b^2-ab)+a^4\ge0$.
Take $P=1+a^2$ and $b=P^{-7/2}$. After multiplication by $P^{21}$ it suffices that
$$
 U=(1+a^3)^2P^{21},\qquad F=(P^8+1)^3-2(U+1)
 \quad\text{satisfy}\quad F\ge0,\quad F^2-16U\ge0.
$$
For each polynomial $f=\sum_j c_j a^j$ of degree $d=48,96$ respectively, the accompanying exact integer loop verifies every coefficient $\sum_{j\le i}c_j\binom{d-j}{i-j}$ nonnegative for $0\le i\le d$. These are the coefficients of $(1+t)^d f(t/(1+t))$. The endpoints at $a=1$ are $197375$ and $38822672897$.

Equations (3)–(4) contradict (1). Thus every such bounded reading has vanishing invariant variance. VG264 §2 passes the atom by fixed positive delays and its off-atom return estimate, then density with the constant gives simplicity. This says nothing about positive energies. An additional frozen sign attains equality in (1). At $x=1/3$, $q=(1+x)^{-7}$ the scalar constraints allow collision effective count $(1+x+q)^2/(1+x^2+q^2)<2$, so replacing the order in this argument needs more input. The actual Wilson upper and interacting total match remain open.

Main and open PR searches for Wilson Rényi vacuum pressure and competing columns returned no matches. The targeted literature search found entanglement comparisons. No external theorem from that search enters.
