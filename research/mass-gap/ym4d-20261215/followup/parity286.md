# PV286. Sharp parity bounds and a hidden level at fixed Smith orders

30 December 2026 UTC. Working consequences of [FW284 §§1–4,6](winding284.md) and [LE285 §1](erasure285.md). [Finite checks](parity286.py). Same family, exploratory. No empirical input or independent verification.

## 1. The ordinary Wilson test

Keep both geometries and the hypotheses of FW284. Use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, cost $\beta(1-\mathrm{Tr}U_p/2)$ per positive face, temporal links integrated, both spatial half weights and $R=T/\|T\|$. Write $r_i=\lambda_i(R)^M$, $r_0=1$, $Z=\sum r_i$, $D(z)=\prod(1-zr_i)$ and $W=s^3/b^3$. Set
$$
 H_d(z)=\sum_i\frac{(zr_i)^d}{1-(zr_i)^d},\qquad
 A_d=\int_0^1 D(z) H_d(z)\,\frac{dz}{z},\qquad d=2,3,\ldots .
$$
By summing the positive terms of FW284 (2), $\Pr\{d\text{ divides }J\}=A_d+O(e^{-cW})$ uniformly in $d$. Count only positive $J$. In particular $p_3$ of FW284, the probability of rank loss at the prime three, is $A_2+O(e^{-cW})$.

On side $s=2M$, even $M$, $M/m\to A_0>0$ finite, the following **weaker demand** suffices in place of FW284 (12).
$$
 \boxed{\quad\liminf p_3>
    2-\log 2+\tfrac19(1-\log 2)-10\log(10/9)
    =0.2873424\ldots\quad}                                                 \tag{1}
$$
For instance $\liminf p_3\ge .288$ suffices. This implies $Z<10/9$ eventually. By [OR263 (1)](orbit263.md) it would give relative contraction by $e^{-ch/M}$ on the entire complementary space at every larger cube $l\ge2M$ and lag $h\ge0$, including after every prior wait. This uses the ordinary Wilson implication of OR263 as input. The physical conclusion there still requires the order of limits and total matched construction of FW284 §4.

## 2. Extremizing the probability

Write $n=\lfloor Z\rfloor$, $x=Z-n$. Over all summable lists in $[0,1]$ with one specified top one and sum $Z$, the sharp bounds are
$$
 \int_0^1 \frac{z e^{-(Z-1)z}}{1+z}\,dz\ \le A_2\le\
 f_n(x)=\int_0^1\left[
 n(1-z)^{n-1}\frac{z(1-zx)}{1+z}
 +(1-z)^n\frac{z x^2}{1+zx}\right]dz .                                  \tag{2}
$$
Sharpness concerns the spectral class. There is no assumption that the extremal lists occur in Wilson theory.

First take finite lists. Hold the sum of two excited entries $a,b$ fixed, put $u=z(a+b)$, $v=z^2ab$, $B=1+u+v$, and use $D_*,H_*$ for the product and $H_2$ omitting both. The integrand is
$$
 \frac{D_*}{z}\left[\frac{u^2-2v-2v^2}{B}+(1-u+v)H_*\right].
$$
Its integral has derivative in $ab$ equal to
$$
 \int_0^1 zD_*
 \left[H_*-1-\frac{1+2v+2uv+v^2}{B^2}\right]dz <0.                       \tag{3}
$$
Indeed $w^2/(1-w^2)\le w/[2(1-w)]$ on $0\le w<1$. Thus $\int zD_* H_* \le-\int z^2 D_*'/2=\int zD_*-D_*(1)/2$. The final fraction in (3) gives strictness. This integral comparison matters since the spectator terms can have the other sign pointwise.

Transferring mass to the larger entry until zero or one is reached decreases $ab$. Iteration gives the upper at $n$ unit entries and one residual $x$. Averaging two entries instead lowers the answer. At fixed count the minimum has equal excited entries by compactness and strictness. Pad by arbitrarily many zeros, then take equal excited entries. Their product converges uniformly to $e^{-(Z-1)z}$, and their own total contribution tends to zero by the sum of squares. This gives the sharp infimum. Truncation gives (2) on infinite lists since adding a tail of mass $\eta$ changes each winding probability by at most $\eta$ by coupling the winner and geometric draw of FW284 §4. The formulas agree at adjoining integer endpoints.

Integration by parts gives
$$
 f_n'(x)=\int_0^1(1-z)^n\big[(1+z)^{-2}-(1+zx)^{-2}\big]\,dz<0
 \qquad(0\le x<1).
