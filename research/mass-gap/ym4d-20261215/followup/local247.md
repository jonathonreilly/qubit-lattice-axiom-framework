# LL247. What an arbitrary slow Wilson state can reveal on a sparse row

28 December 2026 UTC. Working argument, conditional on the ordinary mean estimate [DA33.1](divergence33.md) and the reflection and marked transfer inputs of [ST227 §1](tilt227.md) and [AC245](aggregate245.md). No phase selection, susceptibility saturation, small-overlap exclusion or empirical input.

## 1. A bound for raw units, including normalized rare events

Use isotropic pure SU(2) Wilson theory on the four-dimensional lattice with probability Haar and $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per elementary face. At finite periodic spatial side $s$ divisible by eight take stationary time first, with both spatial half weights and time links integrated. Write $P$ for the Markov transfer after division by the actual top eigenvalue $\lambda_0$ and conjugation by the positive Perron function. On spatial gauge invariants it is self-adjoint with spectrum in $[0,1]$. Write $\pi$ for the stationary law. Take
$$
 m\to\infty,\quad s/m\to\infty,\quad \beta\asymp\log m,\qquad
 B=\lfloor\beta^{1/29}\rfloor .
$$
This running is a hypothesis. For fixed $b>0$ put $\Pi=1_{[e^{-b/m},1]}(P)$ on the invariant space and $\Pi_*=\Pi-1\otimes1$. Let $\mathcal S$ be the gauge orbit of a deterministic set of spatial links on one row. For every centered $g\in L^2(\mathcal S)$,
$$
 \boxed{\quad \|\Pi_*g\|^2\le C_b D\|g\|^2,\qquad
 D=
 \begin{cases}
  n^9/B^4 & \text{any }n\ge1\text{ links at arbitrary separations},\\
  r^4/B^4 & \text{all links of a box of side }r\ge1 .
 \end{cases} \quad}                                                \tag{1}
$$
Use either applicable bound. Thus $\|P^w g\|^2/\|g\|^2\le C_bD+e^{-2bw/m}$ for every wait $w$ and nonzero $g$. For $D\to0$ every positive physical buffer kills the entire raw-unit class, by taking $b$ large **after** the cutoff limit. This covers vanishing event probabilities. It does not pay for normalizing again after a wait.

The mechanism is a uniform law under the **square of a slow signal**. Write $\mathsf H^2(\mu,\nu)=\int(\sqrt{d\mu}-\sqrt{d\nu})^2$. For any real invariant unit $f$ with $W(f)=\langle f,(1-P)f\rangle\le b/m$, the law of $\mathcal S$ under $f^2\pi$ is within $C_bD$ in squared Hellinger distance of a single reference law independent of $f$. In particular the same bound up to constants holds against its equilibrium law by using $f=1$ and the triangle inequality. Sections 2–5 prove this statement.

To see (1), take a real unit $f$ in the centered band. Write $h_0=E_\pi(f^2\mid\mathcal S)$ and $u=E_\pi(f\mid\mathcal S)$. Applying the statement to $(1\pm f)/\sqrt2$ and comparing their two densities $(1+h_0\pm2u)/2$ gives $\int u^2/(1+h_0)\,d\pi\le C_bD$ by rationalizing the square roots. On $h_0>4$, $u^2\le h_0\le4(\sqrt{h_0}-1)^2$, so the original comparison for $f$ gives $\int u^2\,d\pi\le C_bD$. Duality gives (1), with complex extension by real and imaginary parts. A centered event of mass $p$ divided by $\sqrt{p(1-p)}$ incurs no extra price. A normalized survivor in the band, however produced, is equally constrained.

## 2. A sharp upper in one cell even under the rare tilt

Put $F_c=\frac14\sum_{p\subset c}H_p$ over the 24 faces of a unit four-cube intersecting one time bond. Mark the bond by $e^{\theta F_c}$, obtaining $A_\theta$ with unchanged normalizers. For $0<\theta\le1/2$,
$$
 \log\|A_\theta\|\le -\tfrac92\log(1-\theta)+O(\theta\beta^{-0.55}). \tag{2}
$$
This kernel is symmetric by time reflection. Use the trace of its $N$th power with $N$ a growing multiple of eight at fixed cutoff. Each of $N$ cells is marked once on the same torus, with the product of the two half weights and divisor $\lambda_0^N$ around the circle. By ST227's cell reflection argument, the marked to unmarked trace ratio is at most
$$
 \left[Z_{s,N}((1-\theta)\beta)/Z_{s,N}(\beta)\right]^{1/s^3}.
