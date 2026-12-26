# LN215. A signed array on ordinary Wilson tori controls every separated product

26 December 2026 UTC. Working argument on the isotropic four-dimensional Wilson SU(2) model, probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. It applies to a chosen translation-invariant Gibbs law with axial site reflection positivity, even if the ordinary periodic measures do not select this phase. No empirical or framework inputs. The array bound needed on logarithmic running remains open.

## 1. A single geometry

Fix the cutoff first. Let $g$ be a bounded real gauge-invariant mark supported with endpoints in $[-w,w]^4$, even under the four axial reflections. Use the **same function**, including any phase mean subtractions and normalizations, on every torus. For integers $d>w$, even $p\ge2$, on the ordinary side-$2dp$ four-torus put
$$
 J_{d,p}(g)=\left(E_{\rm tor}\prod_{j\in\{0,\ldots,p-1\}^4}
                        g(2d j)\right)^{1/p^4}.
$$
The signed expectation is nonnegative. For every finite list of $k\ge1$ translates in the chosen infinite law with pairwise time differences at least $2d$,
$$
 \boxed{\displaystyle
      \left|E\prod_{i=1}^k g(x_i)\right|^{1/k}
                 \le \liminf_{p\to\infty,\ p\ {\rm even}} J_{d,p}(g).}   \tag{1}
$$
Spatial displacements are unrestricted. Neither absolute values inside the torus integral nor a positive lower bound on its signed numerator are needed.

### The finite-torus step

Take any direction as time. In a slab from $-d$ to $d$ insert at its center an array $A$ of these marks on that time slice. Let $B_A$ be the resulting row kernel with both spatial half weights, temporal integrations and the same normalization per step as the empty transfer $P$. Reflection makes $B_A$ selfadjoint, even for signed insertions. The kernels are Hilbert–Schmidt at finite side. The ordinary $P$ is positive semidefinite as in [SP192 §1](spectrum192.md). For $q$ such arrays $A_i$ at cyclic spacings $2d+r_i$, $r_i\ge0$, with $\sum_i(2d+r_i)=2dp$, trace Hölder gives
$$
 \frac{|\operatorname{Tr}\prod_i(B_{A_i}P^{r_i})|}
      {\operatorname{Tr}P^{2dp}}
 \le\prod_i
 \left(\frac{\operatorname{Tr} B_{A_i}^{p}}
                  {\operatorname{Tr}P^{2dp}}\right)^{1/p}.           \tag{2}
$$
Each right-hand factor is the $p$th root of the ordinary signed expectation of the aligned repetitions of that array. Use exponent $p$ for each $B_{A_i}$ and $2dp/r_i$ for each nonzero gap. The reciprocal exponents sum to one. Thus even the normalization cancels exactly.

For completeness, singular values of a product obey the partial-product inequalities against the coordinatewise products of decreasing singular values. Take norms of each exterior power, using multiplicativity and a singular basis. On taking logs and summing the positive parts above any common threshold $t$, the inequalities persist by maximizing partial sums minus their length times $t$. Integrate against $e^t\,dt$, using $\int (x-t)_+ e^t\,dt=e^x$ on the real line and zero contribution from a zero singular value. This bounds the trace norm by the sum of the coordinatewise products. Scalar Hölder proves the stated trace inequality, including for compact operators by the same finite partial sums.

In particular a Cartesian product of four sets of cyclic positions, each with spacings at least $2d$, has absolute signed expectation bounded by $J_{d,p}(g)$ raised to the number of marks. Apply (2) in each direction in turn. Every layer in the chosen direction has the same remaining pattern. The first application gives nonnegativity when that direction already has full regular spacing. More generally the same bound holds for a union of time layers with these time spacings where **each** layer is its own Cartesian product of three such spatial sets. First apply (2) in time to its possibly different layers, then the Cartesian argument on each repeated layer.

## 2. Transferring a signed product from a Gibbs phase

Let $F$ be the original product inside a cube of integer side $a$, leaving all centers at least $d$ from every face. Write $N=dp$ and take the largest dyadic $l$ with $la\le N$. Reflect the entire word repeatedly across the outer site planes, doubling in each direction up to a cube of side $la$ inside $[0,N]^4$. Use $1$ on the empty part. Call the tiled product $F_N$. Reflected Cauchy against $1$ gives
$$
                |E F|^{l^4}\le |E F_N| .
$$
Here $l^4\asymp_a N^4$ for **every** sufficiently large $p$. Let $F_{2N}$ on the side-$2N$ torus be the 16 reflected copies of $F_N$, one reflection choice per axis. Each occupied time has exactly one original type of center, replicated in a Cartesian spatial pattern. Spacings are at least $2d$ in time and within each spatial pattern, also across the unused margins. Thus (2) bounds its torus expectation by $J_{d,p}(g)^{16kl^4}$ in modulus.

We prove, writing $V=N^4$ at fixed cutoff,
$$
 |E F_N|^{16}
 \ \le\ \exp(O_{\beta,g,a}(N^3\log(2N)))\,
           |E_{\rm tor}F_{2N}|+\exp(-\omega(V)),                   \tag{3}
