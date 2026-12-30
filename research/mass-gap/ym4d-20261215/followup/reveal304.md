# RC304. Changing the reveal order at the two ends of a Wilson interval

30 December 2026 UTC. Working comparison, same-family reading of the exchange step. [Finite tests](reveal304.py). No independent verification. The question in [OL303 §3](overlap303.md) is how to control the slowest signal without charging the multiplicity of all its spectators. Here a sum of angles is charged on ordinary histories, and a separate probability pays for exceptional histories. Both are on the stationary transfer.

## 1. Two orderings, one path law

Use ordinary isotropic pure Wilson SU(2) in four dimensions, probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face. Take stationary time first on a periodic spatial cube of side $s\ge4$, $\beta>0$. Keep both spatial half weights and integrate time links in the physical transfer $T$. For the positive unit top $\Omega$ write $\pi=\Omega^2 dX$ and $P=\Omega^{-1}(T/\|T\|)\Omega$. Take $X,Y$ under $\pi(dx)P^b(x,dy)$ for an integer $b\ge1$. The norm of conditional prediction between the full centered rows is $\rho_1^b$, where $\rho_1$ is the largest centered invariant ratio. Noninvariant parts are killed. Work over the reals.

Choose an ordering of each row's $n=3s^3$ links. For $1\le i,j\le n$ condition on the **two** prefixes
$$
       D_{ij}=(X_{<i},Y_{<j}).
$$
Write $c_{ij}$ for the maximal correlation of the two current links given that history, i.e. the norm of conditional expectation from centered functions of one link to the other. It is measurable in the prefix by a countable dense family. One can use measurable upper bounds instead.

For $1-n\le d\le n-1$ choose deterministic $0\le a_d\le1$. Define
$$
 B_d=\{\exists\, j-i=d:\ c_{ij}>a_d\},\quad
 A=\sin\left(\min\left\{\pi/2,\sum_d\arcsin a_d\right\}\right),
 \qquad W(x)=E\left[\sum_d1_{B_d}\,\middle|\,X=x\right].
$$
For **every** centered $f$ one has
$$
 \boxed{\quad \|P^b f\|_2\le A\|f\|_2+
                   \left(\int f^2 W\,d\pi\right)^{1/2}.\quad}           \tag{1}
$$
Thus for every integer $u\ge0$,
$$
 \boxed{\quad \rho_1^{b+u}\le A+\sqrt{\|P^u W\|_\infty}.\quad}           \tag{2}
$$
Indeed apply (1) to $P^u f$ and use Jensen and reversibility in the second term. One may average the right sides of (1) over orders and thresholds chosen independently of the fields, replacing $A,W$ by their averages by concavity. The square-root price is for a **sum of probabilities**. Within each diagonal only the first violation need be detected.

