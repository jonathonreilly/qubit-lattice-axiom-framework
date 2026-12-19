# OA63. The cost of a split, a join and an arbitrary network of thick Wilson tubes

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-outside63. Working argument on the supplied four-dimensional pure isotropic SU(2) Wilson lattice at [8bcde9fa](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/8bcde9fa). Uses [OA62 §§1,4,5](outside62.md) and targets [FR62 §3](force62.md) and [GA30](activation30.md). No empirical input or independent verification.

The main issue at a split is a **shorter** cycle surviving a deletion anywhere on a very long detour. Bounding that shorter cycle term by term loses the price of the detour. Here the signed sum pays for **every** corridor, including bridges in graphs with arbitrarily many independent cycles. The entropy of very rough tubes still defeats these particular groups.

## 1. Statement and geometry

Use probability Haar and face weight $\exp(\beta\operatorname{Tr} U_p/2)$ divided by its Haar integral. On the ordinary spatial side $n$, time period $B$ torus write $Z(A)$ for the integral on the plaquettes in $A$, and $Z^{(2)}(A)$ for its counterpart on both lifts to period $2B$. Set
$$
 D(A)=2\log Z(A)-\log Z^{(2)}(A),\qquad
 d(A)=\sum_{J\subseteq A}(-1)^{|A\setminus J|}D(J).
$$
For all faces $F$, $\sum_{A\subseteq F}d(A)=D(F)=2G_B-G_{2B}\in[G_B,2G_B]$ on the full normalized positive Wilson transfer, as in OA62.

Take $H$ a sufficiently large integer, $\beta\ge H^4$, even $B,n\ge12H$. Use these embedded solid tubes made of lattice cubes.

* At each vertex of a finite connected loopless multigraph of degrees two through six, take a three-cube of side $H$ in a coordinate three-plane. Attach an arm of length $H$ and section $H\times H$ to each of as many distinct faces as its degree. This ball has disjoint square end disks. Its remaining boundary is a sphere with $q$ holes of area $(6+3q)H^2$ in total at degree $q$. Indeed, each arm adds four exposed rectangles and removes one face. The arms meet each other only on the attaching edges or corners of the cube.
* For each edge $e$ join two end disks by the product of the same square with a simple lattice path of length $l_e\ge H$ in the two complementary coordinates. Its first and last step must be along the respective arm axes. The square is translated along the path. Require that the assembled solid embeds with just the prescribed gluings, and has orientable boundary. Include also a single closed simple path times a square, without vertices. These conditions allow a corridor to turn into the fourth dimension. A planar rectangular grid with sufficiently long edges and its thickening in a coordinate three-plane also gives examples, including a periodic ladder with arbitrarily many cycles.
* Let $S$ be the boundary tiled in unit plaquettes. Let $C_S$ consist of the full square at **every** path vertex, including both end disks. Write $L=\sum_e l_e$, or the path length for a single closed path. Count turns only within the paths. Place no restriction on the time winding. Use one representation per distinct shell.

Then the intervals $[S,S\cup C_S]$ are disjoint and, uniformly in the graph, lengths and coupling,
$$
 \boxed{\quad
 |W(S)|:=\left|\sum_{S\subseteq A\subseteq S\cup C_S}d(A)\right|
 \le \exp[-(4-o(1))L/\sqrt H].
 \quad}                                                        \tag{1}
$$
Here and below $o(1)\to0$ as $H\to\infty$. For fixed $0\le\alpha<8$, restricting to at most $\alpha L/(\sqrt H\log H)$ turns gives
$$
 \sum_S |W(S)|\le B n^3 \exp[-(4-\alpha/2-o(1))B/(4\sqrt H)].     \tag{2}
$$
For fixed $\alpha>8$, $n\ge B$, the same sum for this choice of disks, already on single closed paths of length $2B$, is at least
$$
 \frac{B n^3}{2B}\exp[(\alpha/2-4-o(1))2B/\sqrt H].             \tag{3}
$$
For (3) take those path representations on their shells. No conclusion at equality is needed.