$$
At $0<x\le1$,
$f_1(x)=2-\log 2+(1-\log 2)x-(1+1/x)\log(1+x)$.
This proves (1). In particular a second level tending to one gives at most $f_1(1)=3-4\log2+o(1)$ even at arbitrarily small overlap. The two-quantum lower of OR263 §5 puts its massless even control strictly beyond $Z=10/9$, hence strictly below (1) in the ideal law. The finite oscillator product control of FW284 §4 also has the required graph approximation.

## 3. When purity vanishes

Set $a_i=r_i/Z$, $p=\max a_i=1/Z$, $P_d=\sum a_i^d$, $P=P_2$. As $P\to0$ the following expansion is uniform in the spectrum.
$$
 \boxed{\quad p_3=P-3P^2+6P_4-8P P_3+O(P^3),\qquad
 \frac{p_3-q}{q^2}=6\frac{\operatorname{Tr}R^{4M}}{(\operatorname{Tr}R^{2M})^2}
                      -2-8P_3/P+O(P).\quad}                              \tag{4}
$$
Here $q$ is LE285's conditional probability at total winding two, so $q=P/(1+P)+O(e^{-cW})$. Both graph errors are smaller than every fixed power of $P$ by $P\ge Z^{-2}$ and $\log Z=o(W)$. Equation (4) recovers the doubled-period purity additively from two probabilities at the original period. It requires accuracy finer than order $P^2$ for an error tending to zero in that recovery.

Indeed change variables $y=Zz$. With $D_y=\prod(1-ya_i)$,
$$
 A_d=\int_0^{1/p} y^{d-1}D_y
                 \sum_i\frac{a_i^d}{1-(ya_i)^d}\,dy .                    \tag{5}
$$
For $d=2$, $y\le P^{-1/8}$, $p\le\sqrt P$, expansion of the logarithm and the geometric series gives
$$
 D_y=e^{-y}\big[1-Py^2/2-P_3y^3/3+O(P^2y^4)\big],\qquad
 \sum_i\frac{a_i^2}{1-(ya_i)^2}=P+P_4 y^2+O(P^3y^4).
$$
Cancel the $i$th factor in (5) to bound the remaining tail by the integral of $yP e^{-(1-p)y}$. Extending the leading integrals to infinity now gives (4) using $\int_0^\infty y^3e^{-y}dy=6$ and $\int_0^\infty y^4e^{-y}dy=24$. Here $P_3/P\le\sqrt P$.

Both signs of the difference in (4) occur. With a growing number $N$ of unit entries the doubled purity tends to zero. With one unit entry and $N^3$ entries of weight $N^{-2}$ it tends to one. In both examples $P\to0$. The extra unit entries can be replaced by $1-1/N$ to keep a simple top. On the second geometry of FW284, $L=s/m\to\infty$, $M/m\sim C_*\log L$, the massless shell there has $P\le1/Z\le\exp[-c(L/\log L)^3]$. Thus (4) applies and both frequencies fail the lower in FW284 (9) for every $\delta<1$.

## 4. Higher powers of one prime

The proof of the [first-order loss and matrix comparison, lines 995–1043](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L995-L1043) uses the perspective of a convex function to compare losses on one support, then monotone convergence. Its matrix derivative counts Smith orders with multiplicity before bounding rank loss. Test the distinction on the single stopped matrix $I-2C$ in FW284 (10). Here the order can be used directly without a height inequality.

For $j\ge1$ let $b_j$ be the probability that $3^j$ divides the absolute determinant. Put $d=2\cdot3^{j-1}$. Then
$$
 b_j=A_d+O(e^{-cW}),\qquad
 \boxed{\quad b_j\sim (d-1)!\frac{\operatorname{Tr}R^{dM}}{Z^d}
 \quad\text{if }d^2P\to0,\quad d\log Z=o(W).\quad}                         \tag{6}
$$
Indeed $3$ divides $2^J-1$ exactly for even $J$. For $J=2h$ its order is $1+\mathrm{ord}_3 h$. Raising $4$ to a power prime to three preserves the order of the difference from one by the geometric sum. Cubing $u\equiv1\bmod3$ increases the order by one since $u^2+u+1\equiv3\bmod9$. This proves the first comparison on the common good event of FW284.

In (5) cancel the same factor as before for the upper. For the lower keep $y\le1/(2p)$, where $\log D_y\ge-y-Py^2$, and drop the denominator. After dividing by $(d-1)!P_d$, this yields
$$
 1-Pd(d+1)-2pd \ \le\ \frac{A_d}{(d-1)!P_d}\ \le\ (1-p)^{-d}.
$$
The two lower losses use the second moment and the first-moment tail bound for the density $y^{d-1}e^{-y}/(d-1)!$. Since $P_d\ge Z^{-d}$ the absolute graph error is negligible under (6). In particular if $d\to\infty$ under those hypotheses then
$$
                  d^{-1}\log\big((d-1)!/b_j\big)\sim\log Z,