$$
All cells occupied would mark each face with total coefficient $\theta$. The unmarked normalized trace has $N$th root tending to one. Integrate the ordinary mean of $\sum_p H_p$ per site against negative log coupling from $\beta$ down to $(1-\theta)\beta$. DA33.1 gives $6(3/4+O(\beta^{-0.55}))$ throughout, absorbing its fixed log powers, since the periods eventually exceed its required lengths. This proves (2) without differentiating a pressure error. Compare [EQ227 §2](equilibrium227.md), which uses a different uniform difference and a different selected measure.

Let $a=|f|$. Then $W(a)\le W(f)$ by the positive kernel. For endpoints $X,Y$,
$$
 1-W(a)+\theta E[a(X)a(Y) F_c]\le\|A_\theta\|.
$$
Changing the product to $a(X)^2$ costs at most $12\beta W(f)$ in the mean of $F_c$ by symmetry. At $\theta=\beta^{-1/2}$ this proves $E[f(X)^2 F_c]\le 9/2+O_b(\beta^{-1/2})$. At $\theta=1/2$ the same reasoning on $\{F_c>v\}$ bounds tilted probability by $C e^{-v/2}+W(f)$. Shifting the tilt to a row $j$ steps away costs at most $2\sqrt{2jW(f)}$ in first norm of the density by Cauchy and spectral calculus. Hence under the common tilt $f(X_{-4B})^2$, for all cells within $3B$ of row zero in time,
$$
 E_f F_c\le9/2+O_b(B^{-4}),\qquad
 \Pr_f(H_p>L\log\beta)\le C_b\beta^{-30}\quad(p\subset c) .        \tag{3}
$$
Take $L$ sufficiently large. The errors $O(\beta\sqrt{BW(f)})$ are smaller than any fixed negative power of $\beta$. The same density shift returns us to the original row at the end, since squared Hellinger distance is bounded by first norm.

## 3. A conditional Gaussian comparison inside a box

Take outer four-boxes of integer side lengths between $B$ and $2B$, with the tilt outside, centered in time at zero up to integer rounding. Their interiors are disjoint on a grid. Condition on the exterior including all links lying in boundary faces. In a box the variable links are those with at least one interior endpoint. Any edge with both endpoints on the boundary is tangential here. No plaquette uses variables from two boxes. Conditional independence and the ordinary Wilson specification hold because the tilt is exterior. This uses the full link law before integrating the time links locally.

Fix a spanning tree on the boundary of depth $O(B)$, for example by breadth first search. In the interior use a tree of depth $O(B)$ with a single edge attaching it to the boundary. The interior tree may contain any prescribed forest of at most $B$ spatial links strictly inside. Contract its components, use breadth first search in the connected quotient and expand. A path crosses each contracted component at most once and adds at most $B$ edges. For a whole central box use a coordinate-ordered tree in that box instead, contracting the whole subtree, whose diameter is $O(B)$. The trees are deterministic. Boundary fixing is a change of frame determined by the exterior. The usual tree gauge sets the remaining tree links to identity. At fixed tree variables the other variable links undergo only left and right translations, preserving independent Haar in the reference integral. Tree variables disappear from the action. On the prescribed forest, non-tree readings up to conjugation at the component roots recover the orbit.

With $\lambda=\sqrt\beta$, use the positive-real chart $U=(\sqrt{1-|z|^2/\beta},z/\lambda)$ on non-tree edges, zero coordinates on the tree. Include the fixed boundary coordinates. Let
$$
 M=C_0B^2\sqrt{\log\beta}.
$$
With probability at least $1-O_b(\beta^{-24})$ per box, all coordinates exist and have each scalar component in $[-M,M]$. Indeed (3) controls all faces. Each framed edge is the holonomy of a loop of length $O(B)$ filled by $O(B^2)$ squares with multiplicity. Commute the steps into coordinate order by adjacent swaps of perpendicular steps and cancel inverse steps on each axis. All swaps stay inside the coordinate ranges of the loop. The chord bound adds under multiplication and is unchanged by conjugation. The same argument for linear curls represents each non-tree coordinate by a face functional of coefficient first norm at most $CB^2$.