To prove disjointness, subdivide the graph by the unit strips, with the vertex balls and the path prisms as pieces. Each exposed piece is connected through edges off the disk rims. A closed tiled surface contained in $S\cup C_S$ must use each exposed piece and each disk in full or leave it out, by parity along its internal edges. At a rim the disk occurs exactly when the two exposed pieces have different membership. Thus another connected shell there is the boundary of a connected selection of pieces with the intervening disks glued, capped at its cut edges. Its genus is the cycle rank of the selected graph by adding the Euler characteristics $2-q$ with the closing disks. A proper connected selection loses rank. Indeed contract the selection to a point. Rank equality would leave a nontrivial tree with some other leaf, impossible by minimum degree two. The same reasoning works on a single cycle. Mutual containment forces identical shells. This argument also permits adjoining the disjoint groups from OA62 (8) after deduplication, since their disk subdivision is cyclic.

## 2. The unit-strip transfer at growing coupling

Write $h=H/\sqrt\beta\le H^{-1}$, $p_j=(I_j(\beta)/I_1(\beta))^{H^2}$, $j=1,2,\ldots$ the dimension. Put $d_0=4/H$. A disk flanked by half unit strips gives the symmetric matrix
$$
 M_{jl}=2h^3 p_j^{2/H}p_l^{2/H}
 \sum_{b=|j-l|+1,\;\mathrm{step}\;2}^{j+l-1} b p_b .              \tag{4}
$$
The harmless scalar $2h^3$ cancels in every doubling defect. This is OA62 (5) at cap area $H^2$ and unit-strip area $4H$. Multiplication by the central disk density is positive as an operator because that density is a convolution of positive face weights. Thus $M$ is positive semidefinite, with positive entries. The extra diagonal factors make it trace class.

Let $R=M/\|M\|$ in this section only. With $\Pi$ its top rank-one projection and $\rho$ its second eigenvalue,
$$
 \log\rho=-(4+o(1))/\sqrt H,\qquad \|R-\Pi\|=\rho .             \tag{5}
$$
Here the strips are thinner than in OA62. We give the stronger approximation needed. At $x=jh$ the Bessel bounds of OA62 §5 give $p_j\le C e^{-cx}$ and
$$
 \log p_j=-(x^2-h^2)/2+O(x^3/(H\sqrt\beta))\qquad(j+1\le\beta/2).
$$
Embed (4) in $L^2(0,\infty)$ on normalized mesh indicators with right endpoints $jh$, zero on the orthogonal complement. Its distance in operator norm from the kernel
$$
 K(x,y)=e^{-(x^2+y^2)/H}
 (e^{-(x-y)^2/2}-e^{-(x+y)^2/2})
