# CR294. A gapped field missed by the proposed number of complementary redraws

30 December 2026 UTC. Working derivation and [finite tests](critic294.py). Same lineage. No empirical premise.

## 1. The test and the time scale

Use the Gaussian comparison in [AE293 §5](adaptive293.md) with **variable** noise variance $\tau$. In stationary time let $U_t=\rho U_{t-1}+\xi_t$ with independent standard normal innovations, $1/2\le\rho<1$. Independently take iid $B_t\sim N(0,\tau)$. Write
$$
 x_t=(U_t+B_t)/\sqrt2,\qquad y_t=(U_t-B_t)/\sqrt2,\qquad
 h=1-\rho,\quad \delta=1-\rho^2,\quad v_t=\sqrt\delta\, U_t.
$$
The row transition is positive and reversible with simple constant top. The centered Hermite levels of $U$ are $\rho^j$, $j\ge1$, and factors centered in $B$ have eigenvalue zero. This follows by conditioning the normal generating function. Every finite wait followed by normalization preserves $v_0$.

Take $I=[0,M-1]$, $M\ge2$, $1\le\tau\le M^2$. Each step observes one column on $I$ with any extra transcript from the same column's history, using independent seeds. Compress prediction back to both columns on $I$ as in AE293. For the lower bounds use the same law independently each step with a fair choice of column. Write $A$ for its mean operator, $\|\cdot\|_0$ for norm off the constants. Uniformly in all these choices,
$$
 \boxed{1-\|A\|_0\ \asymp\ \min\{\tau(h^2+h/M),\,\tau^{-1}\}.}       \tag{1}
$$
On the actual row test, for every $k\ge1$,
$$
 \boxed{1-\langle v_0,A^k v_0\rangle\
  \asymp\ \min\{1,\,h\sqrt{k\tau}+hk\tau/M\}.}                     \tag{2}
$$
Here and throughout, comparison constants are absolute. The upper in (2) holds for the real loss of **every** prescribed list of $k$ such operations, without requiring balanced choices. The operators for intervening transcripts need not preserve Gaussian linear functions.

For the upper average $v_t$ over the first $L\le M$ times. Its squared distance to $v_0$ is at most $2hL$ by stationarity. From either column the average can be predicted at mean square error $\delta\tau/L$, using $\sqrt{2\delta}$ times that column's average. For positive self-adjoint contractions $C_j$, the loss $d$ of their product on $f$ is at most $2\sum_j\langle f,(1-C_j)f\rangle$ by the telescoping Cauchy argument of AE293 (5). The square root of the real loss is a seminorm bounded by $\sqrt2$ times the norm. Thus
$$
       d(v_0)\le(2\sqrt{hL}+\sqrt{2k\delta\tau/L})^2.                \tag{3}
$$
Take $L=\min(M,\lceil\sqrt{k\tau}\rceil)$ and use also $d\le2$.

## 2. Accounting for the exterior of the segment

Let $Q$ be the precision of $U_I$. For a real vector $z$ put $D[z]=\sum_{i=1}^{M-1}(z_i-z_{i-1})^2$, $J[z]=z_0^2+z_{M-1}^2$. Expanding the stationary density gives
$$
 Q[z]=\delta z_0^2+\sum_{i=1}^{M-1}(z_i-\rho z_{i-1})^2
     =h^2|z|^2+\rho D[z]+\rho h J[z].
$$
Let $A_I,A_\infty$ be the fair mean with the shortest and longest records. Prediction onto nested records and compression give $0\le A_I\le A\le A_\infty\le1$. For either extreme, the covariance of $U_I$ given the chosen column is respectively
$$
 \Sigma_I=(Q+\tau^{-1}1)^{-1},\qquad
 \Sigma_\infty=(Q+\tau^{-1}1+\gamma J)^{-1},\qquad
 0\le\gamma\le\tau^{-1/2}.
$$
Indeed the scaled observed column is $U\pm B$. Given $U_I$ the two exterior chains evolve independently outward with coefficient $\rho$ by reversibility. Integrating one more observed time into the message to an endpoint updates its quadratic coefficient from $g$ to $\rho^2(g+\tau^{-1})/(1+g+\tau^{-1})$ by completing the square. Starting at zero these coefficients increase and stay below $\tau^{-1/2}$ by substitution. Take the increasing records limit in second norm. The conditional covariance of $B_I$ is the same since the sum or difference on $I$ is known.

