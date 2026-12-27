# EQ227. The action scale on thin walls under a selected Wilson loss

27 December 2026 UTC. Working proof for the ordinary isotropic four-dimensional SU(2) model of [ED227](exterior227.md), normalized Haar and $H_p=\beta(1-\operatorname{Tr}U_p/2)$. Take $\beta\to\infty$. The small physical spectrum is unrestricted. This estimate places a two-sided constraint on the **actual unscaled action** in the pin problem. Order-one chord discrepancies in ED227 correspond to action of order $\beta$.

## 1. Statement

For each unit four-cube $c$ put $F_c=\tfrac14\sum_{p\subset c}H_p$ on its 24 faces. Use the probability of ED227 (1) for **any** direction $f$ with $0< D(f)$ and $\|Hf\|^2\le D(f)$, all periods $\ge16R+8$, with
$$
 R\ \ge\ \exp(C_0\beta^{10}),\qquad k=\lceil\beta^{1/10}\rceil,\qquad
 \epsilon=\beta^{-1/100}.
$$
Take any deterministic pattern of $k$ distinct cells in a cube of side $3k$, placed at any fixed offset from the random center $z$. With $X$ the mean of $F_c$ over the pattern,
$$
               \Pr_*(|X-9/2|>\epsilon)\le C\beta^{-1.6},
      \qquad   E_*|X-9/2|\le C\epsilon .                             \tag{1}
$$
The expectation bound holds also for **any deterministic list** of such patterns averaged with arbitrary probability weights, even for the mean of their absolute deviations. No independence between the patterns is assumed. They can form a thin strip of cubes just outside the wall of a conditional box, provided all links of those cells are exterior for a pin test. In particular the fraction of the listed strips with an erroneous mean may be tested on the pin. Rejecting when this fraction exceeds $\epsilon$ costs $o(1)$ of the selected loss, by the first bound. A fixed finite menu works. The same upper on rejected mass holds in [EW227 §3](localization227.md) for the deep subprobability and offsets within its tile margins.

The very large size is intentional. This exploits taking volume large **at each cutoff**. It gives no comparable control for sides proportional to inverse spacing or even polynomial in that parameter at logarithmic running.

## 2. A uniform coupling comparison on an auxiliary torus

For an ordinary four-torus of side $L$ a multiple of $8b$, $b=\lfloor\beta^{1/40}\rfloor$, write $p_L(u)=L^{-4}\log Z_L(u)$ at coupling $u$. For $1/2\le a\le2$,
$$
 p_L(a\beta)-p_L(\beta)
      =-\tfrac92\log a+O(\beta^{-1/40}\log\beta).                    \tag{2}