$$
by $Z^{-d}\le P_d\le Z^{1-d}$. This is a relative comparison of logarithms. The events can be very rare and choosing a growing order under (6) can require prior estimates.

## 5. Finite orders can agree exactly across a collapsing level

For any fixed finite set of integers $d\ge2$ and any fixed finite set of positive integer heat powers $k$, one can match **all** ideal probabilities $A_d$ and sums $\sum_i r_i^k$ on two lists with simple top one. Take the first geometry. One list has its second level tending to one while the other has a fixed positive physical edge. This includes $Z,P,q$ in the ideal law when $k=1,2$ are included. The counterexample concerns unrestricted comparison transfers away from the sufficient margin (1).

Begin at a list with two unit levels and a strictly decreasing positive summable tail $x_i<1/2$. The derivative of $A_d$ in an individual tail entry $x$ is the value at $x$ of the following function with $D,H_d$ held at the common list.
$$
 h_d(x)=\int_0^1 D(z)\left[
 \frac{d(zx)^{d-1}}{(1-(zx)^d)^2}-\frac{H_d(z)}{1-zx}\right]dz .            \tag{7}
$$
This follows by differentiation including the product. The functions are analytic on $|x|<1$ by local domination since $D H_d$ is bounded. The gradients of the heat sums are $k x^{k-1}$.

These functions are linearly independent. In a putative relation with a nonzero $h_d$ coefficient take the **largest** such $d$ and $\zeta$ a primitive $d$th root of unity. At $x=t\zeta$ as $t\uparrow1$, all smaller orders, polynomials and the second term of (7) have bounded radial derivatives. The first term is $\zeta^{-1}$ times the integral of $D(z)d(zt)^{d-1}/(1-(zt)^d)^2$. Its radial derivative diverges in that fixed direction. Indeed $D(z)\asymp(1-z)^2$ near one by summability, the derivative of the integrand without $D$ is positive and comparable to $(1-zt)^{-3}$ there, and the limiting integral diverges logarithmically. Thus the largest coefficient must vanish, a contradiction. Distinct monomials are independent.

The evaluation vectors at the tail entries must therefore span the full finite coordinate space, by the analytic identity theorem at their accumulation point zero. Choose a nonsingular finite minor. Truncate the list sufficiently far past it. Its determinant stays nonzero by convergence in (7), using the double unit factor and uniform summability of the discarded entries. On the truncated list move the second level to $1-\epsilon$ and restore all the prescribed values by varying just the selected tail entries, by the implicit function theorem. Smoothness across $\epsilon=0$ follows by cancelling the factor $1-zr_i$ against $1-(zr_i)^d$ in each summand before differentiation, extending the integral smoothly even slightly above one. Take $\epsilon=1/M$ on one side and a sufficiently small fixed positive $\epsilon$ on the other. The tail remains separated from one. Physical energies are $-(m/M)\log r_i$.

For an explicit realization use a finite probability space with one point of arbitrarily small positive mass. Let $Q_i$ be conditional expectations for successive partitions from the one-block partition $Q_0$ to singletons $Q_{N-1}$, splitting off the rare point first and increasing rank by one each time. Sort the $N$ levels and set $\rho_i=r_i^{1/M}$, $\rho_N=0$. The reversible transfer
$$
                         \sum_{i=0}^{N-1}(\rho_i-\rho_{i+1})Q_i
$$
has the required eigenvalues by nesting. It is positive semidefinite and has strictly positive entries by the $Q_0$ term. Diagonal change of measure gives a symmetric matrix. The second eigenfunction is the normalized centered rare indicator, with overlap $O(\sqrt{\Pr(\mathrm{rare})})$ against any uniformly bounded reading. The short trace is bounded by $N$. The graph comparisons apply to these transfers alone at width $n\ge e^{\eta W}$ with fixed $\eta>0$ using the short thermal proposal of FW284. Indeed the squared score integral is at most $N$, the diagonal ratio at every long return is at most $N$, and clipping at $e^{\eta W/4}$ for score and row sum suffices by FW284 §§2–3. Thus the actual finite graph probabilities agree to exponential absolute error. Exact equality is asserted only for the ideal laws. Tensoring by a general Wilson spectrum can change the matched winding probabilities.

**Decision.** Test the improved bound (1) on ordinary Wilson. When purity vanishes, retain the joint precision needed by (4) or the growing orders of (6). Fixed collections of orders and heats without a sufficient margin can miss a rare collapsing level. No Wilson probability lower, nontrivial interacting total match, simple vacuum, physical gap or general-group result is established.
