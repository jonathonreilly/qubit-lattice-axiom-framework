# BG107. A bulk estimate for Wilson paths with arbitrary exterior pins

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Exploratory proof using [MA58 §§1–2](match58.md) and [CHM58 (1)–(2)](chm58.md). Independent verification is open. Ordinary four-dimensional isotropic pure SU(2), probability Haar, $h_p=|1-U_p|^2/2$ on unit quaternions, weight $\exp(-\beta\sum h_p)$ with $\beta\ge2$. No empirical running or framework premise.

## 1. A bound conditional on both ends, without dividing by their mass

Let $H_r$ sum all face costs in the closed lattice cube of integer radius $r$ in maximum distance, and $Y_r$ just its boundary plaquettes. For concentric cubes of radii $1\le m\le R$, in an embedded lattice region with arbitrary pins outside the radius $12R$ cube,
$$
 E H_m\ \le\ C\{m^4/\beta+(m/R)^\alpha(1+R^4/\beta)\},
 \qquad 0<\alpha<1.                                                \tag{1}
$$
The constants are absolute. In particular every configuration on the infinite lattice minimizing the action under **every finite change** is flat. This is about zero temperature and absolute minimization. Stationary points, metastability and vacuum multiplicity of a continuum theory are different questions.

For every **fixed** $u>0$ there are $A<\infty$, $c>0$, $\beta_0<\infty$ depending only on $u$ such that at $\beta\ge\beta_0$, for any $d$ distinct plaquettes with embedded radius-$A$ neighborhoods clear of the pins,
$$
           \Pr\{h_p\ge u\text{ on all }d\mid\text{pins}\}
                       \le e^{-c\beta d}.                         \tag{2}
$$
No lower bound on the probability of the pins enters. They can include all of two time rows. This replaces the absolute weighted pair estimate of [IC106 (5)](tensor106.md) by an estimate relative to the **actual pair integral** if the failures are buffered. It does not replace that estimate at unbuffered sites, and its constants can be much worse.

## 2. Filling a cubical boundary at cost $C rY_r$

On $\Sigma_r=\{|x|_\infty=r\}$ there is a gauge with
$$
               \sum_{e\subset\Sigma_r}|1-U_e^g|^4\le C r Y_r^2
                       \quad\text{if }rY_r\le c_0 .               \tag{3}
$$
For $rY_r>c_0$, CHM58 (1) with $L=\lfloor r/100\rfloor$ gives a bound $C Y_r$ for $r$ large. The small case is important. The additive $C/r$ of that argument would leave a nonvanishing filling cost even as $rY_r\to0$.

Here is a proof of (3). Use eight signed indices $i$ for the four coordinates with either sign, writing $x_i$ for the signed coordinate. Take the patch $U_i=\{x\in\Sigma_r:x_i\ge r/4\}$ and the entire target face $F_i=\{z:z_i=r\}$ on the surface. Put
$$
 f_x=|F_i|^{-1/2}(P_{xz})_{z\in F_i}\quad (x\in U_i),
 \qquad D_{xy}=\|f_x-U_{xy}f_y\|.
$$
Here $P_{xz}$ is the transporter of MA58 §1, along the rounded radial projection of the straight segment onto the cubical surface, with exactly $r$ steps before inserting bounded joins. We use the **same** target set, weights and step count throughout a patch. The unprojected $i$ coordinate stays at least $r/4$ and is fixed for each starting point and step, independently of the target. The projection is uniformly Lipschitz there. At time $k/r>0$ its inverse on this fixed-coordinate section is uniformly Lipschitz too, by multiplying by the fixed coordinate divided by the projected $i$ coordinate. Thus at each step $k\asymp a$ a given plaquette occurs in the comparison of neighboring paths for at most $C(r/a)^3$ targets. Indeed corresponding samples have bounded distance, and the bounded joining loops fill on the surface within bounded distance as in MA58 §1. To recall the argument, for large $r$ the coordinates attaining extrema in such a loop each have just one extreme sign. Push them in turn to those extrema, sweeping edges by unit squares. Each edge keeps a common extreme coordinate until another is fixed. Contract the resulting loop in one face. The initial step uses the whole target count at $a=1$.

