# CR101. A collective sign with finite local couplings

20 December 2026 UTC. Same-family adversarial reading of [ES100 §§4–5](entropy100.md), [CP100 §§6–7](period100.md), [GA30](activation30.md) and [the handoff](sources100.md), from 843ec5851. Author argument pending independent review. No framework premises. **Both examples below are Ising systems.** They do not obey the SU(2) Wilson plaquette law.

The issue is whether locality, positivity, the Gaussian sum reading and the Markov circle alone permit the shared redraw in ES100 (6) to control an independent posterior redraw. Even a translation-invariant, isotropic, nearest-neighbor ferromagnet in four dimensions defeats a constant comparison on all finite sizes. It can also have **exactly one** nonvacuum level tending to zero energy and bounded log heat at a logarithmic period. A second, spatially inhomogeneous example tests the space-first order and the size of any error allowance. The comparison with an unspecified $o(V)$ error in that order survives these tests.

## 1. Two actual redraws

Use an even period $B=2d\ge 6$, a spatial graph with $N$ vertices, counting measure on the spin rows $x\in\{-1,1\}^N$ and $F(x)=\sum_{ij\text{ spatial edge}}x_ix_j$. Set
$$
 T(x,y)=\exp\{\beta(F(x)+F(y))/2+\beta x\cdot y\},\qquad
 R=T/\|T\|,\quad h_b=\log\operatorname{Tr} R^b .
$$
All weights are finite and strictly positive. The tensor product of the two-by-two temporal matrices is positive definite. The spatial half weights preserve this. Take $\beta\ge8$ fixed. For $g\sim\gamma_\beta=N(0,\beta I)$ use
$$
 L_g(x)=\exp\{\beta F(x)/2+g\cdot x-\beta N/2\}.
