# WF193. How long can spatial Wilson flow precede the path average?

Working extension of [CL193 §2](laplacian193.md). Use the same thermal or stationary Wilson probabilities, box $D$, exterior $\mathcal O$, heat time $t\asymp m^2$, $\beta=O(\log m)$, $R$ and $S$. Allow **any fixed smooth finite-dimensional unitary representation** $\rho$ of SU(2) with no invariant vector. Put $q=2$, or $q=3$ if every unit vector has discrete stabilizer, as in the fundamental.

Evolve links by negative round-metric gradient of $\sum_p(1-\operatorname{Re}U_p)$ for a duration $\tau$, with no coupling in this generator, on $D$ or on a larger coordinate box of the same dimension. Use internal faces with open ends, allowing periodic directions as in CL193. This is spatial flow for $d=3$. Use the resulting links on $D$ to define $L$, $\lambda$ and $W$ of CL193. In particular flow and path averaging have different clocks.

For any fixed $\kappa$ with
$$
 0\le\tau\le\kappa\log m,\qquad \kappa<\frac{q}{3d(d+2)},            \tag{1}
$$
the full conclusion of CL193 (3) holds, with possibly different constants. For spatial flow this allows $\kappa<2/45$ in the adjoint and $\kappa<1/15$ in the fundamental. Reflected tests can use different time slices. For spacetime flow require the other test to use only raw links in $\mathcal O$. This does not test the physically long initial flow of [FL30](flow30.md), which also uses different readings and coupling.

## 1. The cost under independent Haar

Fix a tile $Q$ of side lengths between $b$ and $2b$, $b\to\infty$, and use independent Haar links. For each $\epsilon>0$ sufficiently small there is $\gamma>0$ such that the following event has probability at most
$$
                 \exp\{-[q(d-1)-\epsilon]|Q|\log b\}.              \tag{2}
$$
There is a section $f$ with $\sum_Q |f|^2=|Q|$ and energy on the tile edges at most $\gamma |Q|/b^2$, with edges in the boundary layers of thickness $\lceil\sqrt b\rceil$ allowed arbitrary replacement. This last clause means the energy is taken after some such replacement. It handles the influence of omitted faces.

First, for every unit $v$ and Haar $g$,
$$
 P(\|\rho(g)v-v\|\le h)\le C_\rho h^q .
$$
The map $X\mapsto d\rho(X)v$ has real rank at least two. Indeed its kernel is a Lie subalgebra, and two independent imaginary quaternions generate the third direction by the cross product. Full kernel would fix $v$ under all exponentials, hence the group. For discrete stabilizer the rank is three. The $q$th singular value thus has a positive uniform minimum by compactness, also after left translation of the chart. To see the volume bound, use small exponential balls about finitely many group points. At each chart center choose $q$ orthonormal input directions and their output singular directions for this $v$. On a sufficiently small ball the projected derivative in those directions differs by at most half the minimum from its central matrix, uniformly by bounded second derivatives. Along a fixed remaining coordinate slice, integrate on straight segments to bound input distances by a constant times output distances. Hence the accepted slice has diameter $O_\rho(h)$, and bounded chart densities give the claim.

Fix a large integer $K$ and pack disjoint cubes of side $K$ inside the tile beyond the boundary layers. Only $o(|Q|)$ vertices are lost. By the scalar deviation estimate of CL193, $\sum_Q(|f|-\overline{|f|})^2\le4\gamma |Q|$. For small $\gamma$ the mean is at least $3/4$. Thus at most $64\gamma |Q|$ vertices have norm below $1/2$, and at most $\gamma |Q|$ edges have discrepancy above $1/b$. Discard cubes meeting either failure. The surviving cubes cover at least $(1-o(1)-65K^d\gamma)|Q|$ vertices.

In each surviving cube use any fixed spanning tree to put the tree edges in identity gauge. Conditional on tree links the
$$
             J=d(K-1)K^{d-1}-K^d+1
$$
other links still have independent Haar law under these fixed translations. Each transported section value differs from the root value by at most $K^d/b$. Thus every one of the $J$ matrices moves the **same normalized root vector** by at most $(4K^d+2)/b$. This conclusion holds even if the witness was selected from the whole configuration. A $1/b$ net on the unit sphere has size at most $(1+2b)^{2\dim_\mathbb C\rho}$ by packing disjoint half-radius balls. Moving to its nearest point costs at most $2/b$ more. The probability in one cube is therefore at most
$$
  (1+2b)^{2\dim_\mathbb C\rho}\big(C_{\rho,K} b^{-q}\big)^J .
$$
The existence tests on disjoint cubes are independent. Sum over at most $2^{|Q|}$ choices of the surviving cubes. First choose $K$ large so $(qJ-2\dim_\mathbb C\rho)/K^d$ is close to $q(d-1)$, then $\gamma$ small, then $b$ large. This proves (2). One cannot use $q=3$ for a rotation axis in the adjoint. Its image is uniform on a two-sphere and the cap probability is $h^2/4$ for $0\le h\le2$.