With $Y_x(b)$ the surface action meeting the radius-$b$ ball, Cauchy over the $O(a)$ steps in each dyadic group and the triangle inequality in target second norm give
$$
 D_{xy}\le C\sum_{a\le 2r,\ a\ {\rm dyadic}}\sqrt{Y_x(Ca)/a}.
$$
There is no variation of the scalar coefficients. Since $\sum_xY_x(Ca)^2\le C a^3Y_r^2$ by surface counting, the fourth norm of each summand over edges is at most $C a^{1/4}\sqrt{Y_r}$. Hence $\sum D_{xy}^4\le C rY_r^2$.

We give the patching detail to specify the topology used. On each nonempty patch or intersection of nonopposite patches the oscillation of a metric-valued map is at most
$C r^{1/4}(\sum_{\rm internal\ edges}{\rm dist}^4)^{1/4}$.
Indeed on each of the eight faces the region is empty or a three-dimensional rectangle with side lengths comparable to $r$. These rectangles join through the rectangle in the first specified face. In one rectangle take distances to a fixed image, average this scalar over boxes centered at a vertex with radii $1,2,4,\ldots$ clipped to the rectangle, and finish with the whole rectangle. The first difference from the point uses boundedly many edges. For successive boxes of size $b$ the difference of averages costs at most $C b^{-2}\sum|\nabla f|$ on the larger box by coordinate paths, since at most $C b^4$ of the order $b^6$ pairs use one edge. Hölder and summation give the claim.

Apply this to the unit rows modulo common left quaternion multiplication, with quotient distance the infimum of the ordinary second distance. The edge costs are at most $D_{xy}$. For a reference row $f_*$ on the patch, $f_x$ is therefore within $C\sqrt{rY_r}$ of a left unit multiple of $f_*$. Set $g_i(x)$ to the unit normalization of $\sum_z f_x(z)\overline{f_*(z)}$. The denominator is at least $1/2$ for $c_0$ small. The edge errors $|g_i(x)-U_{xy}g_i(y)|$ are bounded by $4D_{xy}$.

On overlaps the transition $g_i^{-1}g_j$ has edge variation bounded by the sum of the corresponding two errors, so is within $\varepsilon=C\sqrt{rY_r}$ of one constant $a_{ij}$, choosing inverse constants for reversed pairs. In each triple intersection $|a_{ij}a_{jk}-a_{ik}|\le3\varepsilon$. Every triple of distinct indices without an opposite pair intersects. Fix a base index $b$, set $b_b=1$, $b_i=a_{ib}$ for its neighbors, and $b_{-b}=a_{-b,j}b_j$ for one neighbor $j$. Then $|b_i-a_{il}b_l|\le C\varepsilon$ on every overlap. For edges involving $-b$, propagate from $j$ through the common neighbors of $b,-b$, a connected graph of diameter two, using the triple bounds. Thus $g_i b_i$ agree up to $C\varepsilon$. Use weights proportional to $(x_i/r-1/2)_+$ and normalize their quaternion average to unit length. The denominator stays bounded below for small $c_0$. On an edge, all contributing patches contain both endpoints for large $r$. Changing weights costs $C\varepsilon/r$ because their differences sum to zero and are $O(1/r)$. Its summed fourth power is at most $C\varepsilon^4/r=C r Y_r^2$. This proves (3).

Use this gauge in the inward taper of MA58 §2, giving identity in the center. Specifically, project each edge in the first $L=\lfloor r/100\rfloor$ layers radially onto the surface by bounded joining paths. Raise its transporter to power $(1-j/L)_+$ at minimum endpoint depth $j$, consistently inverting on reversal. The projected face loops have bounded fillings, each surface edge or plaquette used $O(L)$ times by bounded multiplicity on each radius. The plaquette expansion there bounds the total action by
$$
 C L\left(Y_r+\sum |1-U_e^g|^4+L^{-2}\sum |1-U_e^g|^2\right)
                  \le C rY_r.                                    \tag{4}
$$
For the last term use Cauchy and $O(r^3)$ edges, keeping the actual fourth sum. Both cases above give a fourth sum at most $C r Y_r^2$ and at most $C Y_r$ (in the large case $Y_r\le c_0^{-1}rY_r^2$). Undo the boundary gauge by extending vertex values arbitrarily to the interior. For bounded $r$ use a surface tree gauge. Every remaining boundary generator is a finite product of conjugates of boundary squares or inverses since the cubical boundary is a subdivided three-sphere and its two-skeleton has the same fundamental group. At these finitely many radii this costs at most $C\sqrt{Y_r}$ per link. Fill by identity in this gauge. This covers (3) and (4) there too.