For boundary data in that chart and range, on the **enlarged** chart of scalar size $10M$ on free coordinates, the conditional density before normalization agrees up to a constant and a factor $e^{\pm\delta}$ with
$$
 \exp(-\tfrac12\|d z\|^2)\, dz_{\rm free},\qquad
 \delta=C B^{10}(\log\beta)^{3/2}/\sqrt\beta=o(B^{-4}).             \tag{4}
$$
Here $d$ is the signed lattice curl on all box faces, in three colors. Each quaternion product differs from $(1,(dz)_p/\lambda)$ by $O(M^2/\beta)$. Using the squared chord, the error in each face action is $O(M^3/\lambda)$. The Haar log Jacobian apart from a constant is $O(M^2/\beta)$ per edge. There are $O(B^4)$ terms. Boundary-only terms are constant and may be included.

The Gaussian in (4) on the whole real coordinate space is proper by the linear loop bound. Its curl is $h+\xi$, with $h$ the minimizing curl and $\xi$ centered of covariance $P_D$ in each independent color, the orthogonal projection onto curls of edge variations zero on the boundary. Indeed subtracting a gradient zero on the boundary sets all interior tree variations to zero without changing their curls, including at the attachment. Orthogonal splitting of the quadratic exponent gives the assertion. In particular each free scalar coordinate has standard deviation $\sigma_i\le CB^2$.

Here is the normalization check needed for arbitrary exterior data. Call the exterior good if the boundary is in the small chart and the true conditional probability of the small chart is at least half. The bad mass and the average missing small-chart probability are $O_b(\beta^{-24})$. On a good exterior the free Gaussian mean $\mu$ satisfies $|\mu_i|\le3M$ for all $i$. Otherwise with covariance $K$ translate the entire small chart in free coordinates by
$$
 \operatorname{sgn}(\mu_i)\,u K e_i/\sigma_i,\qquad u=C_1\sqrt{\log\beta}.
$$
Every coordinate moves by at most $u\sigma_j\le M$ with $C_0$ sufficiently large. The Gaussian log density increases by at least $2uM/\sigma_i-u^2/2$, more than $30\log\beta$ for suitable constants. Both regions are in the enlarged chart and translation preserves volume. Equation (4) contradicts the half-mass condition. Thus the Gaussian misses the enlarged chart with probability at most $\beta^{-24}$ by coordinate tails. Conditional on the enlarged chart, the two laws have density ratio in $[e^{-2\delta},e^{2\delta}]$. This does not assert uniformity over bad pins.

## 4. Recover the four powers lost by averaging at a boundary

On the infinite lattice let $P_\infty$ project scalar faces onto the closure of compact curls. Its diagonal is $1/2$, by the rank-three image of exterior multiplication by the nonzero Fourier difference vector on six faces and axis symmetry. Extend $P_D$ by zero. At any face $p$ at distance at least $l\ge10$ from the box boundary,
$$
 0\le (P_\infty-P_D)_{pp}\le C l^{-4},\qquad
 E_f[1_{\rm good}|h_p|^2]\le C_b l^{-4}.                           \tag{5}
$$
A boundary-to-volume estimate alone would be much weaker. The difference is a projection. Its image is closed under the exterior differential in the sense that the next differential vanishes, and co-closed in the interior by orthogonality to compact curls there. Thus each component is lattice harmonic in the interior. Indeed on alternating cochains the sum of the two differential-adjoint products is the scalar Laplacian, by commuting the differences on different axes and anticommuting contraction and exterior multiplication.

For a harmonic scalar reading on a cube of radius $l$ the center evaluation has norm $O(l^{-2})$ in counting second norm. To see this, use lazy nearest-neighbor walk stopped on exit from radius $R$, for $\lfloor cR^2\rfloor$ steps. The exit probability is at most $1/16$ for small absolute $c$, by the stopped squared displacement, and the unrestricted kernel has second norm $O(R^{-2})$ by integrating $(1/2+\sum_i\cos k_i/8)^{2\lfloor cR^2\rfloor}$ on the Fourier torus and bounding by a Gaussian. The stopped mean formula costs $C R^{-2}\|u\|_2$ plus $1/16$ times the supremum up to that exit. Iterate on all possible exit points with successive radii $\lfloor l/4\rfloor,\lfloor l/8\rfloor,\ldots$ until bounded radius. The geometric sum and last supremum cost $O(l^{-2})\|u\|_2$. Apply to the projection image and square, shrinking $l$ by a fixed factor for the stencil. This gives the first assertion.