Compare Rémi Peyre, [*Tensorizing maximal correlations*](https://arxiv.org/pdf/1004.1602), Theorem 3.3.1, proof (GY)–(HB), and Theorem 3.3.10, (HS)–(HU), Claim 3.3.12 and its proof (HY)–(IA). The latter arcsine bound uses integer translates of uniform conditional controls. The orthogonal decompositions motivate changing the order here. We prove the finite bound with history-dependent exceptions directly.

## 2. Proof by simultaneous exchanges

Normalize $f$ to unit norm. Start with the order $X_1,\ldots,X_n,Y_1,\ldots,Y_n$ and swap adjacent $X_i,Y_j$ into $Y_j,X_i$ in increasing $d=j-i$, all pairs of a diagonal at once. They are disjoint and adjacent. Indeed before this swap all $Y$ with index below $j$ have crossed $X_i$, and $Y_j$ has crossed every $X$ with index above $i$. Thus its prefix is precisely $D_{ij}$. End with all $Y$ first.

In each order decompose $f(X)$ into the orthogonal differences of its successive conditional expectations. Let $y$ be the norm of the sum of differences at $Y$ positions. It starts at zero and ends at $\|P^b f\|$. Only the two differences within each swapping pair change. Their sum is unchanged. Given that pair's prefix the first old difference lies in the centered current $X_i$ space, the second is perpendicular to it. The first new difference is projection of the sum on the centered current $Y_j$ space.

On a diagonal partition these two-difference spaces by their predictable good or bad prefixes, calling the old norms $x_g,y_g,x_b,y_b$ in the orthogonal sums. Unpaired positions are left out of these four numbers. On the good part, normalize the vector of new first differences to a unit vector $v$ when nonzero. Its projection on the old first spaces has norm $\sin t\le a_d$ by the definition of $c_{ij}$ applied conditionally and integrated. Its complementary norm is $\cos t$. Cauchy bounds the new good first norm by $x_g\sin t+y_g\cos t$. The bad part costs at most $x_b^2+y_b^2$ in squared norm. Put
$$
      F_a(y)=\sin\big(\min\{\pi/2,\arcsin y+\arcsin a\}\big).
$$
Then
$$
                   y_{\rm new}^2\le F_{a_d}(y)^2+x_b^2 .             \tag{3}
$$
To see this when $y\le\sqrt{1-a_d^2}$, maximize
$(x_g\sin t+y_g\cos t)^2-y_g^2$ first over $x_g\le\sqrt{1-y^2}$ and then over $y_g\le y$. The maximum is at both upper endpoints since $y\le\cos t$. Increase $t$ to $\arcsin a_d$. For larger $y$ use total squared norm one. A zero good output only reduces the gain.

Stop the old order just **before** its first bad pair on this diagonal. The sum of expected squares of bad first differences is at most the expected squared residual from that stop, counting zero if there is no stop. This is conditional orthogonality of subsequent differences on each possible stopping prefix. Hence $x_b^2\le E[f^2 1_{B_d}]$. On $[0,1]$ the function $F_a$ is increasing and 1-Lipschitz by the cosine derivative ratio below clipping. Iterating (3) gives (1) since
$\sqrt{(v+\sqrt p)^2+q}\le v+\sqrt{p+q}$ for nonnegative arguments, and the successive $F_a$ starting at zero add the clipped angles. This proves (1) without requiring that the events on different diagonals form a filtration.

## 3. What Wilson conditioning gives

There are two quite different estimates at a crossing.

* If the next edge attaches a fresh vertex in its row it is Haar even given the whole other row. This is the one-vertex gauge change of [LS268 §1](score268.md) on the stationary cylinder. Thus the first $s^3-1$ links of **each** order can be free, by taking spanning trees first.
* Let $k$ be six less the number of the four spatial staples of $X_i$ already determined by its own prefix. Regardless of the other prefix and of the lag,
$$
 \boxed{\qquad 1-c_{ij}^2\ge c(1+\beta)^{-3}e^{-k\beta}.\qquad}      \tag{4}
$$
  The same estimate holds with $Y_j$ in place of $X_i$, or with **the entire remaining other row as predictor** for this one link. For example one may end the order with all links in direction one at even coordinates in directions two and three on an even side. No spatial face touches two of these links. Then $k=2$ on this last $s^3/4$-link portion. The complement contains a spanning tree since planes normal to direction one are connected and links still join them.

Indeed reveal all remaining spacetime links except the stated link under the stationary law. Its conditional Haar density is proportional to $\exp(\beta x\cdot U)$, with $U=U_0+V$, $U_0$ the fixed staples and $|V|\le k$. This uses the ordinary six incident plaquettes in the full Gibbs specification. One can first use a long torus and pass to the stationary law, since this conditional kernel is continuous and local. All partially conditioned laws in question are mixtures of these densities at the same $U_0$.

Two possible fields $U,U'$ have norms $r,t\le6$ and distance at most $2k$. There is a unit $z$ with $r-U\cdot z,t-U'\cdot z\le k$. For nonzero fields start with the convex combination of their unit directions with weights $r/(r+t),t/(r+t)$ and extend to unit length orthogonally to both. Both deficits are $rt(1-\cos\theta)/(r+t)\le |U-U'|/2$, where $\theta$ is the angle. The zero case is immediate. On the ball of chord radius $(1+\beta)^{-1}$ about $z$ both normalized densities are at least $e^{-k\beta-6}$ since their normalizers are at most $e^{r\beta},e^{t\beta}$. Its Haar mass is at least $c(1+\beta)^{-3}$ by polar integration. Mixture preserves the overlap lower by concavity of minimum.

Hence the oscillation of predicting a function of this link from the other variables contracts by a factor at most one minus this lower. Reverse prediction cannot increase oscillation. The composed operator has top centered ratio equal to the squared maximal correlation, and positive ratios have bounded eigenfunctions by the continuous compact finite-row densities. This proves (4). On the [UV235](outside235.md) logarithmic tuning the last portion costs at least $m^{-22/(3\pi^2)+o(1)}$ in squared conditional loss. That does **not** bound the loss of a function depending jointly on the portion. Even one such diagonal can exhaust almost the entire angle budget of (1).

For a different estimate take $b\ge2$, so that the current links share no face. Given the prefixes and both current links set all other variables free. In the full path integral denote the two six-staple sums by $S,T'$ and the conditional density of the two links by $p(x,y)$ against probability Haar. Interpolate $x,y$ affinely between any two unit choices on each end, keeping their six linear action terms. Let $C_{ij}$ be the supremum of the operator norm of $\operatorname{Cov}(S,T')$ over these interpolations under the corresponding normalized law. Then
$$
 \boxed{\qquad c_{ij}\le \tanh(\beta^2 C_{ij}).\qquad}              \tag{5}