$$
Then $LL^*=T$. With $P=L^*L/\|T\|$, the seam labels $Y_i$ have circle density $e^{-h_B}\prod_i P(Y_i,Y_{i+1})$ against the independent $\gamma_\beta$ references. Indeed the label conditional on the two spin rows has Gaussian mean $\beta(x+y)$ and covariance $\beta I$, independently between seams given the rows. Use $G=Y_0$, $Z=Y_d$, $A=x_0+x_1$ and $U_w=wA+W_w$, with the same Brownian motion through $G=U_\beta$. Set $m_w(z)=E[A\mid U_w,Z=z]-E[A\mid U_w]$. Write $J(u)$ for the integral on $u\le w\le\beta$ of $E|m_w(Z)-m_w(Z')|^2$ with $Z'$ independently drawn given $U_w$. Write $K(u)$ for that integral when $Z'$ is drawn given the two surrounding labels $Y_{d\pm1}$, independently of the original variables given those labels.

For $0\le u<\beta$, $2\le l<d$ integer,
$$
 \boxed{\begin{aligned}
 J(u)&=4d(u)\ \ge\ 4(1-u/\beta)e^{-4Nu}h_B,\\
 K(u)&\le 8(h_l-h_B)/(d-l),\qquad d(u)=\mathsf I(G;Z\mid U_u).
 \end{aligned}}                                                       \tag{1}
$$
Here the second line is ES100 (6), with strip half-width one. Its hypotheses are exactly the Markov circle above, the norm-one positive kernel with the same positive eigenvalues as $R$, and the independent future Brownian increments given the rows and other labels. In particular the starting bridge is a bridge given $G$ even after specifying all the other labels. Both conditional draws in (1) use the **same** $U_w$ as the original prediction. Replacing that observation by a new one would invalidate the identity.

For the lower, the square root of the joint law of $G,Z$ is $P^d/e^{h_B/2}$. Testing against the product of the marginal square roots and applying log Jensen gives $d(0)\ge h_B$. By the Gaussian information derivative in ES100 §2, $-2d'(w)=E|m_w(Z)|^2$. This gives the first equality by conditional variance. To see the cost of an earlier reading, put $b=\beta-w$. Given $U_w$, the conditional law of $G$ is that of $U_w+bA$ plus independent noise of covariance $b I$. Under every exponential tilt the centered covariance of $G$ is at most $(b+4Nb^2)I$ because $|A|\le2\sqrt N$. The difference of the means with and without $Z$ is $b m_w(Z)$. Testing relative entropy by the linear statistic with coefficient $m_w(Z)/(1+4Nb)$ gives $d(w)\ge -d'(w)/(1/b+4N)$ as in CP100 (11). Integration gives (1). For independent components these statements apply **before** summation with the size $N$ of each component in the exponent.

## 2. A uniform estimate of the entire heat

Use either the three-dimensional spatial torus of side $s\ge 8$, $N=s^3$, or the open path of $N$ vertices. All present bonds, temporal and spatial, have the same coupling $\beta$. For any integer period $b\ge6$,
$$
 \boxed{\quad |h_b-\log 2|\le C N b\big(e^{-2b}+e^{-10N}\big).\quad}   \tag{2}
$$
The second term matters. At fixed $N$ the right side eventually becomes large and $h_b\to0$. We prove (2) including the normalization at infinite time.

### Flat edge sets and twists

Let $E$ be the edges of the graph times the time circle, $|E|\le4Nb$, and $z=e^{-2\beta}$. Call an edge set flat when every elementary square meets it evenly. Its parities on the coordinate circles are independent of their transverse locations by summing squares. On the path only the time circle occurs. Zero parities are equivalent to being a spin disagreement set. Indeed lift to the product of lines and intervals, integrate the parity along paths from one vertex, and commute steps using squares and erase backtracks. The parities are exactly the obstruction to descending. There are two choices of the initial spin. Write $\Xi$ for the sum of $z^{|D|}$ over flat $D$, and $\Xi_0$ for its zero-parity part. Thus
$$
             \operatorname{Tr}T^b=2e^{\beta|E|}\Xi_0 .               \tag{3}
$$
Each parity sector is similarly obtained with a twist, by reversing couplings on the wrap edges in each chosen direction. Its partition sum is bounded above by the untwisted one. Expand each bond as $\cosh\beta\,(1\pm x_ix_j\tanh\beta)$ and sum spins. The even-degree subgraphs survive, with all signs positive in the untwisted sum. Therefore $1\le\Xi/\Xi_0\le16$ for **all** $b$.

Join two edges if they share a square. The degree is at most 18. Each connected component of a flat set is itself flat. Any component with a nonzero parity has size at least $m=\min(N,bs^2)$ on the torus or $m=N$ on the path, since every parallel coordinate circle has to be hit. The number of connected sets of size $k$ through a given edge is at most $18^{2(k-1)}$ by traversing a spanning tree out and back. Under the positive $\Xi$ law the probability of a specified component of size $k$ is at most $z^k$ by deleting it. Consequently
$$
 1-\Xi_0/\Xi\le 4Nb\sum_{k\ge m}(324z)^k\le C Nb e^{-10m} .           \tag{4}
$$
Here $324e^{-16}<e^{-10}$. The same upper, up to a constant, holds for $\log(\Xi/\Xi_0)$ by the bound 16. This argument uses the sum over all twists when deleting a component. Deletion in the zero-parity gas alone would be unjustified.

### The part linear in time

For arbitrary $\Lambda\subset E$ use $\Xi_\Lambda$ summing over flat sets supported in $\Lambda$, with flatness still imposed on all squares. In the complex disk $|z|\le r=10^{-4}$ every deletion ratio $\Xi_\Lambda/\Xi_{\Lambda\setminus\{e\}}$ differs from one by at most $1/20$. Induct on the size of $\Lambda$. The difference is the sum over connected flat $D\ni e$ in $\Lambda$ of
$$
          z^{|D|}\Xi_{\Lambda\setminus N[D]}/\Xi_{\Lambda\setminus\{e\}},
$$
where $N[D]$ includes the component and its neighbors. At most $19|D|$ inverse deletion ratios on smaller sets appear. The absolute sum is at most
$$
 \sum_{k\ge1}324^{k-1}\big[r(20/19)^{19}\big]^k <1/20.
$$
This proves the induction from $\Xi_\varnothing=1$, including nonvanishing. Adding the logs of the ratios in a deletion order gives the branch at zero with $|\log\Xi|\le |E|$ on the disk.

The coefficients of $b^{-1}\log\Xi$ of degrees $k<b/3$ are independent of $b$ at fixed spatial graph. For detail, give every edge its own variable. A monomial of the logarithm with disconnected support vanishes, since restricting to that support factors the partition function on its connected components. In degree $k$ a connected support has at most $k$ edges. Root the monomial at each of its distinct edges with weight the reciprocal of the support size and sum the contributions of roots based in one time slice. This gives the coefficient divided by $b$. Such a rooted support and all squares testing it lift without identification of distinct support edges or extra incidences to the infinite time cylinder for $k<b/3$, $b\ge6$. Indeed times of edge bases change by at most one per adjacency. With the root at zero, the support lies in $[-k+1,k-1]$, and all incident squares use times in $[-k,k]$. The reverse projection has the same property. The coefficient depends only on flat subsets of that support, which are preserved. Spatial wraps are untouched.

Cauchy's coefficient bound is $4N r^{-k}$ for the log divided by $b$. Hence for $z=e^{-2\beta}$ the limit $p_N=\lim_{b\to\infty} b^{-1}\log\Xi$ exists and
$$
           |\log\Xi-b p_N|\le C N b (z/r)^{b/3}\le C N b e^{-2b}.
$$
By (3) and the bounded twist ratio at arbitrary times, $\log\|T\|=\beta |E|/b+p_N$ since $|E|/b$ is constant. Subtracting this normalization in (3) and using (4) proves (2), as $m\ge\min(N,b)$. In particular the proof never takes $b\to\infty$ in a small-winding approximation at fixed $N$.

## 3. The isotropic four-dimensional example

Take even $s\to\infty$, $V=N=s^3$. At $B=N$ and $l=\lfloor B/4\rfloor$, (1)–(2) yield
$$
        K(u)\le C V e^{-B/2},\qquad J(u)\ge c e^{-4uV}
                  \qquad(0\le u<1/8).
$$
Thus $K(u)/J(u)\to0$ at every such fixed precision. For an even $B\sim C_*\log s$ with $C_*>6$ and $u=e^{-\alpha B}$, $\alpha C_*>3$, we have $K(u)\to0$, $J(u)\ge4\log2-o(1)$ and $h_B\to\log 2$. These are cutoff spin units. The logarithmic aspect is a test of the heat criterion alone.

The entire nonvacuum heat at these long scales is consistent with one very slow level. In fact put $b=N$ and list the eigenvalues of $R$ in descending order $1>r_1\ge r_2\ge\cdots$, with simplicity at the top by strict positivity. Write $D_b=e^{h_b}-1$. By (2), $D_b,D_{2b}=1+O(N^2 e^{-2N})$, so
$$
        r_1^b\ge D_{2b}/D_b\ge1-CN^2 e^{-2N},\qquad
        r_2^b\le D_b-r_1^b\le CN^2 e^{-2N}.
$$
Thus $-\log r_1\le C N e^{-2N}$ and $-\log r_2\ge2-o(1)$. The first excited eigenvector is odd under global spin flip. Indeed the time twist inserts the flip in the trace and its normalized trace is $O(N^2 e^{-10N})$ by (3)–(4) at $b=N$. The positive top vector is even. An even first excited vector could not cancel that top contribution. For any normalized vector on the first excited line, the normalized return at increment $j$ after **any** initial wait is $r_1^j$. Charging only the log heat per site misses that line. This supplies no contradiction to [GA30](activation30.md), which retains separate matching, density and vacuum hypotheses.

## 4. Testing the space-first order

There is also a single fixed nearest-neighbor interaction pattern on growing boxes, with absent bonds allowed, giving for $0<u\le1$ fixed
$$
 \liminf_{s\to\infty} J(u)/V\ \ge\ c_\beta B^{-4u/5}(\log B)^{-3},
 \qquad \limsup_{s\to\infty} K(u)/V=o(1/B)                           \tag{5}
$$
for large even $B$, where the little-oh is as $B\to\infty$. This example sacrifices spatial homogeneity and isotropy. Every spin configuration has strictly positive weight with bounded local interaction terms.

Partition each line in one spatial direction into consecutive open paths with the same fixed sequence of lengths $n\ge2$, with frequencies $p_n=c_0 n^{-3}$ by number of paths and mean length $\mu=\sum n p_n$. Such a deterministic sequence exists by the strong law applied to the lengths and each indicator in an iid sequence. Fix one such realization permanently. Restrict to the first $s$ sites, truncating the final path. Use $s^2$ copies of this line and couple every site to itself in the next time row. Put no spatial couplings between paths or lines. In spatial volume $V=s^3$ there are $p_n/\mu$ full paths of length $n$ per site in the limit. The fractional volume in lengths above any cutoff tends to the corresponding size-weighted tail by subtraction from one.

All log heats and redraw costs add over the independent strips. At fixed $B$ the log heat of an $n$-strip lies in $[0,n\log2]$. At each fixed $n$ it tends to zero as $B\to\infty$ by strict positivity. It follows by the summable size-weighted tail that the volume-first heat density tends to zero. Using $l=\lfloor B/4\rfloor$ in (1) proves the upper in (5). For the lower use only $n=\lceil(\log B)/5\rceil$. Its heat tends to $\log2$ by (2) since $nB e^{-10n}\to0$. Equation (1) on that component and the path frequency give (5). In fact summing the log heat lower over $n$ from this length to twice it gives a heat density at least $c/(\log B)^2$. The independent cost per site also tends to zero by $J(u)\le4(h_B+2h_{B/2})$ from ES100 (1), or by conditioning on the finite spin sums on each strip.

In particular a constant comparison fails in this spatial-first test with additive error density $o(B^{-4u/5}(\log B)^{-3})$. No fixed positive power of $B^{-1}$ for such errors works simultaneously at arbitrarily small fixed $u$, even with constants depending on $u$. An unspecified vanishing density error could pay the entire independent cost. Neither this obstruction nor the isotropic one answers the vanishing-density question for Wilson. Estimates using the actual gauge action, a specified sector or a separate bound on collective low-energy modes remain distinct possibilities.

## Search and checks

The starting handoff and companion part, ES100 §§1–5, CP100 §§6–7 and GA30 supplied the interfaces. Searches of the working handoff for Ising and Peierls, of the default branch for Ising with conditional redraw, and of open PRs for Ising with Peierls found no matching comparison in the results. Literature searches included the periodic Ising transfer spectrum, low-temperature torus contours, entropy density and polymer deletion estimates. The low-temperature counting uses Rudolf Peierls' contour idea, compare [Ron Peled's lecture on torus contours](https://www.math.tau.ac.il/~peledron/Teaching/Selected%20Topics%20in%20Probability/Lectures/Lecture%2012.pdf#page=2). For connected coefficients compare [Roman Kotecký and David Preiss, §§1–2](https://www.math.ucla.edu/~biskup/290k.1.24w/PDFs/Kotecky-Preiss.pdf). The elementary ratio induction is of Dobrushin type. The finite estimates above are proved directly. No external phase or entropy-density assertion is assumed and no novelty claim is made.

[Exact controls](critic101.py) and [output](CRITIC101.txt) test the twist normalization, finite-time trace, coefficient stabilization and gas constants. They cannot validate the limits. Same-family working argument only.