$$
where the last term decays faster than $e^{-cV}$ for every fixed $c$. This step matters for signed marks. A density comparison alone could replace $F_N$ by $|F_N|$ and lose the cancellations.

**Boundary tensor.** In the closed tile $[0,N]^4$ keep every link lying in any face as boundary data $b$. Give a plaquette contained in $r$ faces the fraction $2^{-r}$ of its action, including the full action at $r=0$. Define $t(b)$ by integrating the resulting Boltzmann weight times $F_N$ over all nonboundary links. Define $Z$ by omitting $F_N$ and integrating **all** tile links. Conditional on the exterior and boundary, the interior law has precisely the indicated weight up to normalization. Indeed a plaquette using an interior link stays in the tile. The conditional denominator differs from $Z$ by at most a factor $\exp(O(\beta N^3))$ either way since only boundary-touching plaquettes change. The boundary marginal against product Haar has the same upper by conditioning on all other links. Hence
$$
        |E F_N|\le e^{O(\beta N^3)}\,\|t\|_{L^2(db)}/Z .
$$
Also the empty periodic partition on the 16 tiles differs from $Z^{16}$ by at most the same type of factor. Delete all plaquettes meeting boundary links in both expressions, after which shared and independent unused link integrals are equally one.

**Only seam links need a grid.** Take a positive degree-$12V^2$ polynomial cubature on $S^3$ with at most $V^{O(1)}$ nodes, symmetrized under inversion. This exists by convex combination of the vector of polynomial moments on the compact sphere. In $\int t^2\,db$ and the integral of the 16 reflected tiles, changing just the shared boundary integrations to this grid costs $\exp(-\omega(V))$ absolute error. Indeed all marks miss these links. Taylor expand each touching plaquette exponential through order $V^2$, keeping the other weights exact. At fixed $\beta$ the factorial tail beats $\exp(-cV^2\log V)$ for some $c>0$, before a cost at most $\exp(O_{\beta,g,a}(V))$. Each link on the torus meets six plaquettes, and in the two-tile square at most twelve occurrences. All denominators used here are at least $\exp(-O_\beta(V))$.

Give the tensor $T$ one index for each incidence of a boundary link with a face, grouped into four pairs of opposite faces. For a link on $r\ge1$ faces enforce equality of the $r$ indices by setting incompatible entries to zero. Multiply $t(b)$ by one grid weight $q(b_e)^{1/2^r}$ per such link. Then $\|T\|_F^2$ dominates the grid version of $\int t^2\,db$, since $q^{2/2^r}\ge q$. No lower bound on grid weights enters.

**Sewing across four directions.** Flatten $T$ into a real matrix $M$ with the first pair of opposite faces as rows and the remaining indices as columns. Replacing it by $M^{\mathsf T}M$ sews a reflected duplicate across both of those faces. The new tensor has two copies of each remaining face pair. Continue with the next direction, grouping all copies of its pair. At each step
$$
     \|M\|_F^2\le \sqrt{\operatorname{rank}M}\,
                              \|M^{\mathsf T}M\|_F .
$$
This is Cauchy on squared singular values. Each rank is at most $\exp(O(N^3\log(2N)))$ by the number of boundary indices. The final scalar is exactly the periodic signed integral of $F_{2N}$ with grid seam links. Indeed in folded coordinates each contraction joins corresponding faces with equal tangential data. At an intersection the equalities inside the tensors and across the $r$ faces identify all $2^r$ occurrences of a link, with total weight $q$. The plaquette fractions likewise sum to one. Reflection preserves the weight and the mark, with inversion of reversed links. Thus $\|T\|_F^{16}$ is bounded by the stated subextensive factor times this nonnegative scalar. Removing the seam grid proves (3). Taking $16kl^4$th roots, the additive term disappears and the prefactor tends to one. This proves (1).

## 3. A bounded insertion, including arbitrary incoming states

Write $J_d=\liminf_{p\to\infty,\ p\ {\rm even}}J_{d,p}(g)$. On the time-reflected space of this same phase,
$$
 A_d[F]=[(\tau_{d e_0}g)\,\tau_{2d e_0}F],\qquad
                           \|A_d\|\le J_d .                         \tag{4}
$$
Indeed the formula is symmetric on the dense space of bounded gauge-invariant future cylinder functions by reflection and translation. This domain is closed under the indicated products since the mark is bounded at each fixed cutoff. It respects null vectors by moving the insertion to the opposite argument. We can prove the bound there without assuming boundedness on the completion.

For a gauge-invariant future cylinder polynomial $F$ apply §2 to the ordinary word representing $\langle[F],A_d^{2r}[F]\rangle$. This is a train of $2r$ marks, spaced by $2d$, with ends $\theta\bar F$ and $\tau_{4rd e_0} F$. The end readings use only the regions on or before the initial row and on or after the final row. Enlarge the initial tile to leave margins $d$ also outside the end readings. The proof of (3) is unchanged. Expand each copy of an end reading on the torus as a finite sum of products of single-link functions. Let $C_F\ge1$ bound the sum over terms of the product of their sup norms, with coefficients included. This is fixed independently of $r,N$.

