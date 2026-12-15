# A uniform estimate near an open Wilson layer

This is a finite-lattice result for the two word differences (P5) and their signed integrals (P6) in the one-box note. It applies at arbitrarily large bulk coupling. It leaves the central part of the coupling square open.

Let $n=4m$, $m\ge4$, $V=n^3$, $\beta\ge1$. Write $w(U)=\operatorname{tr}(U)/2$ for $SU(2)$ and $\delta(U)=1-w(U)$. In a word, a marked layer changes only its temporal plaquette coupling. Put
$$
 h=\min(m-1,\lfloor\beta\rfloor),\qquad
 \eta=\frac{1+\log h}{\beta}+\frac1h.
$$
There are absolute $c_0,C>0$ such that, for $i=H,R$,
$$
 |L_i(a,b)|\le C V a^4\left(\eta^2+2^{-n/4}\right),
 \qquad 0\le a\le c_0,\quad 0\le b\le\beta.                \tag{S1}
$$
The same estimate holds with the letters exchanged. The logarithms here are precisely
$$
 L_H=2\log Z(AB)-\log Z(ABAB),\qquad
 L_R=\log Z(AB)+\log Z(AABB)-\log Z(AAB)-\log Z(ABB).
$$
A word on a time circle has one marked step every $m$ steps. In particular, the signed integral over $[0,a]\times[0,b]$ in (P6) obeys (S1), by the zero values on the axes. This is a bound after cancellation, with no claim of a pointwise sign for the integrand.

On a trajectory $\beta\to\infty$ with $\beta=O(\log n)$, the union of the two strips adjacent to the axes contributes $o(1)$ to both logarithms if their common width is
$$
 \alpha_n=o\!\left(n^{-3/4}\sqrt{\beta/\log(2+\beta)}\right).
$$
Use inclusion-exclusion on the two rectangles. For fixed small width the bound is $o(V)$, which falls short of the required absolute accuracy. In particular it cannot rule out a finite contribution carried by a thin layer of parameters.

## 1. A separable replacement

Integrate out only the temporal links on an $A$ step. With adjacent spatial slices $X,Y$, the factor is
$$
 G_a(X,Y)=\int \exp\left(a\sum_{e=(x,y)}w(X_e U_y Y_e^{-1} U_x^{-1})\right)\prod_x dU_x,
$$
using normalized Haar and one positive link per edge. Constants from the alternative convention with exponent $-\beta\delta$ cancel. Replace this factor on every $A$ step by
$$
 G_a^\circ(X,Y)=G_a(X,I)G_a(I,Y)/G_a(I,I)
$$
where $I$ is the identity configuration. This disconnects the sides, preserving the same endpoint weights for all chains. The replacement makes both differences exactly zero. Cutting at every $A$ leaves chains with the same intervening letters on the two sides of each difference. For $H$ these are $B,B$ and for $R$ the empty intervening word, $B$, and $BB$. Endpoint orientation is the same on both sides. The denominators cancel by the common number of cuts.

Set $R_a=\log G_a-\log G_a^\circ$. For each word the log change from replacement to original lies between the expectations of $\sum_A R_a$ in those two laws, by Jensen's inequality applied in both directions. We will bound the expectation of $|R_a|$ in each law. The first estimate uses only the weak interaction across the indicated cut. The second treats the dependence on both endpoint fields.

## 2. A second moment at the endpoint, uniform in the other marks

In either law let $X_1$ be the first slice after the indicated step and let $D_i=\sum_p\delta((X_i)_p)$ sum over the $3V$ spatial plaquettes of a slice. Then for every spatial plaquette $p$,
$$
 \mathbb E\,\delta((X_1)_p)^2\le C\eta^2.                    \tag{S2}
$$
The same holds immediately before the step by time reversal. Assume $0\le a\le1$ in this section.

**Conditional comparison.** For $1\le j\le h$, expose the exterior of the first $j$ slices, including $X_{j+1}$. In the interior write all ordinary temporal steps from slice 1 through slice $j+1$ in temporal gauge, by changes of variables based at $X_{j+1}$. The seam integral is invariant under site gauges at each end separately. Thus there is no holonomy constraint on this open segment. Equivalently integrate its $j$ sets of temporal links after the change of variables. Against the reverse Markov law of $j$ product convolutions starting from $X_{j+1}$, the conditional density is proportional to
$$
 \exp(-\beta S_j)g(X_1),\qquad S_j=\sum_{i=1}^j D_i,
 \qquad \sup g/\inf g\le e^{6V}.
$$
Indeed $g$ depends on the fixed exterior and is one seam factor or its endpoint factor. The convolution on one link has normalized density $k_\beta(U)=e^{-\beta\delta(U)}/z_\beta$.

We claim the two bounds
$$
 \log\mathbb E e^{\beta(S_j-jD_{j+1})}\le Cj V,\qquad
 \log\mathbb E e^{\beta S_j}\le C(j+\beta)V.                  \tag{S3}