$$
is $O(H^{-1})$. Indeed the embedded kernel values are $M_{jl}/h$. The sum $2h^2\sum b p_b$ is at most $C e^{-c'|x-y|}$ by summing the exponential tail from $|j-l|+1$. Outside the square of side $A=\sqrt H\log H$ one exterior weight costs $e^{-c\log^2 H}$ by monotonicity and the expansion at $A-O(h)$. The same tail estimate applies to $K$. Inside, up to $2A+2$ the relative error of Gaussian replacement is $O(h^2+A^3/H^3)=o(H^{-1})$, multiplying a kernel with the same integrable difference envelope. The midpoint sum with step $2h$ for $z e^{-z^2/2}$ on $[|x-y|,x+y]$ costs $C h e^{-c(x-y)^2}$ by integrating the absolute derivative. Moving through a mesh cell costs the same bound by differentiation of $K$. Both row and column error integrals are $O(H^{-1})$, proving the norm estimate by Cauchy.

The odd Hermite calculation of OA62 §5 now gives the first two eigenvalues of $K$ as $\lambda,\lambda v^2$, with $v=\exp[-\operatorname{arcosh}(1+2/H)]$ and $\lambda=\sqrt{2\pi v}\,v$. Thus the top is bounded away from zero and min-max gives (5) since the gap exceeds the error. The same estimates give $\|R\|_{\rm HS}^2\le C H^C$, for example using the exponential difference envelope with $p_j^{2/H}\le C e^{-c jh/H}$.

For a single closed path the lifted graph is either two copies or a cycle twice as long. In the latter case the grouped defect is $2\log\operatorname{Tr}R^L-\log\operatorname{Tr}R^{2L}$, since removing any strip kills the cycle. Here $\rho^L\le\operatorname{Tr}R^L-1\le C H^C\rho^{L-2}$ and $L\ge B$ for odd time winding. Thus the defect lies between $\rho^L/2$ and $C H^C\rho^{L-2}$ for such paths. This proves (1) on that class and gives the lower needed in (3).

## 3. Endpoint estimates uniform even as $h\to0$

Define
$$
 E_r(j,l)=\frac{(R^r)_{jl}}{jl(R^r)_{11}},\qquad u_r(j)=E_r(j,1),\quad r\ge1.
$$
Then $0\le E_r(j,l)\le p_j^{2/H}p_l^{2/H}$ and $u_r(j)\ge c$ for $jh\le1$, with absolute $c>0$. For the upper, strip off the two exterior diagonal factors. What remains is the two-boundary character coefficient of a positive measure. Each internal strip convolves with the central density of $4H$ faces, averaged in conjugacy at the boundaries, and each disk multiplies by its positive density. For one disk the two arguments coincide. Use $|\chi_j|\le j$ against that measure. For the lower it suffices to compare row $j$ of (4) with $j$ times row one. If $l<j$ then all $b\le2j$, so $p_b\ge c$, and $\sum b=jl$. If $l\ge j$, the terms with $b\le l$ have $p_b\ge p_l$ and their sum of indices is at least $jl/4$ by the arithmetic progression. Use also $p_j^{2/H}\ge c$ and multiply by the remaining nonnegative factors.

For $E_\infty$ use the same normalization on $\Pi$ and put $u_\infty(j)=E_\infty(j,1)$. Uniformly for all $r\ge1$,
$$
 E_\infty=u_\infty\otimes u_\infty,\qquad
 \|E_r-E_\infty\|_\infty+\|u_r-u_\infty\|_\infty
 \le C H^C\rho^r.                                              \tag{6}
$$
In fact $1=\|R^r\|\le (R^r)_{11}\sum_j j^2 p_j^{4/H}\le C(R^r)_{11} H^3/h^3$. This persists for $\Pi$. A row of $R$ has norm at most $C j h^{3/2} H^{3/2}$ using (4), $\sum b=jl$ and the same sum. For $r\ge2$, sandwich $R^{r-2}-\Pi$ between two copies of $R$ and divide the entry bound by $jl$. This costs at most $C h^3 H^3\rho^{r-2}$. Apply the lower on the normalizer and the upper on the normalized entries also when subtracting denominators. The case $r=1$ is immediate. A denominator estimated solely by its contribution from the trivial representation would lose uniformity here.

## 4. The exact subtraction along every edge

Subset inversion gives
$$
 W(S)=\sum_{J\subseteq S}(-1)^{|S\setminus J|}D(J\cup C_S).
$$
On an exposed connected patch a single missing tile forces the trivial character throughout. Its internal edge integrals identify dimensions and any missing face contributes dimension one. Thus each such patch can be summed as present minus absent. At an intact vertex of degree $q$ the boundary amplitude has one common dimension $j$ with coefficient $j^{2-q}p_j^{6+3q}$ against the $q$ boundary characters. To see the dimension power, successively integrate along a dual tree to a polygon, paying $1/j$ for each gluing of two faces. Gauge fixing a primal tree leaves the $q$ based boundary loops joined by connectors. Averaging a conjugation $gWg^{-1}$ inside a trace replaces it by $\chi_j(W)I/j$ by Schur orthogonality. The disk coefficient $j$ therefore acquires $q-1$ factors $1/j$. This is the sphere-with-holes gluing in Hetrick §4, with the normalized real Wilson coefficients. Annuli give diagonal propagation. The doubled torus gives a two-sheeted graph cover because the pieces lift separately with the incidences permuted at the ends. No assumption of an odd total winding for each subcycle enters.

For a corridor of $l_e$ strips put $k=l_e+1$. Its $k$ disks and $k-1$ annuli give $R^k$ up to a scalar and removal of the exterior half-strip diagonals. Divide by its $11$ entry and take out the factors $jl$. A missing annulus $i$, $1\le i<k$, inserts the coordinate projection onto dimension one after the first $i$ factors. With first and last cuts $i\le j$, the normalized edge kernel is
$$
 u_i\otimes u_{k-j}.
$$
The middle contributes only a positive scalar. All scalars cancel between the square and double cover, even when the edge permutes sheets. Each extracted dimension at an endpoint combines with its vertex coefficient. Thus, conditional on the present or absent status of vertex patches, use independent vertex measures
$$
 \nu_v(j)\propto j^2 p_j^{6+3q-2q/H}
 \quad\text{or}\quad\nu_v=\delta_1
$$
respectively. The subtraction in the exponent removes the artificial exterior half strips. Their normalizers cancel as well. Each measure gives mass at least $c>0$ to $jh\le1$, since the intact numerator summed there is at least $c h^{-3}$ and the total at most $C h^{-3}$ by the Bessel bounds.

Let $f$ be twice the log of the expectation of the product of the edge kernels minus the corresponding log on the double cover, using the same kernel at both lifts of an edge. For each edge write $f(A)$ with all other arguments suppressed and $f_{ij}=f(u_i\otimes u_{k-j})$. Summing over arbitrarily many cuts between $i$ and $j$ gives zero for $j>i+1$, because their presence affects only the canceled scalar. Thus the signed operation at this edge is exactly
$$
 \begin{split}
 \mathcal D_e f
 &= f(E_k)-\sum_{i=1}^{k-1} f_{ii}+\sum_{i=1}^{k-2} f_{i,i+1} \\
 &= f(E_k)-f_{k-1,1}
 +\sum_{i=1}^{k-2}(f_{i,i+1}-f_{i,i}-f_{k-1,i+1}+f_{k-1,i}).       \tag{7}
 \end{split}
$$
The notation $f_{k-1,1}$ in the second line denotes evaluation at the product, without asserting such a cut pattern. Telescope to verify the equality. The second line separates a small deviation from a product and mixed changes of the two endpoints. It is here that shorter closed cycles are subtracted. For a theta graph (two vertices with three corridors), cutting one of the two identically wired corridors can leave a winding cycle on the other two. Replacing (7) by just the intact value would miss that cycle.

## 5. A uniform estimate of the many mixed changes

Use (7) at every edge. For a first difference in its second line, interpolate affinely from $u_{k-1}\otimes u_{k-1}$ to $E_k$. The increment has sup norm $\le C H^C\rho^{k-1}$ by (6). For a four-term difference, interpolate in the **two** factors of the product separately. The two increments have norms at most
$$
 C H^C\rho^i,\qquad C H^C\rho^{k-i-1},
$$
respectively. Their product pays the same exponential price, even for a very unbalanced cut. These bounds are useful for arbitrarily many edges only if mixed differentiation avoids a factorial.

Here is the needed estimate. At any point of the real interpolation cube, vary every scalar parameter independently in a complex disk of radius $c_0/\|\Delta\|_\infty$ about it, where $\Delta$ is its own increment and $c_0>0$ is absolute. A zero increment contributes zero difference. The two partition functions defining $f$ have analytic logarithms bounded by $C|V|$ on this polydisc, where $V$ is the graph vertex set. Use the branch real at the center.

Indeed write each edge factor as $a\otimes b+J$. The endpoint functions are bounded by two and within $c_0$ of nonnegative functions bounded by one that are uniformly positive on $jh\le1$. On edges with a first difference keep the fixed product, so $\|J\|_\infty\le C H^C\rho^{k-1}+c_0\le 2c_0$ eventually since $k>H$. The other edges have $J=0$. The expectation of the product of the endpoint functions at any vertex is bounded away from zero with positive real part by the degree bound and the mass estimate, taking $c_0$ small. Divide out these one-vertex factors.

Expand in $J$'s. Disjoint connected edge components factor under the vertex product law. Each connected nonempty set of $r$ chosen edges has complex weight at most $(C c_0)^r$ by the bounds at its at most $2r$ touched vertices. Count such sets through any vertex by at most $6^{2r}$ using a tour doubling each edge. This applies equally to the two-sheeted graph. Let $\Xi(U)$ be the sum of products of weights over collections on a vertex subset $U$ disjoint in vertices. For $x\in U$, separate collections leaving $x$ unused from those with a unique component $P$ through $x$. Induction from $\Xi(\varnothing)=1$ gives
$$
 \left|\frac{\Xi(U)}{\Xi(U\setminus\{x\})}-1\right|
 \le\sum_{P\ni x}|w(P)|2^{|V(P)|-1}\le1/2 .
$$
Indeed the remaining ratio deletes $|V(P)|-1$ more vertices from $U\setminus\{x\}$, each deletion costing at most two by the induction hypothesis. Choose $c_0$ by the geometric sum. Taking logs of these ratios and the one-vertex factors proves the asserted analytic bound.

Integrate the mixed derivative once in each parameter. The polydisc Cauchy estimate costs $C|V|$ times the product of $2\|\Delta\|_\infty/c_0$ over all parameters, since each order is one. The same parameter on both lifted edges is already included. Sum the choices in (7) and the $2^{|V|}$ statuses of the exposed vertex patches. This proves
$$
 |W(S)|\le C |V| 2^{|V|}\prod_e \left(C H^C(l_e+1)\rho^{l_e}\right).       \tag{8}
$$
As $|V|\le |E|\le L/H$ and $\log(l_e+1)/l_e=O(\log H/H)$, all extra logarithms are $o(L/\sqrt H)$. This proves (1). The estimate covers the alternating sum, with no assertion of either sign for it.

## 6. Counting the geometry and a sharp failure control

If the full solid has no cycle odd in time, its double cover splits and all defects vanish. Otherwise there is a simple graph cycle odd in time. Travel its paths and join their endpoints via centers of vertex balls, costing at most $3H$ per visited vertex. This gives $B\le L+3H|V|\le4L$. The closed path case has $B\le L$.

At fixed $H,L$, after choosing a starting point in $Bn^3$ ways, there are at most
$$
 \exp[O((L/H+1)\log H)]
 \sum_{0\le j\le \alpha L/(\sqrt H\log H)}\binom Lj 8^j             \tag{9}
$$
descriptions up to a constant factor. At a new vertex record the coordinate orientation and active arms, then follow unvisited edges in deterministic arm order by depth first search. For each new edge record its length, initial direction and the successive turns, reversing the recorded path on return. The far port and the arriving arm direction locate the far cube, so previously visited vertices are recognized by location. Finite local choices suffice. There are at most $L/H$ edges. Composing $L$ into their lengths costs at most $\sum_{i\le L/H}\binom Li\le\exp[O((L/H)\log H)]$. Turn positions in the concatenated first traversals cost the displayed binomial sum. A closed path needs just its initial square, initial direction and turn data. For fixed positive $\alpha$ the log of that sum is at most $(\alpha/2+o(1))L/\sqrt H$ by the binomial polynomial at argument $\alpha/(8\sqrt H\log H)$, and it vanishes for $\alpha=0$. Sum (1) over $L\ge B/4$, absorbing the polynomial geometric-series cost since $B\ge12H$. This proves (2).

For (3) work in $x,t$ with the section in $y,z$. Choose $r$ the largest even integer $\le\alpha B/(\sqrt H\log H)$. Alternate $r$ positive time runs with $r$ horizontal runs, the latter alternating east and west. Compose time length $B$ and horizontal lengths $B/2$ in each sign separately. This yields
$$
 \binom{B-1}{r-1}\binom{B/2-1}{r/2-1}^{\!2}
$$
based paths of length $2B$ and $2r$ turns. The distinct horizontal levels, positive time progression once around the circle and horizontal lengths below $n$ ensure simplicity. The boundary determines the path and the section. Positive time fixes orientation, so all translations give at most $2B$ descriptions per shell. The log of the count before translation is $(\alpha/2+o(1))2B/\sqrt H$, by $\log\binom ab=b\log(a/b)+O(b)$ for $1\le b\le a/2$ and $r\to\infty$ uniformly. Each path winds oddly. The lower in §2 proves (3).

## 7. Consequence and limits

Take all groups in (2) once, for $H_0\le H\le H_{\max}=\min(\lfloor\beta^{1/4}\rfloor,\lfloor B/12\rfloor,\lfloor n/12\rfloor)$, with sufficiently large fixed $H_0(\alpha)$. Their aggregate divided by $n^3$ has absolute value at most
$$
 B H_{\max}\exp[-c_\alpha B/\sqrt{H_{\max}}],\qquad
 0<c_\alpha<(4-\alpha/2)/4.                                    \tag{10}
$$
Use zero for an empty range. At fixed coupling the cost has exponential rate at least $c_\alpha\beta^{-1/8}$ in the volume-first order of FR62. Thus a physical scale $m_\beta$ with $\liminf m_\beta\beta^{-1/8}>0$ would pay for these groups in that test. There is no scale determination here. The residual signed pressure still needs its own upper, on the same sequence, as do the matching and vacuum questions. In a simultaneous limit insert $n^3$ times (10) into the finite log heat bound before trying GA30. Convergence of the density alone is insufficient there.

For comparison, massless Bose modes of dispersion $|p|$ in three spatial dimensions give log heat per volume at least $c B^{-3}$ in lattice units by counting $0<|p|\le1/B$ after the volume limit. A massive dispersion $\sqrt{g^2+|p|^2}$ gives at most $C B^{-3}e^{-gB/\sqrt2}$ at $gB\ge1$ by $\sqrt{g^2+|p|^2}\ge(g+|p|)/\sqrt2$ and integrating the geometric tail. One spatially global collapsing eigenvalue $e^{-1/B^2}$ contributes $2\log(1+e^{-1/B})-\log(1+e^{-2/B})\to\log2$ to the full defect but zero density. All are comparisons outside Wilson. No estimate here would detect an additional independent sector by these groups alone.

Decision on 18 December 2026. Keep the signed subtraction (7) for high genus. Retire an unrestricted absolute sum of the complete square-disk groups by (3). The obstruction there is already present on a single path. Next seek cancellations **between** two path choices at a turn, or sum them with surfaces spanning the detour before taking absolute values. The geometric count (9) specifies the gain required. This subdivision involves exact finite differences of partition functions. Direct enumeration can require exponentially many subsets and the character products have infinite dimension. The cancellation is analytic and supplies no cheap simulation.

## 8. Sources and verification

Read the active target, the recent handoff at 8bcde9fa, OA61 §§1–3 and OA62 §§1–6, [CI62](circle62.md), FR62 §3 and GA30 including their orders of limits. Searches on the default branch and open PRs for “Wilson theta graph”, “Wilson split join” and “Wilson covering pressure” returned no matching estimate among the examined results. The two latter searches returned no hits. No novelty inference.

* James E. Hetrick, [§4, pp. 4–5, (26), (27) and Figure 1](https://arxiv.org/pdf/hep-lat/9212005#page=4), supplies the two-dimensional lattice pair-of-pants coefficient and boundary gluing. The three characters have a common label, with one inverse dimension and a face coefficient per tile. The present strips and disks require the separate multiplication in (4).
* Bill Jackson, Aldo Procacci and Alan D. Sokal, [pp. 6–8, proof of Proposition 2.1, (2.4) and Proposition 3.1](https://webspace.maths.qmul.ac.uk/b.jackson/jps_arxiv.pdf#page=7), reorganize a graph polynomial by connected components on a vertex partition. Their criterion (3.2) bounds the absolute weights meeting one vertex after multiplication by $e^{\alpha |S|}$. Section 5 adapts this to complex perturbations of products with different endpoint laws and proves the required deletion bound directly. The complex neighborhoods control mixed derivatives of the signed pressure.
* Yufei Zhao, [§3, Definition 3.5 and Proposition 3.7](https://arxiv.org/pdf/1104.3704#page=8), chooses a set of vertices from the bipartite violated-edge graph and swaps their two labels, preserving the violation set. This suggested tracking the two sheets edge by edge. Here the permutations are fixed by time winding and no bipartite swapping property or sign inequality for the interacting transfer is assumed.

Run [outside63.py](outside63.py) with Python 3. The [output](OUTSIDE63.txt) concerns finite algebra and asymptotic controls only. No continuum or infinite-dimensional bound is certified by that replay. Independent review should attack the normalized endpoints, the deletion of scalar factors on the cover, every mixed change in (7) and the path count.