In the time application of (2) keep the marked slabs as before. Charge a row function by its multiplication norm (exponent infinity). Charge a single intervening temporal step carrying link readings by exponent $2N$. Its kernel $D$ is dominated entrywise in absolute value by $cP$, $c$ the product of the sup norms of these readings. Expanding $\operatorname{Tr}(D^*D)^N$ around the circle bounds it by $c^{2N}\operatorname{Tr}P^{2N}$. Thus all extra factors cost at most $C_F^2$ per original train. The spatial applications of (2) only see the repeated marks. Taking roots as before gives
$$
      0\le\langle[F],A_d^{2r}[F]\rangle\le C_F^2 J_d^{2r}.
$$
For a unit vector in this domain, iterating Cauchy on powers of two now gives (4). Take these powers at **fixed cutoff**, before any refinement. Products and linear combinations of link polynomials, averaged over vertex gauges, are dense in the invariant cylinder space by compactness and polynomial approximation. The bounded extension agrees with the cylinder operator on its full domain, by testing against the dense polynomial class and using symmetry. The bound extends to the full bounded cylinder domain with its stated action, since raw second-norm approximation at fixed cutoff controls multiplication by the bounded mark followed by reflection. No uniform raw cost is required for approximating incoming states.

## 4. Consequences on the proposed trajectory

Use [MC214](match214.md)'s scalar $h_\beta$, same-law assumptions and normalization $g_m=h_\beta/\sqrt{C_\beta(2m)}$. The one input sought here, for a sequence of fixed positive $b$ decreasing to zero, is
$$
                 \limsup_{m\to\infty} J_{\lfloor bm\rfloor}(g_m)
                           <\infty \quad\text{for each such }b .   \tag{5}
$$
At every $b<1$ the liminf over $p$ is at least one by (1) at lag $2m$. A diverging shorter-lag ratio at any fixed fraction forces failure for all sufficiently small $b$. Under (5), (1) gives uniform bounds for every ordinary separated moment, hence [MC214 (1)](match214.md) including its one-mark ratio. This gives a nonzero subsequential ordered match with simple vacuum on the generated completion. Formula (4) also bounds each padded insertion of [DS214 (1)](dense214.md) on this completion. Use $b$ strictly below both pads and absorb the remaining translations by contractions, first on the lattice, then on fixed word Grams.

The return estimate on this generated span improves to $O_v(T^{-2})$ for **each fixed centered word**, even with coincident spatial coordinates. To see this, (1) also holds for distinct points when in each coordinate any two entries are either identical or at least $2d$ apart. In §2 take successive slices, first in time, then in each remaining direction within each repeated layer. The coordinate condition is inherited in the unused directions, so every stage of (2) applies, down to single marks. For a fixed ordered physical word round equal coordinates identically. In all four orientations the two copies at a sufficiently large fixed separation in [AX211b (1)](axes211b.md) then have that property for a common sufficiently small $b$. Choose the separating translation larger than twice the support radius by a fixed physical margin. Constants and mean subtractions are covered by shorter words. With the ergodicity and cone inputs apply [AZ212c (1)](shell212c.md) directly, then pass the time pairing to the match. No interpolation loss or uniformity in the configuration is used.

**Strictness.** The pressure is a sufficient test. Already in a two-state stationary chain let $\pi(1)=e^{-m}$ and $P=\rho I+(1-\rho)\mathbf1\pi$ with $\rho=e^{-1/m}$. For $g=m(1_{\{1\}}-e^{-m})$ every fixed product goes to zero in absolute expectation by raw Hölder. Yet at $d=\lfloor bm\rfloor$ the one-dimensional aligned even root tends at fixed $m$ to $\|P^d gP^d\|$, with $g$ acting by multiplication. Testing the centered unit eigenvector gives the lower $\rho^{2d}m(1-2e^{-m})$. Add an independent fair sign with the same persistence and normalize their sum at separation $2m$. All fixed product limits are then those of a nonzero massive sign and the diverging bound survives. This is a test of the pressure method, not a four-dimensional Wilson example.

**Decision and sources.** Test (5) at the same calibration as the physical loss. Preserve cancellations in the signed array through the full ordinary torus average. Taking absolute values of normalized marks can charge a diverging microscopic amplitude at every point. Even (5) would not identify the full interacting theory, show Euclidean rotations, or supply a positive physical edge.

The dissemination comparison is related to [Marek Biskup, §5.3, (5.42)–(5.46)](https://arxiv.org/pdf/math-ph/0610025), which reflects blocks on a periodic lattice and maximizes over constant runs. Our boundary step is for a possibly different Gibbs phase. For the matrix mechanism compare [Fumio Hiai, Robert König and Marco Tomamichel, pp. 1–2 and Lemma 3](https://arxiv.org/pdf/1609.01999). They lift an operator inequality through antisymmetric powers to log-majorization. Here the elementary product inequality suffices, with an independent rank cost at the boundary. Main code searches for Wilson tempered operator insertion and sparse product pressure returned no matches. The open-PR search included the broader existence work #10114. [Finite checks](line215.py) test algebraic ingredients and adverse controls. No independent or formal verification.