$$
For the first bound use a trial measure in which every link on every internal slice is independently drawn in a Haar cap of radius $\beta^{-1/2}$ about the corresponding link of $X_{j+1}$. The cap volume is at least $c\beta^{-3/2}$ and $z_\beta\le C\beta^{-3/2}$ by the radial integral on $S^3$ and $1-\cos\theta\ge 2\theta^2/\pi^2$. The temporal distances are at most $2/\sqrt\beta$, so the trial log density relative to the Markov law is at most $C j V$. The expected half-trace of each spatial plaquette under the trial is its reference value times $r^4$, where $1-r\le1/(2\beta)$ by the cap symmetry, independently on its four edges. Thus the expected $S_j$ is at most $jD_{j+1}+CjV/\beta$. Jensen under the trial bounds the normalizing integral of $e^{-\beta S_j}$ from below by $\exp(-\beta jD_{j+1}-CjV)$. Restricting the integral to the caps is legitimate since its integrand is positive. The oscillation of $g$ costs at most $6V$ in the logarithm. This proves the conditional form of the first bound. Repeating with identity reference costs at most $6\beta V$ extra on the final transition to the fixed exterior, and proves the second bound.

Now use the identity
$$
 D_1=\frac{S_h}{h}+\sum_{j=1}^{h-1}\frac{S_j-j D_{j+1}}{j(j+1)} .
$$
The displayed weights sum to one. Hölder and (S3) give
$\log\mathbb E e^{\beta D_1}\le C V(1+\log h+\beta/h)$.

**Spatial replication.** For completeness, one can pass to a single plaquette without assuming independence or conditioning on an exterior. In the full word law,
$$
 \mathbb E e^{\beta\delta((X_1)_p)}
 \le\left(\mathbb E e^{\beta D_1}\right)^{1/V}.               \tag{S4}
$$
Replicate the insertion along one spatial axis at a time. All modified couplings remain nonnegative, since multiplying by $e^{\beta\delta}$ simply sets one spatial plaquette coupling to zero, up to a constant. Before replication in a new axis the array is translation invariant along that axis except for one marked copy of the insertion pattern.

Here are details of positivity including the replacement. Take the chosen spatial axis as transfer direction. Ordinary crossing plaquette weights, after setting the crossing links to identity by the site gauge integration, are products of single-link convolutions with nonnegative multipliers $I_{l+1}(\gamma)/I_1(\gamma)$ in degree $l$ at coupling $\gamma>0$, with just the constant mode at zero. In the replacement, $G_a(X,I)$ is a layer of site spins with interactions $w(X_e U_y U_x^{-1})$ and $G_a(I,Y)=G_a(Y,I)$ by inversion and cyclicity. Their crossing interactions in the same gauge are single-spin convolutions of the same type. More explicitly each transfer step averages over the gauge at the next slice, acting by endpoint multiplication on its links and left multiplication on its attached spins. This orthogonal projection commutes with the crossing convolution since each single kernel is invariant under simultaneous left and right multiplication of its arguments. In-slice factors split into identical positive multiplication operators on the two sides. Therefore the homogeneous transfer $T$ and a step $T'$ with modified crossing plaquettes are positive trace class. Trace class follows from factorial decay of the single-variable coefficients, finite products and bounded multipliers.

