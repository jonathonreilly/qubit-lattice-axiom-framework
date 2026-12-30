# HC285. Plane visibility for hypercubic Gaussian actions

30 December 2026 UTC. Working comparison for [ST284 (5)](stride284.md) and [ES284](escape284.md). Same family, separate contexts. Proof by the comparison contributor, reviewed by the winding contributor and lead. No empirical input. [Finite controls](corners285.py). This addresses the edge directly without assuming that every plane predictor survives refinement.

## 1. Statement

On the infinite mesh $m^{-1}\mathbb Z^4$ take a centered real Gaussian vector, with every component observed, with spatial tori sent to infinity first if used. Take $m$ even to simplify counting a unit. Its Fourier covariance against product normalized circle measure is $P^{-1}$. Assume $P=P_m$ is real symmetric and affine separately in $x_i=\sin^2(p_i/2)$ for each of the four axes. Thus the precision has range one in the maximum norm, allowing diagonal couplings. Write $C_U$ for its vertex value with ones on the axes of $U$. Assume

* $0<C_U\le C_{U\cup\{i\}}$ for $i\notin U$, allowing equality.
* Each permutation of the four axes takes these vertex matrices to their simultaneous conjugates by some orthogonal transformation on components.

The finite dimension can grow arbitrarily. No uniform lower bound on the vertex matrices is needed. All components are reflected as scalars in a coordinate hyperplane. In particular the permutation assumption does not cover arbitrary link-field reflection laws.

Write
$$
 J_j=\max_{w\ne0}\frac{w^*C_{U\cup\{i\}}w}{w^*C_Uw},\qquad |U|=j,\quad i\notin U,
 \qquad J=\max_{0\le j<4}J_j .
$$
The edge ratio $J_j$ depends only on $j$ by transitivity. Use the same order of limits as ST284, including a common mesh ultralimit or subsequence on which $J_j/m^2$ each have extended limits. Use all cutoff-dependent centered raw readings of bounded second norm in fixed physical boxes, with buffered futures in the reconstructed space. Write $g$ for the edge orthogonal to the specified constant, allowing other invariants and the value infinity. Then
$$
 \boxed{\quad \sup_z \lim_m \langle z_m,\tau_1 z_m\rangle
 =e^{-g}=\lim_m \left(\frac{1-J^{-1/2}}{1+J^{-1/2}}\right)^m .\quad}                \tag{1}
$$
Here $z$ ranges over real normalized centered local plane families. Linear readings suffice. In particular $g=0$ forces arbitrarily small loss over one fixed physical unit. This does not assert an invariant when $g=0$.

## 2. Normalization and Markov conditioning

Fix spatial momentum, put $B=P|_{x_t=0}$, $S=P|_{x_t=1}$ and $H=S^{-1/2}BS^{-1/2}$. Multiaffine interpolation in the other three coordinates gives $J^{-1}I\le H\le I$. For an eigenvalue $h$ of $H$, the temporal Fourier integral at an integer step lag $k$ is
$$
 \int_{-\pi}^\pi \frac{e^{ik\omega}}{h+(1-h)\sin^2(\omega/2)}\frac{d\omega}{2\pi}
 =h^{-1/2}r(h)^{|k|},\qquad r(h)=\frac{1-\sqrt h}{1+\sqrt h}.
$$
This follows by summing the geometric Fourier series. At $h=1$ use $0^0=1$. In matrix form the covariance $K_k$ is $S^{-1/2}H^{-1/2}r(H)^{|k|}S^{-1/2}$. Thus $K_{k+l}=K_k K_0^{-1}K_l$ for $k,l\ge0$. Gaussian regression gives conditional independence across the complete zero plane. The plane transfer in whitened coordinates is unitarily equivalent to $r(H)$, also when some eigenvalues vanish. Its Wick powers give the normalized positive transfer on every degree by the Gaussian exponential formula. The constant is simple at each mesh. This argument works on every axis. No simultaneous diagonalization of the $C_U$ is used.

Consequently at fixed mesh the one-unit transfer on the full centered complement has norm at most $r(1/J)^m$. The bound passes to reflected pairings of arbitrarily buffered future readings by conditioning, so $e^{-g}\le\lim_m r(1/J)^m$. Conversely the measure of any local plane unit reading on the one-unit transfer has limiting support in $[0,e^{-g}]$ by ST284 §2, allowing mass at zero. Equivalently use its moments at all integer lags, inserting arbitrarily small buffers before taking the edge bound. Thus it suffices to recover the right side of (1) by local readings. When $J/m^2\to0$ that side is zero and there is nothing to prove.