$$
Indeed the integral is a positive mixture of $\exp(\beta x\cdot S+\beta y\cdot T')$. The mixed derivative of its log is exactly $\beta^2\operatorname{Cov}(S,T')$, including at interior interpolation points. Bounded staples justify differentiation. Integrating over the two segments gives absolute log cross ratio at most $4\beta^2 C_{ij}$. For two conditional rows with density ratio lying in $[a,b']$, $a\le1\le b'$, their total variation is at most $(1-a)(b'-1)/(b'-a)$ by the secant bound on the positive part, zero for identical rows. Maximizing at fixed $b'/a$ gives $(\sqrt{b'/a}-1)/(\sqrt{b'/a}+1)$. Apply in both directions and use the composed oscillation argument. This yields (5) with no Perron factor left to estimate **outside** the conditional law. Using just $|S|,|T'|\le6$ leaves (5) ineffective. A nonpositive component of a covariance is not zero.

## 4. Exceptional prefixes and a separation

A purely stationary fallback uses the absolute log cross ratio bound $U$ of **the entire** $P^b$ from [VE301](edge301.md). If $h=1-\rho_1^b\le1/4$, its extremal centered unit has squared amplitude at most $1600e^U h^2$. Thus (1) gives
$$
       1-\rho_1^b\ge
         \min\left\{1/4,\frac{1-A}{1+40 e^{U/2}\sqrt{\pi W}}\right\}.   \tag{6}
$$
On [PC301](slab301.md) the exponential makes the average-only fallback expensive. The following controls for positive transfers distinguish two simpler alternatives. They are not Wilson realizations.

1. For $n$ independent stationary signs at common interval ratio $r\in(0,1)$, $a_0=r$ and all other thresholds zero give $A=r,\ W=0$ for aligned orders. The bound is attained for every $n$, while OL303's one-period excited trace is $(1+r)^n-1$. A fixed positive energy with $b/m\to A_0>0$ has a margin. One sign at energy $2\pi m/s$ has ratio $e^{-2\pi b/s}\to1$ for $s/m\to\infty$, so neither (2) nor (6) can give a uniform margin there. An exact extra invariant precludes strict positivity at finite size.

2. A rare flag can defeat the worst conditional angle even on a divisible transfer. Take a continuous-time star with center mass $1-p$ and two arms of mass $p/2$ each. Jump from an arm to the center at rate $1-p$, from the center to each arm at rate $p/2$. Observe the arm flag first, the sign second, using zero sign at the center. At time $t>0$ the flag and signed arm eigenvalues are $r=e^{-t}$ and $h=e^{-(1-p)t}$, by the generator. Symmetry makes the two off-diagonal conditional correlations zero. Given both flags up, the sign correlation is $h/q$, where $q=p+(1-p)r$ is the conditional probability of a second up flag given one. With degenerate conditional correlations set to zero, the worst tends to one when $r\downarrow0,\ p=r^2$. But taking $a_0=r$, the other thresholds zero, gives $\|W\|_\infty\le q$, so (2) gives $\rho_1^b\le r+\sqrt q\to0$ for the interval represented by this transition. Here (2) removes a genuine worst-prefix obstruction.

3. **Replacing the squared input by stationarity fails even for a simple hidden bit.** Let $L,H$ be nested flags with $H\le L$, $\Pr(L=1)=p$, $\Pr(H=1)=p^4$. Take
$$
      K=r\,E[\,\cdot\,|H]+(1-r)\Pi,\qquad r=1-p,
$$
where $\Pi$ averages over both flags. This strictly positive Markov transfer has positive integer roots of the same form with $r^{1/b}$ in place of $r$, and one centered positive level $r$. Reveal $L$ then $H$. The first correlation is $r p^4(1-p)^2/[(1-p^4)p(1-p)]\le p^3$. Given the second end's $L=1$, its $H$ has variance at most $p^3$. The first end's conditional mean of $L$ is affine in that $H$ with slope $r(1-p)/(1-p^4)\le1$, and its conditional variance given the second $L=1$ is at least $p/2$ for small $p$ since its mean is $p+O(p^3)$. Thus both off-diagonal conditional correlations are at most $2p$. The last correlation is zero unless both $L$ flags are up. At $a_0=p^3$, $a_{\pm1}=2p$ one has $A=O(p)$ and $\pi W\le p^2+O(p^4)$, while $\|K\|_{\rm centered}\to1$. The unweighted version of (1) fails. The small prior is not protection against this level at any wait.

**Decision.** Seek a fixed bound below one in (2) with $b+u=M$, $M/m\to A_0>0$ and $s\ge2M$ uniformly, on the logarithmic running. A sufficient concrete target with $b=\lceil M/2\rceil$ is $\sum_d\arcsin a_d\le\pi/3$ and $\|P^u W\|_\infty\le1/100$, using (5) first and the exact angular test where that loses too much. This would control every centered unit after any previous wait and normalization. The first two controls favor this over the all-volume overlap sum or worst conditional angles. The third forbids discarding rare prefixes by their ordinary frequencies. Neither (4) nor the current cross ratio budget proves the target. Keep the separate compact heat and [GA30.5](activation30.md#limits-and-discrimination) routes. A nontrivial total interacting construction, simple limiting vacuum and physical edge remain unproved.