## 2. The change in law and locality

Run the flow on a tile alone, without the faces leaving it. Given the other raw links, the initial density of $M$ tile links against product Haar is at most $(20 B^{3/2})^M$, $B=1+6\beta$. Indeed CL193's polar denominator gives this one-link supremum even when every other link is specified. The sequential densities use averages of those conditional laws. The tile flow is a diffeomorphism by smoothness, compactness and backward integration. Its vector field has divergence $-12\sum_{p\subset Q}\operatorname{Re}U_p$. Each face is linear in each of four unit quaternions and the spherical Laplacian of a linear coordinate on $S^3$ is minus three times that coordinate, by tracing along three orthogonal unit great circles. The volume Jacobian has logarithmic derivative equal to this divergence by differentiation of the determinant in volume coordinates. Thus the output density conditional on the exterior **before** flow is at most
$$
 \exp\!\left\{|Q|\left[d\log(20 B^{3/2})+6d(d-1)\tau\right]\right\}.       \tag{3}
$$
The inverse determinant is needed here. Compare Martin Lüscher, [§3 (3.5)–(3.9)](https://arxiv.org/pdf/0907.5491#page=7), for the differentiation and Wilson Jacobian in another group and normalization.

For clarity, on each edge the vector field is a sum of at most $2(d-1)$ terms $(I-uu^\top)z$ with $u$ its unit quaternion and $z$ a product of three other unit quaternions or their inverses. Thus two such edge derivatives with the same incident faces differ by at most $A=10(d-1)$ times the largest chord difference on those faces. Compare tile and actual flow starting from the same tile links. Let $l_e$ be the distance of an edge from the tile boundary in the graph joining links on common faces, with boundary-incident edges at distance zero. Write $M(s)$ for the maximum of $e^{l_e}$ times the link differences at duration $s$. Then
$$
               M(s)\le 2+A\mathrm e\int_0^s M(u)\,du .
$$
At boundary edges use chord diameter two, and elsewhere use the preceding derivative estimate with distance loss one. Thus discrepancies beyond $\lceil\sqrt b\rceil$ layers are at most $2\exp[A\mathrm e\tau-\sqrt b+O(1)]$ since one adjacency shifts a coordinate by at most one. This also constructs the comparison with infinite slice flow by exhaustion, since the interior comparisons are Cauchy and the integral equations are local.

## 3. The two tails

Set $b=\lfloor aR\rfloor$ for any fixed $a>0$. If the actual lowest eigenvalue is below $\gamma/(4b^2)$, some tile with positive mass has energy quotient below that level by dropping crossing edges. Replace its interior links by the tile-only evolved ones, keeping its actual boundary layers. The square root of the quotient changes by at most a dimension and representation constant times the largest replaced chord error, by the triangle inequality on the edge array and the bounded differential of $\rho$. It is $o(1/b)$ by §2. Therefore the tile-only event of (2) holds. Conditional on the tile's raw exterior use (2) times (3), then average given $\mathcal O$. Because $\log b\sim 2\log m/(d+2)$ and $\log B=o(\log m)$, (1) allows $\epsilon$ small enough to retain a negative exponent $-c|Q|\log m$. Summing at most polynomially many tiles gives
$$
       P\big(\lambda<\gamma/(4b^2)\mid\mathcal O\big)\le e^{-c_a S}.
$$
This is the exceptional estimate of CL193 (4), with typical trace at most $(\dim\rho)|D|\exp[-c_0\gamma S/(4a^2)]$ for $t\ge c_0m^2$.

For a norm lower put $n=\lfloor R\rfloor$. In an interior cube of side $3n$ require initial angular distances to identity at most $e^{-A\tau}/(4n)$. Sequential conditioning as in CL193 costs at most $C n^d(1+\beta+\tau+\log n)\le CS$ in negative log probability. Within that cube the isolated flow stays within $1/(4n)$ of the identity solution by the same derivative bound and Gronwall without weights. Actual flow differs from it in the central cube of side $n$ by $o(1/n)$ by the weighted comparison. Hence the sine test of CL193 gives $\lambda\le C_\rho/n^2$ and $\|W\|_2\ge e^{-CS}$. Now choose $a$ small and apply the exceptional conditional Cauchy argument there. This proves the claimed normalized exterior loss.

**Controls and next test.** [Finite checks](flow193.py) test the direction and coefficient of the volume change, tree constraints and stabilizer rank. No independent or formal verification. A trivial summand carries a parallel section on an open box and breaks the lowest-eigenvalue test. At much longer initial times the price (3) alone exceeds (2). To proceed for flow at a fixed physical width one needs a different estimate, for example on the surviving curvature after the initial flow. No Wilson transfer or matched gap follows.