## 3. Choosing an axis and a component

Let $a=\lim_m m/\sqrt J<\infty$. If $a>0$ choose any $j$ attaining the largest limit of $J_j/m^2$. If $a=0$ choose the **last** rank $j$ with infinite limit. Then
$$
 m^2/J_j\to a^2,\qquad J_k\le C m^2\quad(k>j).
$$
Fix a spatial set $U$ of size $j$, use the time direction $t$, and choose a real maximizing vector $w$ for this edge with $w^*C_{U\cup\{t\}}w=1$. Put $v=C_{U\cup\{t\}}w$. We have $v^*w=1$, $w^*C_Uw=1/J_j$, and for any $s\ge1$ new axes $I$ outside $U$,
$$
                   w^*C_{U\cup I}w\le(Cm^2)^{s-1},\qquad |I|=s .           \tag{2}
$$
Indeed the first axis costs at most $J_j$ even if it is not time. Each subsequent axis costs at most $C m^2$. This is why axis permutations can act on the components.

Use spatial momentum $p_*$ equal to $\pi$ on $U$ and zero elsewhere, and put $b(p)=\prod_{i\in U}x_i\prod_{i\notin U,\ i\ne t}(1-x_i)$. Since $S\ge b C_{U\cup\{t\}}$, we have $b v^*S^{-1}v\le1$ off a null set. In the cube $|p_i-p_{*,i}|\le1/(m\sqrt R)$ on the torus, $R\ge1$, interpolation gives
$$
 b\ge 1-O((m^2 R)^{-1}),\quad
 w^*Sw\le1+C'/R,\quad w^*Bw\le 1/J_j+C'/(m^2R).                   \tag{3}
$$
For any corner in the interpolation one may include all of $U$ by monotonicity. Each additional spatial axis outside $U$ carries weight at most $1/(4m^2R)$. Apply (2), counting time as one of the new axes for $S$. This also proves (3) if $j=3$, when no additional spatial axis is available.

## 4. A local witness

Take $D(p)$ the product of three shifted polynomials $n^{-1/2}\sum_{k=0}^{n-1}e^{ik(p_i-p_{*,i})}$, $n=\lceil mR\rceil$. Its integrated squared norm is one. Its squared mass outside the cube in (3) is $O(R^{-1/2})$ by the geometric sum bound $\pi/(\sqrt n |p_i-p_{*,i}|)$. The plane smear $b D v$ has real coefficients supported in a fixed spatial box for each $R$, including the one-link padding from $b$. Normalize it by its raw second norm.

Write $\mathbb E_*$ for the spectral probability on $(p,h)$ from this normalized plane reading. Its unnormalized denominator uses $v^*K_0v$, which satisfies
$$
 v^*K_0v \ge \frac{|v^*w|^2}{w^*K_0^{-1}w}
 \ge \frac{1}{\sqrt{(w^*Sw)(w^*Bw)}} .
$$
The last inequality follows by Cauchy on $H^{1/2}$ between $S^{1/2}w$ and itself. The numerator for $\mathbb E_* m\sqrt h$ uses $m v^*S^{-1}v$ and integrates to at most $m$ with weight $b^2|D|^2$. Therefore
$$
 \frac{m}{\sqrt J}\le\mathbb E_*m\sqrt h
 \le \frac{\sqrt{(1+C'/R)(m^2/J_j+C'/R)}}{1-O(R^{-1/2})}
$$
for large $R$. Since $m\sqrt h\ge m/\sqrt J$, the random variable concentrates at $a$ in the successive limits $m\to\infty$, $R\to\infty$. The multiplier $r(h)^m$ converges uniformly to $\exp(-2y)$ on compact sets of $y=m\sqrt h$. It is always bounded by one. Thus the witnesses approach $e^{-2a}$, proving (1).

There is an additional distinction when $a=0$. For $j=3$, (3) has $w^*Bw\le1/J_j$ everywhere. For $j=2$ there is a single spatial direction $i$ outside $U$ and $w^*Bw\le 1/J_j+x_i$, $w^*Sw\le1+C m^2 x_i$. At **fixed** $R=1$ restrict all $|p_i-p_{*,i}|\le1/m$, where $b^2|D|^2\ge c m^3$. The unnormalized smear variance divided by $m$ grows at least as $c\sqrt{J_j}/m$ for $j=3$ and as $c\int_0^1(m^2/J_j+s^2)^{-1/2}ds$ for $j=2$. Both diverge while the numerator divided by $m$ is at most one. The resulting centered plane reading has unit transfer correlation tending to one. It yields a nonconstant invariant in the all-family completion by taking a fixed positive delay and using the same concentration for every lag. This argument gives no such conclusion for $j=0,1$.