If the insertion uses crossing plaquettes, the modified trace is $\operatorname{Tr}(T'T^{n-1})$. If it uses only in-slice plaquettes, use $T'=T^{1/2}fT^{1/2}$ with $f$ the insertion multiplier. Trace Hölder gives the upper bound $(\operatorname{Tr}(T')^n)^{1/n}(\operatorname{Tr}T^n)^{1-1/n}$, where the first trace means the trace of the $n$th power. Cycling the factors gives precisely the fully replicated numerator in that direction. After three axes this replicates one orientation of plaquettes throughout the slice, bounded by $D_1$ since the other deficits are nonnegative. This proves (S4). The exponential tail from (S4), capped by one up to $C\eta$, gives (S2) by integration.

## 3. The interaction between the two endpoint fields

We need a bound on the mixed difference
$$
 R_a(X,Y)=\log G_a(X,Y)-\log G_a(X,I)-\log G_a(I,Y)+\log G_a(I,I).
$$
Use a separate complex variable $z_e$ for every seam edge. The Taylor coefficients of $\log G$ with total order $k>0$ vanish on disconnected supports because integration factors over disjoint vertex sets. A coefficient with connected support is bounded in modulus by $C^k$, uniformly in $X,Y,n$.

Here is a direct proof of the uniform estimate. Expand each bond as $1+(e^{z_e w_e}-1)$. A connected set of $l$ edges has activity bounded by $(2r)^l$ for $|z_e|\le r\le1/2$, by integrating the product of these differences. Components must be vertex disjoint. The number of connected edge sets of size $l$ containing a specified vertex is at most $6^{2l}$ by walking the doubled edges. For a vertex subset $U$ denote its partition function by $Z_U$ with any allowed set of edges. In the ratio $Z_U/Z_{U\setminus\{x\}}$ the term one leaves $x$ uncovered. Every other term selects its component $C$ through $x$, with a quotient $Z_{U\setminus V(C)}/Z_{U\setminus\{x\}}$ bounded inductively by $2^l$. Thus for $r=1/1000$ the ratio differs from one by at most $\sum_{l\ge1}(144r)^l<1/2$. Induction proves nonvanishing and a branch of the log with modulus at most $|U|$ by summing logs of these ratios. To bound a coefficient of a given support set all other variables to zero. There are at most $k+1$ relevant vertices. The polydisk Cauchy bound is $(k+1)r^{-k}$.

Every coefficient $B(X,Y)$ is invariant under independent site gauges of $X$ and $Y$, as follows by changing the integrated spins. It is a polynomial of degree at most $k$ on each link by expansion of the exponential and logarithm. If the support is a tree both fields can be gauged to identity on it. Consequently the mixed difference vanishes, and there are no contributions below order four. 

Suppose $4\le k<n/4$. A connected support has a lift with no winding, since each fundamental cycle of a spanning tree has length at most $k$. Gauge away tree links separately for $X$ and $Y$. A remaining edge then carries a conjugate of the holonomy of a cycle of length at most $k$. Sorting its directed letters by axis with adjacent swaps and cancelling inverse pairs fills the loop with at most $k^2$ elementary plaquettes inside distance $2k$ of an anchor vertex. Each swap costs the distance of a plaquette holonomy to identity in the bi-invariant metric. Let $d_X,d_Y$ be the maximum distances to identity of the gauged links in the support, and $Q$ the surrounding plaquettes up to distance $2k$ (allow an extra two sites for bases). Then
$$
 d_X^2\le C k^4\sum_{p\in Q}\delta(X_p),\qquad
 d_Y^2\le C k^4\sum_{p\in Q}\delta(Y_p).
$$

In these gauge frames the mixed difference of $B$ is at most $C^k d_X^2 d_Y^2$. To see this, vary both arguments from identity by one-parameter shortest paths on each link. The first derivative at the identity in either argument vanishes for every fixed other argument, because simultaneous conjugation of its links leaves the coefficient unchanged and the adjoint action has no invariant linear forms. Thus the two-variable Taylor remainder uses two derivatives in each argument. On each link the coefficient along a unit-speed rotation is a trigonometric polynomial of degree at most $k$. Its derivative is bounded by $k(2k+1)$ times its supremum by Fourier integration. Apply this four times, summing over at most $k$ links per derivative and inserting the speeds $d_X,d_Y$. All polynomial factors are absorbed in $C^k$.

By (S2) and Cauchy–Schwarz in either word law the expected absolute mixed difference is at most $C^k\eta^2$, since $|Q|\le C k^3$. At orders $k\ge n/4$ use the uniform coefficient bound alone. There are at most $V C^k$ connected multi-indices of order $k$, by the doubled-edge walk and the compositions of $k$ among the selected edges. Therefore, increasing $C$ once, the expectation of $|R_a|$ is bounded by
$$
 V\eta^2\sum_{k\ge4}(Ca)^k+
 V\sum_{k\ge n/4}(Ca)^k\le C'Va^4(\eta^2+2^{-n/4})
$$
when $Ca\le1/2$. Jensen's comparison in §1 proves (S1).

## Scope, sources and falsifiers

The estimate uses the weak-coupling concentration of a spatial face at the cut, the absence of a conjugation-invariant linear form for $SU(2)$, and the girth of the lattice. It is a bound for a small marked coupling with unrestricted bulk coupling $\beta\ge1$. It supplies no small bound across the central square where both marks are strong. A direct estimate by absolute size at both endpoints still pays one factor of spatial volume.

The word arrangement and normalizations are from the one-box note (P5)–(P6). For the methods compare [Fröhlich, Israel, Lieb and Simon on reflection positivity](https://www.math.caltech.edu/SimonPapers/93.pdf), [Kotecký and Preiss on polymer expansions](https://www.math.ucla.edu/~biskup/290k.1.24w/PDFs/Kotecky-Preiss.pdf) and [Lüscher on Wilson transfer](https://doi.org/10.1007/BF01614090). The finite-volume estimates used here are derived above. Searches of the December notebook for seam and marked-layer arguments and PR 10132 rows 1515, 1576, 2272, 2288 and 2346–2349 informed the comparison. No priority or formal verification is claimed.

The exact finite tests in seed.py check the word cancellations, the Hölder weights and the coefficient at order four. Breaking an endpoint factor or removing a bond from the four-cycle changes these tests. The controls do not certify the analytic bounds.