## 3. The fixed-boundary integral and the scale iteration

Condition on the boundary of the radius-$r$ cube and everything farther out. The interior law uses just $H=H_r-Y_r$, since every plaquette meeting a free edge stays within the cube. There are $k$ free edge variables after setting a forest to identity, one edge per strictly interior vertex. We claim
$$
              E[H_r\mid\text{outside}]\le C r Y_r+C r^4/\beta.     \tag{5}
$$
Here and below “outside” includes the surface. The elementary entropy count is useful to avoid a logarithm. Take coordinate 4 as vertical. From every strictly interior vertex use its downward edge for the forest. Such changes of gauge fix the surface. Conditional on the forest values before gauge fixing, the remaining variables still have product Haar as reference, by left and right invariance. In this reference there are **exactly $k$ chosen independent Haar plaquettes** among those charged in $H$.

* Every free horizontal link at height $-r<t<r$ has an incident vertical face just below it. Its two vertical links are forest identities or fixed on a side. Order by increasing height. The other horizontal edge is fixed or earlier.
* The remaining free links run vertically from height $r-1$ to $r$ over the interior three-dimensional base. For each use the plaquette in this top layer toward the preceding base vertex in direction 1. Order by increasing first coordinate. The preceding vertical edge is fixed at the side or earlier, and both horizontal edges are known.

These assignments are distinct. Each next plaquette is a Haar translate, possibly after inversion, of exactly one new variable. This triangular construction also works for $r=1$. Consequently, writing $Z(\gamma)=\int e^{-\gamma H}$ at the fixed surface,
$$
 Z(\beta/2)\le (C\beta^{-3/2})^k,\qquad
 Z(\beta)\ge (c\beta^{-3/2})^k e^{-C\beta rY_r-Cr^4}.
$$
The first uses the three-sphere radial integral. For the second put the filling (4) into the forest gauge, then take independent chord caps of radius $\beta^{-1/2}$ at these values. The square of the plaquette chord costs at most twice its original square plus $C/\beta$. Apply Jensen to $E e^{\beta H/2}$ to get (5). The identical inequality without the last term holds for any absolute action minimizer with that boundary by (4).

For $m<r\le 2m$ we have $H_m\le H_r$ and $\sum_r Y_r\le H_{2m}-H_m$. Average (5), writing $B_m=E H_m$. This yields
$$
              B_m\le \theta B_{2m}+C m^4/\beta,\qquad 0<\theta<1.  \tag{6}
$$
In detail the intermediate bound is $B_m\le C_1(B_{2m}-B_m)+C m^4/\beta$, so take $\theta=C_1/(1+C_1)$, increasing $\theta$ if necessary. Iterate up to the largest dyadic multiple of $m$ at most $R$. Use CHM58 (2) there. With $\alpha=-\log_2\theta\in(0,1)$ the errors form a geometric sum bounded by $C(m/R)^\alpha R^4/\beta$. This gives (1).

For clarity one can obtain the starting bound even for **individual** absolute minimizers. For $L=\lfloor\delta r\rfloor$, $0<\delta\le1/100$ fixed and $r\ge2/\delta$, use CHM58 (1) and the first bound of (4) with this $L$. Now $L^{-2}a^2\le a^4+L^{-4}$ gives a filling at cost $C\delta rY_r+C\delta^{-3}$ with absolute $C$. Consequently the same averaging gives $H_m\le C'\delta H_{2m}+C'\delta^{-3}$ when each inner cube is minimizing. Choose $\delta$ so $16 C'\delta<1/2$. Iterating to distance $R$ from a fixed small inner radius and using the crude outer bound $C R^4$ gives a uniform bound at that inner radius. More precisely at scale $l$ the bound is $C_\delta+C_\delta l^4(l/R)^\gamma$ for some $\gamma\ge1$, when $2/\delta\le l\le R$. Thus on an infinite minimizing configuration $H_l\le C_\delta$ for every $l$, and (6) at zero temperature makes every $H_m$ zero. For minimizers in a finite expanding cube, first apply the thin estimate at $l$ of order $R^{1/6}$, then (6) at zero temperature down to $m=1$. The uniform conclusion is $H_1=o(1)$, regardless of boundary.