For the second, on a cell $c$ containing $p$ the Gaussian expected quadratic cell action equals
$$
 \tfrac18\sum_{q\subset c}(|h_q|^2+3(P_D)_{qq})
       \ \ge\ 9/2-C l^{-4}+|h_p|^2/8 .
$$
On good exteriors let $q_0$ be the true conditional mass of the enlarged chart, at least $1/2$. For a lower bound on the true expected cell action keep just that chart. By (4) this costs a factor $q_0 e^{-2\delta}$ on the Gaussian expression and an additive $O(\delta+\beta^{-8})$ for Taylor error and missing Gaussian tail. For the latter each mean component is $O(M)$ there and each Gaussian curl variance at most one, so Cauchy with the fourth moment suffices. Now $E_f[1_{\rm good}q_0]\ge1-O_b(\beta^{-24})$. Compare with (3), using $q_0\ge1/2$ on the nonnegative $|h_p|^2$ term. This proves (5) without assuming equality of the means of the six orientations in the tilted law.

## 5. A common reference and its price

In each box keep the coordinates of the measured edges off their component trees. They are linear functionals $L$ of the *linear* curl by the loop fillings above. Send real coordinates to the positive-real quaternion chart when possible, using identity on overflow, then to the observed orbit. Use this same measurable map for all Gaussian comparisons. The comparison prior to this map is to independent centered normals of covariance $\Sigma=L P_D L^t$ in the respective boxes, with color identities understood. It keeps the actual grid, which can be chosen without knowing $f$. We have $\Sigma\ge cI$ because arbitrary prescribed non-tree coordinates can be extended by zeros on all other edges, at curl squared norm at most $C$ times their squared norm. More precisely
$$
 y^t\Sigma^{-1}y=\min\{\|v\|^2:v\in\operatorname{ran}P_D,\ Lv=y\}.
$$
This is the orthogonal least norm formula.

On a good exterior the true observed law costs at most $C(1-q_0+\beta^{-24}+\delta^2)$ in squared Hellinger distance to the image of the shifted normal, by (4) and first restricting both laws to the enlarged chart. The shift costs at most $(Lh)^t\Sigma^{-1}(Lh)/4$ by direct Gaussian integration. Squared Hellinger decreases on taking images and mixtures with common mixing measure by Cauchy. On products it is subadditive by multiplication of affinities. Hence after using the triangle inequality on each box we may sum these costs and twice the bad probabilities, then average over the **same** exterior.

* For $n$ arbitrary links assume $n\le B^{4/9}$, the other case being trivial. Partition each spatial circle into intervals of length between $B$ and $2B$, then shift. By a union bound there is a shift keeping every selected endpoint at distance at least $l=\lfloor B/(100n)\rfloor$ from all cuts. Use only occupied boxes and any spanning forest of the observed graph. Each fundamental loop has length at most $n+1$ and its filling has first norm $O(n^2)$, staying at depth $l$. By (5), each mean coordinate costs $O_b(n^4/l^4)$ in second moment on good exteriors. The inverse covariance bound and summation over all coordinates cost $O_b(n^5/l^4)=O_b(n^9/B^4)$.
* For a central box of side $r$ assume $r\le B/100$. Work inside a concentric four-box of side $O(r)$ with a margin $r$. A primitive $A$ of $h$ there has each component a sum of $O(r)$ signed face components, by coordinate-ordered tree gauge on the linear potential giving $h$. Indeed append a single edge and sort it past the later axes to get the new path. On the central spatial box the primitive therefore has the required periods even if this larger tree differs from the prescribed tree. Multiply $A$ by an edge cutoff one on the central box, zero near the outer boundary of this smaller four-box, changing by at most $C/r$ between incident edges. Extend by zero, enlarging the margin by a fixed amount for small $r$. The curl $v$ agrees with $h$ on the observed loop fillings. Its cost is bounded by $C\sum (|h_p|^2+r^{-2}|A_e|^2)$ with the sums over the smaller four-box, by subtracting one common cutoff on each face. By (5) at depth comparable to $B$, the expected cost on good exteriors is $O_b(r^4/B^4)$. Use the least norm formula.

This proves the asserted Hellinger bound including the shift back to row zero. No independence between exteriors has been used.

## 6. Falsification, sources and next test