## 5. Uniform localization with bounded edge ratios

When $J\le C m^2$, a stronger estimate holds. For every raw future reading $F$ supported in a spatial box and at times at least $\epsilon>0$, the norm missed by predicting on the plane enlarged by $O(R)$ physical units on each spatial side satisfies
$$
 \|\mathbb E[F\mid\text{plane}]-\mathbb E[F\mid\text{enlarged plane box}]\|_2
 \le C_{C,\epsilon} R^{-1}\|F\|_2,\qquad R\ge1.                       \tag{4}
$$
No time extent bound enters. This part needs the ratio bound in all directions but no coordinate permutations.

For linear readings fix $p$ and give temporal coefficient sequences the norm with Fourier weight $P(p,\omega)^{-1}$. Denote projection onto time zero by $Q_p$ on this coefficient space. It is orthogonal for this norm. For another momentum $p+u$ the two squared norms are comparable in both directions within factor $D=(1+c m |u|)^6$ for a constant depending only on $C$. Indeed in one axis the scalar form of $P$ on any fixed vector is $d+e\sin^2(p_i/2)$, $0\le e\le Cm^2 d$ by vertex interpolation. Its square root has Lipschitz constant at most $\sqrt e/2$. Multiply the three bounds, then invert. Orthogonality in the two norms gives
$$
 \|(Q_{p+u}-Q_p)f\|_p\le D(D-1)\|f\|_p .
$$
In fact, test $f-Q_pf$ against $(Q_{p+u}-Q_p)f$ in the second metric, subtract the zero pairing in the first, and use that the metric difference relative to the first has norm at most $D-1$.

Average $Q_{p+u}$ on the **same** $f(p)$ against a product kernel in $u$ with each factor proportional to $|\sum_{k=0}^{n-1}e^{iku_i}|^{16}$, $n=\lceil mR\rceil$. Its normalization in one dimension is comparable to $n^{15}$ by restricting to $|u_i|\le1/n$ and using the geometric sum bound outside. The moments of $|u|$ through order 12 are $O(n^{-k})$ at order $k$. The error is therefore at most $C'/R$ in the integrated raw norm. Each averaged coefficient multiplier has degree at most $8(n-1)$ in each spatial coordinate, so the resulting predictor has the required support. The orthogonal local plane predictor performs at least as well.

For a linear future subspace at distance $\epsilon$ the full and local projections to the plane both have norm at most $\rho<1$ by Section 2 and the bound on $J$. Conditional expectation onto Gaussian variables acts on Wick degree $d$ by the $d$-fold tensor power of the linear projection, as follows by conditioning Wick exponentials. Telescoping the powers costs at most $d\rho^{d-1}C'/R$, uniformly bounded by $C'/[R(1-\rho)^2]$. Constants cancel. Sum orthogonal degrees and use density. This proves (4) for all readings. The positive buffer is used only for the degree bound.

## Source and scope

David Bolin, Alexandre B. Simas and Jonas Wallin, [proof of Theorem 3, pp. 15–16](https://arxiv.org/pdf/2501.03701#page=15), use conditioned Gaussian covariance factorization through a point of a metric graph. Section 2 tests the corresponding matrix identity on every spatial Fourier fiber directly. The sign argument for scalar conditional correlations in their setting is not assumed for matrices or interacting fields. Default code searches for multiaffine Gaussian, hypercubic Gaussian, Gaussian precision and Ornstein Markov slice gave no hits. Open PR searches gave only a separate light-cone-order item for hypercubic Gaussian. Compare the complete-plane hypothesis of ST284 and the nonlocal control ES284.

**Decision.** Separate the visibility question for the spectral edge from approximation of every predictor. For these Gaussian actions (1) holds even at unbounded edge ratios. Neither a multiaffine inverse covariance for a Wilson observable nor a decomposition into freely observable Gaussian components follows from a local plaquette action. This leaves the Wilson estimate, the nontrivial total match, vacuum uniqueness and physical gap open.