Fix a large finite radius $R_0$ making this last deterministic bound $<u/2$. On this fixed cube, the minimum of $H$ is continuous in the boundary values by uniform continuity and compactness. The event that the central plaquette has cost $\ge u$ therefore forces a **uniform** positive excess above the minimum, say $b>0$, or is empty. A ball of fixed positive Haar mass around a minimizing filling has excess at most $b/2$, uniformly over boundaries. The conditional probability is at most $C_b e^{-\beta b/2}$. For a list of $d$ distinct faces, greedily select at least $d/C_{R_0}$ with center cubes disjoint and separated by two lattice spacings, counting all six orientations. Use one endpoint as center. Condition on the common exterior and multiply the bounds by the conditional product law. This proves (2) for $A=R_0+2$, absorbing the prefactor at large $\beta$. Small fixed tori that cannot embed the neighborhoods are excluded.

## 4. What survives a physical wait

Take infinite stationary time first at finite periodic spatial side $n>2A+4$, including temporal links, with Perron normalization and vacuum conjugation as in IC106. For two rows $X_0,X_j$ and a list as in (2) at least $A+1$ steps from both rows inside the intervening slab, for any integrable endpoint weight $W\ge0$,
$$
 E[W(X_0,X_j)\mathbf1_{\rm all\ bad}]\le
                     e^{-c\beta d} E[W(X_0,X_j)].                  \tag{7}
$$
The Markov bridge has the original interior specification. The two vacuum factors and normalizing powers are unchanged, so (2) applies given the endpoints. The list can itself be chosen measurably from those endpoints, or the past and future outside the two rows. In particular the cost remains relative for $W=|f(X_0)g(X_j)|$ with $f,g$ normalized after arbitrary waits, whenever their norms before normalization are nonzero. For $q$ conditionally independent interiors given the endpoints the same prescribed failure test on every interior costs $e^{-c\beta qd}$. Repeating a read of a single interior supplies no such power.

With $u=1/1250$, a prescribed list of $d$ failed disjoint IC106 neighborhoods with distinct witness faces, each sufficiently buffered, costs at most $(5b e^{-c\beta})^d$ in (7), $b$ the IC106 block length. This works even if a selected pair of rows is exceptionally rare. Choosing the neighborhoods from the **interior** after seeing the failures is a different experiment. A list of $N$ possible assignments selected that way can cost a factor $N$. This estimate does not remove the coherence length of IC106 §5 or rescue the short scan disproved by [VC107](volume107.md).

A control for overinterpretation consists of adjoining an independent fair sign of transition $\Pi+e^{-aE}(I-\Pi)$, with $\Pi$ its equilibrium average. All bounds on the Wilson faces including (7) remain unchanged even conditioning on this extra data. At $a\to0$, $an\to\infty$, $aj\to D>0$ the centered sign has loss $1-e^{-DE}$ for fixed $E>0$ and zero limiting loss if $E\to0$. This changes the model. It shows why regularity at arbitrary pins does not suffice for the spectral claim. An actual application must exploit how the surviving signal is encoded in **Wilson** links.

**Decision.** Use (7) for rare endpoint-selected tests before resampling an interior. On the good part, estimate the change of the relative shapes of multiple products, charging any subsequent choice from the interior. At a fixed physical interval this still requires an estimate on the smooth part of the action rather than just the absence of large plaquettes. Nontrivial total matching, vacuum uniqueness and the requested heat or physical loss upper on persistence remain open.

**Prior search.** Used the MA58 and CHM58 proofs, [CR59 §2](critic59.md) on tori and the limits of [GA30](activation30.md). Main and open PR searches for Wilson collar arbitrary pins, Wilson finite action minimizing and gauge cubical boundary returned no matches. A bounded literature screen on lattice small-curvature gauges and arbitrary boundary minimization supplied no theorem used here. This is a discrete argument. No continuum extension or regularity result is imported.

[Finite checks](bulk107.py) and [recorded output](BULK107.txt). These test identities and controls only.
