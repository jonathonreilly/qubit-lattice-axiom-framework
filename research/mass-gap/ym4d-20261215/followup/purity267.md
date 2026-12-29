# PF267. Simultaneous failures of local Wilson projections

29 December 2026 UTC. Working proof on [DP266 §§2–3](patch266.md), [CQ266](overlap266.md) and their inputs. [Finite controls](purity267.py). Same family. No empirical premise.

## 1. A limit on the number of successful tests

Keep CQ266's ordinary isotropic Wilson SU(2) law with probability Haar, the integrated temporal links and both spatial half actions. Use $B=\lfloor\beta^{1/29}\rfloor$, $\beta\asymp\log m\to\infty$, $8\mid M,s$, $M,s\ge\beta^4$. In the spatial row take a cube $D$ of radius $j$ and a regular subgrid of spacing $12l$ in its central half. Take any $k$ of these centers, with
$$
                     1\ll l\ll j\ll B .
$$
At each center remove the six edges $A_i$ incident to that vertex (DP266's $a=1$). Let $C_i$ be the rest of the row edges in its radius-$l$ cube. Write $A=\bigcup A_i$ and $C=\bigcup C_i$. All cubes here use maximum norm. Consider either of the following states $\sigma$.

* $T^t/\operatorname{Tr}T^t$ for $t=M,2M$.
* The spatial row marginal of any unit vector in DP266's stationary band $R\ge e^{-b/m}$ tensored with an arbitrary reference, with fixed $b$. This includes every normalized survivor in that band after any wait.

For any orthogonal projection $Q$ of rank at most $r$ on the links of $A$ at each fixed classical value of $C$, measurable in $C$ and acting trivially elsewhere, there is an absolute $c>0$ such that
$$
 \sqrt{\operatorname{Tr}\sigma Q}
 \le \sqrt r\, e^{-c k/l^4}+O_b((j/B)^2+(B/m)^{1/4}).                 \tag{1}
$$
The last term $(B/m)^{1/4}$ can be omitted on both circles. The range need not factor over centers. A single jointly prepared vector depending on every collar is allowed. The bound also holds in the band with the projection tensored with the identity of the reference.

In particular the count $N=\sum_i(I-Q_i)$ for the commuting one-star tests of CQ266 has, for $0\le z\le1$,
$$
 \operatorname{Tr}\sigma z^N
 \le [z+(1-z)e^{-2c/l^4}]^k+O_b((j/B)^2+(B/m)^{1/4}).                  \tag{2}
$$
Expand $\prod_i[zI+(1-z)Q_i]$ and apply (1) to each subset at rank one, including the trivial empty subset. There is just one additive error after averaging. At $z=1/2$, Markov gives $\Pr(N\le c'k/l^4)\le e^{-c''k/l^4}+o(1)$ for small absolute $c',c''>0$. On the other hand CQ266 and DP266 give $E N\le C_b k[l^{-4}+(l/B)^4+\sqrt{B/m}]$. Thus when $k/l^4\to\infty$ the mean has order $k/l^4$, since packing then forces $l^7=o(B^3)$. For example take $l=\lfloor B^{1/4}\rfloor$, $j=\lfloor B^{3/4}\rfloor$ and the full subgrid. The probability of no failures vanishes even on this one shrinking part of the row. If $k/l^4$ has a positive lower limit, (1) already excludes success tending to one. If $k/l^4\to0$ and $k(l/B)^4\to0$, CQ266 gives success tending to one.

## 2. Pass to a Gaussian on one common record

Let $p(x,y)$ be the actual diagonal probability density on $D$, with $x$ the $A$ links and $y$ all the rest. In a purification, take the norm over all omitted registers at each $x,y$. For a rank-one fiber $|q_C\rangle\langle q_C|$, the triangle inequality in those registers gives
$$
     \operatorname{Tr}\sigma Q\le
        \int dy\left(\int dx\,|q_C(x)|\sqrt{p(x,y)}\right)^2 .
$$
For general $r$ one should avoid accumulating an approximation error $r$ times. Replace the purifying vector pointwise by one of norm $\sqrt{g(x,y)}$ with unchanged unit direction (arbitrary at a zero). The norm price is $\mathsf H(p,g)$. Apply the preceding rank-one bound to each vector of a measurable orthonormal basis for the range on this new vector, then use contraction to return. Such a basis follows by Gram–Schmidt on projected members of a countable dense set, skipping zeros and padding with zeros.

Take $g$ to be the centered **infinite** four-dimensional Gaussian curl reference, restricted to the row graph $D$, in the tree chart of DP266 with independent vertex gauges restored. Then
$$
             \mathsf H(p,g)=O_b((j/B)^2+(B/m)^{1/4}).                 \tag{3}
$$
Indeed DP266 (3) and CQ266's two-circle argument give this with outer zero boundary, using no tilt on the circles. For the stationary band move the squared norm tilt from the middle to time $-4B$, at cost $O_b(\sqrt{B/m})$ in first norm before taking square roots. To pass to infinite volume let $P_\infty$ be the orthogonal projection onto the closed span of finite-support curls in four dimensions. The zero-boundary curl projection $P_B$ is a subprojection by extension by zero. In a central box the image of $P_\infty-P_B$ is closed and co-closed, hence componentwise harmonic. [LL247 §4](local247.md) gives evaluation norm $O(B^{-2})$. Add independent Gaussian noise of this difference covariance to the finite reference. Its mean squared size per central face is $O(B^{-4})$. By the primitive and cutoff construction of DP266 §2, on the radius-$j$ record each realized shift can be realized in the finite curl space with expected squared norm $O((j/B)^4)$. Gaussian shift, mixture and the common chart give (3). Infinite white noise here only specifies finite sets of linear readings.

Choose a tree first in each $C_i$, join these by single attachments to the outside tree, then attach each center by its negative first-axis edge. The other five chords per star have loops of bounded length by using a fixed tree connecting the six neighbors within radius two before extending by breadth first search. Depth $O(j)$ suffices throughout. For instance outside the separated cubes, paths to the boundary can first reach a plane midway between successive grid layers by moving a coordinate while another coordinate stays outside the excluded intervals, then follow that plane. At a missing grid cube or at the outer margins one can first move to such a corridor within $O(l)$ steps. Equivalently use the complete subgrid of obstacles when building the outside tree and fill unused boxes as separate attachments. Extend the tree to the comparison box as in DP266.

In the lifted Gaussian give the preparation all non-star tree increments for free. These are independent of the Gaussian chord coordinates. The six edges are exactly DP266's patch for $a=1$, with only the center strictly interior. All other row vertices are pinned at the star cut. In the tree frame $x$ comprises the free center tree increments and the five three-color chord coordinates $X_i$ at each star. At fixed given increments this is a one-to-one change of variables on the image. Read each free tree edge first, then undo the resulting endpoint translations on each remaining star edge and invert the continued chart of DP266 §2. Do the pinned change of variables independently of the free increments. The raw collars are determined by these increments and their own chord vector $U$. All other pinned chords are denoted by $V$. The common root rotation can be absorbed by color invariance. Thus at fixed increments and $U$, the prepared unit magnitude becomes a unit vector independent of $V$ in these coordinates, including the square root Jacobian (possibly subunit after restriction to the chart image). The free Haar factors are constant unit vectors in the true conditional square root.

Write $S=\operatorname{Cov}(X\mid U,V)$ and $L=\operatorname{Cov}(E[X\mid U,V]\mid U)$. For each fixed $U$, consider the mean of rank-one projectors onto the positive square roots of the conditional densities of $X$, averaging over $V\mid U$. Its norm is bounded by its Hilbert–Schmidt norm. The squared Hilbert–Schmidt norm is the expected squared affinity of two Gaussians of covariance $S$ whose means differ by $d\sim N(0,2L)$. It equals
$$
 E\exp(-d^*S^{-1}d/4)=\det(I+S^{-1/2}LS^{-1/2})^{-1/2}.             \tag{4}
$$
The copies here are conditionally independent at the **same** $U$. We have $S\ge c_0 I$ by extension of arbitrary chord data by zero on the other edges and boundedness of curl. Also $S+L\le C_0 I$ since each star loop is a bounded sum of local faces with bounded overlap, and the curl covariance is a projection. Consequently (4) gives (1) once we show $\operatorname{tr}L\ge c_1 k/l^4$. It suffices to work in one color.

## 3. The precision seen by a row

For a real spatial edge field $h$ of finite support denote by $K$ the quadratic form giving the least squared four-dimensional curl norm for the prescribed circulations of $h$ on the entire time-zero row. In spatial Fourier variables $p\in[-\pi,\pi]^3$,
$$
      K(p)=\sqrt{d(p)(d(p)+4)}\,\Pi(p),\quad
 d(p)=\sum_\alpha|e^{ip_\alpha}-1|^2 ,
 \qquad \Pi=I-\nabla\nabla^*/d .                                     \tag{5}
$$
Here $\nabla$ is the Fourier gradient column. In fact a finite row loop current is divergence free in four dimensions. Its variance is obtained by inverting curl squared on transverse vectors, where the symbol is the scalar $d+2-2\cos t$ with $t$ the temporal frequency. The mean of its reciprocal over $t$ is $1/\sqrt{d(d+4)}$ by the tangent half-angle substitution. Equivalently, the curl representative of the reading has Fourier symbol curl times this current divided by $d+2-2\cos t$. It belongs to $\operatorname{ran}P_\infty$ by frequency truncation followed by finite-support approximation of the potential. Spatial plaquette currents span the transverse test space densely for this weighted norm. Indeed away from zero frequency the spatial curl adjoint has a bounded right inverse on transverse currents on each compact subset. Approximate its output by trigonometric polynomials in ordinary second norm, using boundedness of $d/\sqrt{d(d+4)}$, then let the excluded neighborhood shrink. Hilbert space duality gives (5) by minimizing the representing norm for the prescribed loop values, modulo gradients.

Let $K_D$ be the analogous form using only the loops in $D$. It is the ordinary inverse covariance in independent chord coordinates pulled back to edge data. For a single edge $e$ in the central half,
$$
 0\le K-K_D,\qquad (K-K_D)_{ee}\le C j^{-4}.                          \tag{6}
$$
To verify this, in the curl Hilbert space let $W$ be the closed span of row loop representatives and $W_D$ the span for $D$. The norm difference on edge data $e$ is the squared norm of the projection of the curl of the single spacetime edge onto $W\ominus W_D$. A unit vector $w$ there has zero tangential curl readings on the row inside $D$ and is perpendicular to curls of all edges off that row, including the incident time edges. Its tangential faces are therefore zero there, and it is closed and co-closed off the row. Reflect each half by negative pullback across the row as in DP266 §3. The two normal faces meeting a row edge have equal components and opposite incidences, so co-closedness extends. Closedness extends by the vanishing tangential faces. The harmonic estimate gives $O(j^{-2})$ on every face meeting $e$, proving (6). In particular
$$
        |[(K-K_D)h]_e|\le C j^{-2}\langle h,Kh\rangle^{1/2}.            \tag{7}
$$

## 4. A simultaneous variation beyond the collars

Choose a smooth nonnegative nonzero radial bump $f$ supported in $2<|x|_2<3$ in $\mathbb R^3$. At each center $z_i$ put
$$
 h_i(x)=l^{-1}f((x-z_i)/l)\,e_1
$$
on positively oriented spatial edges indexed by their base. This vanishes on every star and every collar. Multiplying by a smooth compactly supported time cutoff at scale $l$, equal to one at zero, extends each variation with bounded squared curl norm, since there are $O(l^4)$ faces and differences are $O(l^{-2})$. Supports of the extensions, including their incident faces, are disjoint. Thus $\|\sum_i a_i h_i\|_K^2\le C\sum_i |a_i|^2$.

For the outgoing first-axis chord $e_i$ of star $i$ we have
$$
 l^2 (K h_i)_{e_i}\longrightarrow
     \frac43\int_{\mathbb R^3}|q|\widehat f(q)\frac{dq}{(2\pi)^3}<0 .   \tag{8}
$$
In (5) rescale $p=q/l$. The diagonal multiplier times $l$ tends to $2|q|(1-q_1^2/|q|^2)$, bounded by $C|q|$. The rescaled Fourier sum of the bump, $l^{-3}\sum_x f(x/l)e^{-iqx/l}$, tends to $\widehat f(q)$ and decays faster than any fixed power uniformly in the expanding frequency cube by repeated lattice summation by parts in a largest coordinate. Use radial symmetry. For the sign represent $|q|$ as a positive constant times $\int_0^\infty(1-e^{-t|q|^2})t^{-3/2}dt$. The resulting integrand after Fourier inversion is $f(0)-(e^{t\Delta}f)(0)<0$, with absolute integrability justified by rapid decay. Equations (7)–(8) give $|(K_D h_i)_{e_i}|\ge c_2/l^2$ for every center since $l/j\to0$.

In chord coordinates the shifts have zero $X,U$ parts because every corresponding tree loop is local. Let $H$ have their $V$ parts as columns and write $D_V=\operatorname{Cov}(V\mid U)$. Then $H^*D_V^{-1}H\le C I$: forgetting $X$ cannot increase the Gaussian squared shift norm, which was bounded simultaneously above. Write the conditional mean as $E[X\mid U,V]=B_0 U+B_1 V$. The mixed block of the precision applied to these shifts is $-S^{-1} B_1 H$, by completing the conditional Gaussian square. Its entry at $(e_i,i)$ equals $(K_D h_i)_{e_i}$, since varying a non-tree edge alone varies exactly its chord. Thus
$$
 c_2^2 k/l^4\le \|S^{-1} B_1 H\|_{\rm HS}^2
      \le C\operatorname{tr}(B_1D_V B_1^*)=C\operatorname{tr}L .         \tag{9}
$$
No independence between predictions at different centers was used. This completes (1)–(2).

## 5. What this excludes

For separated CQ266 tests a longer commuting list has success at most that on the subgrid. An ordered list starting with the subgrid also cannot restore its lost norm by later projections. A measurement of the commuting outcomes followed by selection of a subset of outcomes of probability $p>0$ increases the upper for a rare event by at most $1/p$. An earlier noncommuting selection that moves a band vector outside the band is not covered. A fresh independent repetition of the entire list raises success to the corresponding power. Repeating the same commuting list on one successful field is idempotent. With exact independent trials at success $a>0$, at least $\log(1/\eta)/[-\log(1-a)]$ trials are needed to see a success with probability $1-\eta$ when $a<1$. The additive error in (1) prevents claiming an exponential sampling lower from the Gaussian exponent alone.

For calibration replace $d$ by $d+\mu^2$ in the scalar version of (5), i.e. use the nearest-neighbor four-dimensional Gaussian scalar with lattice mass $\mu$. The same annulus has a nonzero response for $\mu=0$ or $\mu=g/m$ at fixed physical mass $g>0$. Indeed $l\mu\to0$ and the limiting multiplier in (8) is $2|q|$ without the transverse factor. A fixed positive lattice mass instead gives a smooth multiplier with faster-than-polynomial Fourier decay by integration by parts. For a hidden two-level tensor untouched by the projections, success is unchanged and each purity acquires the factor $(1+x^2)/(1+x)^2$ with $x$ the excited weight at period $M$. Taking $x=e^{-M/m^2}$ gives a collapsing physical energy and a limiting factor $1/2$ at $M/m\to A_0>0$. These controls concern the inference from the local tests.

At $s=2M$ on [UV235](outside235.md), (1) costs success on **both** circles even before processing a macroscopic fraction of the row. It does not bound the ratio of the two rare successes or the purity of the normalized output. In particular it does not refute a cancellation in the joint exchange. The unproved estimate is still the strict limiting ordinary purity lower above $41/50$ at some fixed $M/m\to A_0>0$ for [OR263 (1)](orbit263.md), or the separate sublinear log heat of [GA30.5](activation30.md) at $2u/m\sim C_*\log(s/m)$, with its zero-space limitation. Stationary time first, increasing spatial side at fixed cutoff and identification on a nontrivial total matched completion remain separate.

**Source check.** The local Gaussian, reflection and conditioning inputs are named above. [Entropy133 §§1–2](entropy133.md) gives the row purification conventions. [SH170i](heat170i.md) already supplies a power in the period, so a bound on entropy density saving only a small power of $\beta$ was set aside. Main code and open PR searches for “Wilson entropy area law”, “Wilson row transverse precision” and “Wilson simultaneous patch failure” returned no matches. David Bolin, Alexandre B. Simas and Jonas Wallin, [Theorem 3 and proof, pp. 10, 15–17](https://arxiv.org/pdf/2501.03701#page=15), condition on the other sampled points before determining a precision entry. Their first-order Gaussian Markov fields on compact connected metric graphs (metric regular, connected and with the intermediate value property in their Definition 11) have continuous strictly positive definite covariance and an admissible sampling set. Here the row has a nonlocal transverse precision. Equations (5)–(9) prove the needed lower independently, using the full joint conditioning rather than a pairwise marginal. No metric graph theorem is imported.