$$
Compare Sourav Chatterjee, [The leading term of the Yang–Mills free energy](https://arxiv.org/pdf/1602.01222), Theorem 2.3 and Lemma 13.1, especially (13.1) on tree-fixed curls. The theorem there concerns $U(N)$. Here is a direct SU(2) proof for the difference needed here. No limiting Maxwell determinant is required.

Partition the vertices into disjoint side-$b$ cubes. In each cube use the paths from the lower corner that add coordinates in order. They form a tree. Fix all those tree links to identity, preserving the independent Haar factors on the others, including links between cubes. Indeed integrate the original tree variables last, using their vertex transports on every other link as changes of variables at fixed tree variables. The transformed integrand only sees the fixed trees. Each cube has
$$
                    D_b=3[4(b-1)b^3-b^4+1]
$$
real coordinates $A$ on its remaining internal links in quaternion exponential coordinates near identity. Write $Q(A)=\sum_p|(dA)_p|^2$ on internal faces, tree values zero. The norm of each link coordinate is bounded by $C b^2\max_p|(dA)_p|$. The analogous bound holds for group chords from identity in terms of plaquette chords. Indeed append a positive edge to its base path and sort the added step into its place by adjacent swaps. Each swap costs one plaquette, with conjugations preserving chord distance. The sorted path and base path have trivial transport. In particular $Q(A)\ge c b^{-8}\|A\|^2$.

Write $r=\beta^{-1/2+2/25}$. On the region of internal face chords at most $r$, the coordinates are at most $C b^2 r$. For $u=\beta$ or $a\beta$ the internal weight times Haar densities differs from
$$
                 j_0^{D_b/3} e^{-u Q(A)/2}\,dA
$$
by a multiplicative factor between $\exp(\pm C b^4\beta^{-0.11})$. Here $j_0$ is the one-link Haar density at zero. Indeed the squared face chord differs from the squared linear curl by $O((b^2 r)^3)$ by the Taylor expansion of the four exponentials. The log Haar correction is $O((b^2 r)^2)$ per link. Also $u(b^2r)^3=O(\beta^{-0.11})$. The complementary group integral is at most $\exp(-c\beta^{4/25})$ per bad cube **when integrating that cube alone**, negligible compared with the Gaussian integral, which is at least $\exp(-C b^4\log\beta)$ by a small coordinate box. Thus deleting inter-cube faces gives the full Gaussian upper per block up to the stated error.

For a lower restrict links between cubes to chords at most $\beta^{-1/2}$. Their log cost is $O(b^3\log\beta)$ per cube. Each seam face costs at most a constant plus $C u$ times the sum of squared internal coordinates on it. Thus add to $Q$ a fixed multiple of the squared norm on internal links incident to seams. Its rank cost is $O(b^3)$ and the determinant ratio is at most $(1+C b^8)^{C b^3}$ by the lower bound on $Q$. In this augmented Gaussian keep only $\max_p |(dA)_p|\le r/2$. Each curl component has variance at most $1/u$ by the quadratic form, giving discarded fraction at most $C b^4 e^{-c\beta^{4/25}}$. The retained set lies in the required group chart and has face chords at most $r$, since $O((b^2 r)^2)=o(r)$. This proves the matching lower with log error per site $O(\beta^{-0.11}+b^{-1}\log\beta)$. Taking the difference cancels all Gaussian constants except $-(D_b/2b^4)\log a$. This proves (2) with no error per unit seam proportional to $\beta$.

## 3. From pressure to a thin strip

At either sign of $|h|\le1/2$ the cube reflection argument of [ST227 §1](tilt227.md) gives for **any** set of distinct cells $S$
$$
 \log E_L e^{h\sum_{c\in S}(F_c-9/2)}
 \le |S|\,[p_L((1-h)\beta)-p_L(\beta)-(9/2)h]
 \le |S|\, [C h^2+C\beta^{-1/40}\log\beta].                         \tag{3}
$$
This uses the cell shares even on common faces, with the same sign on the full union. Taking $|h|=c_0\epsilon$ for a sufficiently small fixed $c_0$ gives a one-sided cost $e^{-c j k\epsilon^2}$ for the simultaneous deviation to the same side on any $j$ disjoint translates of a pattern. Indeed the union must deviate to that side, and $\beta^{-1/40}\log\beta=o(\epsilon^2)$. Test the two signs separately in ED227 (2), with $\ell=3k+4$, $L$ the smallest multiple of $8b$ at least $\beta^3$, and $v=c k\epsilon^2/2$. The normalized boundary error is at most $C\beta\ell^4/L=O(\beta^{-1.6})$ even before dividing by $v$. The replacement and translation errors are smaller for large enough $C_0$. This proves the probability bound in (1). Now $0\le F_c\le12\beta$ gives the stated mean bound.

**Controls and decision.** Nine independent real scalar Gaussian fields with action half the sum of squared gradients plus masses have mean gradient action per site tending to $9/2$ at small lattice mass after the volume limit. Indeed each Fourier mode contributes half the ratio of its Laplacian eigenvalue to that eigenvalue plus mass squared per field, and dominated convergence applies. For localized ordinary gradient sums the gradient times inverse square root of precision is a contraction, giving variance $O(1/k)$ for an average over $k$ cells with bounded multiplicity by the Gaussian quadratic form identity. Both masses $4/m$ and $m^{-2}$ have this leading ordinary scale, yet the latter fails the interior test in PC227 §5. This comparison concerns the ordinary action input, with no claim that an unbounded Gaussian spin satisfies the uniform pin comparison in ED227. The estimate removes pins with a macroscopic fraction of anomalously hot **or cold** strips, even at the natural action scale, at the stated cost in size. Smooth holonomy, ordinary microscopic fluctuations and a hidden slow mode can coexist with these tests. Seek the actual conditional interior estimate PC227 (2) on the remaining pins. Neither the weak coupling pressure nor these pin exclusions settle a physical gap or a nontrivial continuum limit. [Finite checks](equilibrium227.py). Same-family argument, no independent verification.

**Prior work check.** Searches of main and open PRs for Wilson Chatterjee free energy and plaquette pressure returned no match. The same-size Gaussian cancellation uses the tree curl comparison above. The replicated event in (3) always uses one underlying torus law, with cost proportional to the number of distinct occupied cells. It supplies no independent samples from a spectral sector.