In particular
$$
                c\Sigma_I\le\Sigma_\infty\le\Sigma_I               \tag{4}
$$
for an absolute $c>0$. Take $r=\lceil\sqrt\tau\rceil\le M$. By differencing to each of the first $r$ sites and averaging, $z_0^2\le 2|z|^2/r+2rD[z]$, and similarly at the other end. Thus $\gamma J\le4\tau^{-1}1+8D\le4\tau^{-1}1+16Q$. Invert to obtain (4), for example with $c=1/17$.

The extreme mean operators preserve the linear spans of $U_I$ and $B_I$ separately, by normal regression and the symmetry interchanging the two records under $B\mapsto-B$. On either span the quadratic form of $1-A_*$ on coefficients $z$ is $z^\top\Sigma_* z$, for $*=I,\infty$. Squared norms are respectively $z^\top Q^{-1}z$ and $\tau |z|^2$.

For the longest record it suffices to bound the mean operator on linear functions to bound its full centered norm. In whitened segment coordinates each individual compressed operation has a normal transition with symmetric linear mean matrix $T$ satisfying $0\le T\le1$ by projection and compression. Its stationary output covariance is the identity, so conditional covariance is $1-T^2$. On the generating functions $e^{w\cdot z-|w|^2/2}$ the operator replaces $w$ by $Tw$. Comparing coefficients, it acts on the degree $n$ Hermite space by $T^{\otimes n}$ restricted to symmetric tensors. The identification is isometric with the usual factorial normalization, by taking the inner product of two generating functions, which is $e^{w\cdot w'}$. These polynomials are total, for instance by uniqueness of the Fourier transform after Gaussian weighting. For $n\ge1$, $T^{\otimes n}\le T\otimes1^{\otimes(n-1)}$ by diagonalization. Average this inequality before taking the norm. This proves the assertion without requiring simultaneous diagonalization of the two matrices.

On the $U$ and $B$ spans the minimal relative losses for $A_I$ are therefore
$$
 \frac{\tau\lambda_{\min}(Q)}{1+\tau\lambda_{\min}(Q)},\qquad
 \frac{1}{1+\tau\lambda_{\max}(Q)}.
$$
For $A_\infty$ each is at least $c$ times as large by (4). Now $\lambda_{\min}(Q)\ge h^2$ and $\lambda_{\min}(Q)\ge1/\operatorname{tr} Q^{-1}=\delta/M$. The constant trial attains $h^2+2\rho h/M$. Also $1\le\lambda_{\max}(Q)\le 4$ by the endpoint diagonal and the absolute row sums. The longest record supplies the lower in (1), and testing the shortest on the two spans supplies the upper.

## 3. The endpoint loss at all lengths

The powers of two ordered positive operators need not remain ordered. Use instead $r_k(t)=kt/(1+kt)$, increasing in operator order by the inverse formula. On $[0,1]$, $1-(1-t)^k\ge r_k(t)$ by Bernoulli's inequality. Thus
$$
 1-\langle v_0,A^k v_0\rangle
 \ \ge\ \langle v_0,r_k(1-A_\infty)v_0\rangle
 \ \ge\ c\langle v_0,r_k(1-A_I)v_0\rangle
 =c\delta k\tau\,[(1+(k+1)\tau Q)^{-1}]_{00}.                     \tag{5}
$$
The second comparison is on the invariant linear $U$ space only, by (4) and $r_k(ct)\ge c r_k(t)$. For the equality $1-A_I$ acts on coefficient vectors as $\tau Q(1+\tau Q)^{-1}$ in the $Q^{-1}$ metric.

Set $R=\sqrt{k\tau}\ge1$. The diagonal inverse in (5) is the supremum over $z_0=1$ of $1/(|z|^2+(k+1)\tau Q[z])$ by Cauchy. If $M\le\min(R,1/h)$, use the constant vector. The denominator is at most $M+6hR^2$, giving loss at least a constant times $\min(1,hR^2/M)$. Otherwise put $r=\lceil\min(R,1/h)\rceil\le M$ and use $z_j=(1-j/r)_+$. The denominator is bounded above by
$$
                 r+2R^2(h^2r+1/r+2h).
$$
For $R\le1/h$ this is $O(R)$, yielding a lower of order $hR$ since $M>R$. For $R>1/h$ it is $O(hR^2)$, giving a fixed positive lower. This proves (2).

## 4. Consequences and exclusions

Take $M/m\to A_0>0$ and $\rho=e^{-g_0/m}$, $g_0>0$ fixed. With **fixed** $\tau=1$, every $k=o(m^2)$ fails even on $v_0$, including $k=O(M^2/\ell^2)$ when $\ell=\lceil\log(2+\beta)\rceil\to\infty$. At $k\asymp m^2$ independent fair choices work on every centered segment unit by (1) and positivity. The AE293 gapped calculation uses $\tau=\ell^2$, which changes the required count by a factor $\ell^2$ in this regime when $\ell^2=o(m)$. Both conclusions follow from the same formula. This dependence does not change the physical energy of the row test.

The upper also passes to fixed Lipschitz functions of $v_0$ by bounding the squared change between the stationary endpoints of the product. For example the centered unit sign of $v_0$ has loss tending to zero when that of $v_0$ does. A sign change requires $|v_0|\le a$ or a change in $v_0$ of magnitude at least $a$, costing $O(a+d(v_0)/a^2)$ for any $a>0$. Thus a tail of an unbounded Gaussian test is unnecessary.

With $\rho=e^{-g_m/m}$, $g_m\downarrow0$, even $k=O(m^2/\tau)$ fails on $v_0$ for all lists. This includes $g_m=1/m$ and the lowest nonzero momentum $g_m=2\pi/L_{\rm phys}$ in the independent massless family of AE293 §5. Independent additional modes with the same choice of observed column do not interfere with (3). In this regime (2) shows onset at $k\asymp M/(h\tau)$ for the fair mean on that row direction. In particular the finite segment matters for $Mh\ll1$. The gap of the full history sampler alone would miss the $h/M$ term.

The Gaussian controls change the displayed prior. They establish neither an upper nor a lower for Wilson. In particular (3) uses a predictor for the **same** signal under every complementary record. To exclude the shorter budget on Wilson by this mechanism would require a suitable signal there. Conversely a Wilson upper on the loss per redraw of order $C\epsilon/M^2$ on the common smoothed input in [SD209b (5)](schedules209b.md) would allow testing a lower at $k=O(M^2)$. That upper would still leave the lower open. A hidden shared sign, however rare, survives every such operation. Its variance-normalized direction has zero redraw loss, and a two-level factor changes log heat by at most $\log 2$, invisible to the growth test of [GA30.5](activation30.md#limits-and-discrimination). A simple vacuum, physical edge and nontrivial total matching in the stationary order of [MC290 §4](critic290.md) remain open.

## 5. Prior scope

[AE293 §5](adaptive293.md) supplied the model and the complete-history maximal correlation comparison. [SD209b §5](schedules209b.md) already gives a diffusive count for alternating parity updates on a binary chain. For a nonsingular finite multivariate Gaussian target with uniformly chosen block conditional updates, Gareth O. Roberts and Sujit K. Sahu, [Theorem 2, (6), Appendix A (18) and Lemma 5](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/GibbsSampling/RobertsSahu1997.pdf#page=8), give the random scan rate for a group of as many independent choices as there are blocks. Their Hermite argument uses the projected generating function and refers the spectral step to Yali Amit. Here the compressed longest records are generally not projections. The tensor inequality above supplies the needed comparison directly and (5) concerns a specified endpoint at finite time. No external rate formula is used.

Main code search for the Wilson one-column, Gaussian complementary records and stationary column redraw phrases gave no matches. Open PR search via the issue index for Wilson Gaussian and Wilson column returned #10114, #10124 and #10172 in union. Their descriptions supplied no matching finite segment comparison. The phrase complementary records gave no open PR matches. No priority claim or independent verification.