A slow direction can still be spread across many sites. In an auxiliary model with $N\ge m^3$ independent standard normal row coordinates, take $m$ orthonormal columns $U$ of a normalized Hadamard matrix of size $N$ a power of two, and $Z=U^t X$. Give $Z_j$ stationary Gaussian transitions of correlation $e^{-g_j/m}$, refreshing the orthogonal complement. Take $g_j=1$ or $g_j=1/j$. For any centered band unit, only $Z$ is read. In fact for any centered function of $Z$, its squared projection onto any $k$ observed coordinates is at most $km/N$ times its squared norm. Diagonalize the Gaussian cross covariance by singular vectors. Conditional expectation multiplies normalized Hermite products by products of the singular values, by the Gaussian exponential generating function. The largest nonconstant multiplier is at most the Frobenius norm of the $k$ selected rows of $U$. This passes (1) in both cases. Yet the second choice has energies accumulating at zero on the countable product, a simple vacuum by the finite Hermite basis, and squared returns $\sum_j4^{-j}e^{-2u/j}$ for the vector with coefficients $2^{-j}$. Retention over any fixed additional interval tends to one after long waits since every fixed initial segment becomes negligible. Taking $g_1=0$ even allows an extra invariant. These are tests of the inference, without Wilson locality.

**Decision.** Unlike [SM241](match241.md), (1) controls positive physical bands and finite-volume hidden directions at arbitrary separations. Unlike [HC197](hidden197.md) it concerns raw units at logarithmic running on a shrinking physical region. Compare [SH40](shield40.md) on equilibrium shields. Retire individual rare events on these supports as candidates for normalized slow vectors. The counterexample directs effort to accumulation over many regions. Next estimate the fraction of a true slowest unit captured by the joint algebra of separated boxes after a fixed physical smoothing, with an upper on the conditioning cost when their complement is revealed. A sum of bounds on each marginal cannot control that algebra. The uniform physical loss after all waits, [GA30.5](activation30.md#limits-and-discrimination), interacting matching, uniqueness in an unselected total limit and the general group problem stay open.

**Replication.** The common label here is the exterior. With $j$ independent interior draws given that label, affinity for that conditional comparison is raised to power $j$ before averaging. For a conditional event probability $p$ the joint success chance is $E p^j$, which can equal $E p$ even for arbitrarily small mean. Independent outer experiments give $(E p)^j$. At mean $u>0$, $\lceil1/(u\epsilon^2\eta)\rceil$ independent indicator trials suffice by Chebyshev for relative error $\epsilon$ and failure probability $\eta$. Each fresh stationary segment of $d$ steps uses both Perron ends and divisor $\lambda_0^d$. The tilt requires exact sampling or separately costed importance weights. No uniform sample cost for rare inputs follows.

Reused the [OpenAI record](reading-openai.md) and read [originals](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) in Euclidean build/intro.tex 55–94 on the shared bit and independent wires, and the following build/main.tex passages. Arithmetic 450–489 selects a low-error identity block before the minor comparison. Adelic 404–453 pays the total expected local gaps by subtraction from height. Simultaneous 925–977 prices both off-diagonal choices at the common midpoint. Dedekind 5837–5903 subtracts dummy pressures and counts powers surviving a private row. The actual transfer here keeps one grid and one exterior for both signs in §1, subtracts the common fluctuation cost in §4 and pays the conditional losses together in §5. There is no divisibility or global height hypothesis available for these likelihoods.

Separately read [Levent Alpöge's outline](https://alpo.ge/remark.pdf), pp. 1 and 4 items 8–10, 12, 14–16, on iterated theta lifts, multiplicity, divisibility cost, a common Bessel period and character averaging. No multiplicity gain from repeating the common exterior survives the event test above. For the December Alpöge–Anonymous–Claude work see the [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and [saved reading](reading-alpoge.md). Read the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M29208 20–62 on shares and bounds, M71675 45–90 on independence, residues and distance, M56340 20–54 on the square-scale bound, M62381 60–100 on rounding, M98999 70–112 on retaining nonnegative terms before displacement, M13249 16–51 on the conditional assembly. The nonnegative remainder in §4 uses this order of comparison. No archive equivalence, Lean replay or number-theoretic claim is imported.

At main de138ed5e845d9bce916d6c91d4e20b413fc55f6 the targeted searches included Wilson Maxwell rare, Wilson compact curl and Wilson gauge box. The open [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) description concerns a different conditional chart problem. Compare the free energy reference of EQ227. [Finite checks](local247.py) cover the signed density comparison, conditioning, harmonic suppression and hidden directions. Same-family working material without independent or formal verification.
