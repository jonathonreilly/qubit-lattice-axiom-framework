# PR185i. Entire rows pinned on long Wilson cylinders

23 December 2026 UTC. OpenAI Codex. Working proof. Use [CA185i](arc185i.md)'s four-dimensional isotropic Wilson SU(2), probability Haar, half trace, round unit metrics, physical rows and full temporal integration. Work at $0<\beta\le21/50$. There exist absolute $L<\infty$ and integer $l_0$ such that on every rectangular periodic lattice of even sides at least $l_0$ the **full** law has log Sobolev constant $\le L$, also in each case below.

* Fix any number of complete spatial rows with arbitrary values, consecutive cyclic gaps at least $l_0$. One row is allowed.
* Fix a prefix in a single spatial row, taking the spatial links in $F$ first, then the rest in any order. The line family $F$ is specified in §1.

All gradients are on the remaining raw links, including temporal links. This discharges the inputs of CA (6) and [SP185i (4)–(5)](speed185i.md) on this interval. In particular, with $q=q(L)$ from CA, $s$ even at least $l_0$, $2i\ge l_0$, $1\le h\le i$ and the other arm of length at least four,
$$
 D_i-d_i(h)\le \left[q^{\lfloor i/2\rfloor}
               +(1-q^{\lfloor i/2\rfloor})q^h\right] D_i .             \tag{1}
$$
This follows by CA (5)–(6), with only the reference circle subject to the size and parity requirements. We also obtain a bound on the mixed derivative of the **physical** log kernel at all pairs of rows, §4.

## 1. Which links can be held fixed?

Use [OD57 §§2–3](outside57.md). At each site prescribe the outgoing link in direction given by the zero-based string 0023312112133200 at parity $p=\sum_{j=0}^3 2^j(x_j\bmod 2)$, forming $F$. Use the translate by mask 3 for $A$, the other two colours for $R$. This is the line geometry of Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov. Each family consists of disjoint straight lines and every face uses one $F$, one $A$, two $R$. See the [finite check](checks185i/prices.py).

Prescribe **all** of $F$ temporarily. We need two bounds uniform over these prescriptions, allowing arbitrary additional $A,R$ pins. Integrate each free $A$ as in OD, keeping the original linear face exponent when its $A$ is pinned. For the resulting measure on free $R$ we show that the matrix of individual influences in chord distance has row sums at most $\alpha=.996$ and range at most two lattice units in midpoint supremum distance. No column estimate is required here.

At a free $R$ link $x$ there are six distinct incident $A$ links, say $k$ pinned. A free $A$ gives one direct and ten indirect incidences, before dropping pins. When $k=0$ the original conditional calculation OD (3) at $b=.42$ still applies since it uses only these six integrated terms. It gives row bound $.9959544$. A fixed $A$ gives a linear tilt with at most **one** neighboring free $R$ in that face and no indirect incidences. We check the change in the estimates at $k\ge1$.

Use OD's notation for each integrated term $\phi(r^2+\beta^2+2\beta w\cdot x)$, $|w|\le r\le 5\beta$, $q_4=2\phi'$. Linearize it at $r^2+\beta^2$. By OD (4), the full conditional is a linear tilt $\nu$ of length $H\le 6b$ times a factor $B$ normalized by $D=E_\nu B$, with
$$
 0\le1-B\le \sum_{\rm integrated}\beta^2(w\cdot x)^2/96
       \le125b^4/96<W=.041,\qquad
 D\ge1-W(1/4+H^2/16)>.973 .
$$
The tilt bound uses $5b^2/4<b$ for integrated terms. The estimates hold during the direct and indirect interpolations of OD §3 and during a straight change of a pinned-star field. For $f$ chord 1-Lipschitz, $X,X'$ unit linear readings and $|Y|\le |XX'|$, the resulting conditional $\nu_B$ satisfies
$$
        |\operatorname{Cov}_{\nu_B}(f,X)|\le v=.263,\qquad
        |\operatorname{Cov}_{\nu_B}(f,Y)|\le y=.35 .                  \tag{2}
$$
Indeed use [SL85 §1](slab85.md) and [SG184i (2)](sphere184i.md) at arbitrary tilt for $|\operatorname{Cov}_\nu(f,X)|\le1/4$, $\operatorname{Var}_\nu f\le1/3$, $\operatorname{Var}_\nu X\le1/4$, $|E_\nu X|\le H/4$. Split $B$ at $1-W/2$ in the centered product and both mean shifts as in OD (6). The first bound costs at most
$$
 [(1-W/2)/4+.289 W/2]/D+.289 W^2/(4D^2) <v .
$$
For the second, $E_\nu X^4<.33$ by the axial comparison of OD §3 with $H_0=6b$. Explicitly the upper is
$$
 \left[\sum_{j=0}^5 \frac{H_0^{2j}(1/2)_{j+2}}{(2j)!(2)_{j+2}}
            +\frac{2H_0^{12}}{12!}\right]/(1+H_0^2/8).
$$
Use rising factorials. Thus Cauchy gives $\sqrt{.33/3}/D<y$.

A pinned-star incidence now costs at most $bv$. In a free star the direct and indirect costs of OD §3 with (2) are bounded respectively by
$$
 \begin{aligned}
 b r\left[vU(r^2)+y\,2br/96\right]&<.0554,\\
 b^2\left[vU(r^2)+y(2br/96+2br^3/768)\right]&<.0118,\qquad
 U(u)=1/4-u/(96+6u).
 \end{aligned}
$$
To check, split $[0,5b]$ into 500 equal parts, using left endpoints in $U$ and right endpoints in numerator powers. The row sum is bounded by $kbv+(6-k)(.0554+10\cdot.0118)<.996$ for every $1\le k\le6$. Counting six free stars with the perturbed constants would fail. This proves the stated influence estimate with arbitrary further pins.

## 2. The law given all lines

The law on $R$ from §1 has a uniform log Sobolev constant even under additional $R$ pins. Here are details to handle the asymmetry of the influence matrix $C$. For the single-link conditional expectations $P_j$ and a local Lipschitz function $G$ use the Poisson equation of [EC184i §1](erase184i.md). Its solution has coordinate chord seminorms bounded by
$$
         \delta u\le (I-C^\top)^{-1}\delta G
$$
since averaging at $j$ transfers $\delta_j$ to coordinate $i$ with coefficient $C_{ji}$. The Neumann series converges, using column sums of $C^\top$. Its $(i,j)$ entry is at most $\alpha^{\lceil d(i,j)/2\rceil}/(1-\alpha)$ by the range and row sums of $C$, where $d$ denotes periodic midpoint supremum distance. This last majorant has **both** sums bounded uniformly since balls contain $O((1+r)^4)$ links.

Each one-link marginal after further pins has log density oscillation at most $12b$ by integrating the original action. The log derivative at a newly revealed $R$ link of the weight with $A$ integrated uses at most six stars. Its chord seminorms in the remaining links are uniformly bounded and supported within distance two. Indeed the bounded linear derivatives of a face in distinct variables and the covariance of bounded scores after the one-link integration suffice. Apply EC (3) and its entropy chain argument to this derivative, with the above Poisson bound. The one-link Poincaré constants used in (3) may be enlarged to $e^{12b}$ by the density ratio to Haar. The resulting matrix acting on the vector of root mean square gradients has both sums bounded, giving the asserted log Sobolev inequality. Free $A$ given $R$ have a product law of tilted spheres with uniform constant by the same oscillation bound. The mixed log Hessian of the original density has norm at most $18b$ between disjoint link sets by counting shared faces in both directions. Restore $A$ by [GH184i (5)](twist184i.md).

We also need a local comparison for the logarithm of the integral with $F$ prescribed and any $A,R$ pins kept. Differentiating in unit directions of two distinct prescribed $F$ links at distance $d$ costs at most $C_0 e^{-c_0 d}$ for absolute $C_0,c_0>0$. For separated stars, after the free $A$ integration this derivative is just a covariance of two bounded scores supported within two of their respective links. Their individual chord seminorms are uniformly bounded by the same star calculation. Solve the preceding Poisson equation for one score and pair with the other. Only single-site terms meeting the second support survive, each bounded by the two oscillations there, giving the estimate. For nearby stars include the direct mixed derivative, uniformly bounded since the original face derivatives and the scores are bounded. This comparison needs no free endpoint variation of the other prescribed links.

## 3. Return all the raw lines without a long derivative

If complete rows are fixed, discard the fixed spatial $F$ lines in those rows. Take each remaining spatial cycle, and each temporal line cut into intervals at the fixed rows, as separate pieces. A temporal cycle with just one anchor is one interval with coincident ends. With no fixed rows take the cycles themselves. When only a prefix is fixed there are two cases.

* If the only pins are in $F$, first form the function of **all** prescriptions with no other pins. Use the uncut cycles. Afterwards restrict the specified $F$ coordinates.
* Once all spatial $F$ links of that row have been fixed, treat the whole row of vertices as anchored, including the cuts of the temporal lines. Other fixed links all have both endpoints anchored.

The remaining integral depends on the $F$ prescriptions only through the ordered products $h_i$ along the pieces, based at a fixed vertex per cycle. Indeed a vertex gauge change can carry any two such prescriptions of equal products into one another, solving successively along each line from the identity at its base or anchor. All non-$F$ pins are preserved, and the change on integrated links preserves Haar. In the first prefix case the representation as a function of products holds **before restriction**, so markers for differentiating that function need not be put on unpinned links.

Write $\Phi(h)$ for the log of the integral. A cycle without free $F$ links contributes a fixed product. For all other pieces use as representative $a_i$ the midpoint of their first link, with distances as in §2. Each length $l_i$ is at least $l_0$ before restriction. For different pieces realize variations by markers at the first links to obtain
$$
        \|\nabla_i\nabla_j\Phi\|\le C_0 e^{-c_0 d(a_i,a_j)}.
$$
We can also move the marker of $i$ with all other links of that piece identity. Two possible positions at separation $\lfloor l_i/2\rfloor$ are available even on a cut interval, so one is at distance at least $\lfloor l_i/2\rfloor/2$ from $a_j$. Use the better bound. For the diagonal second derivative along $h_i e^{tV}$ put $h_i e^{uV}$ at the first position and $e^{vV}$ at the second. Their product is $h_i e^{(u+v)V}$, so the mixed derivative from §2 gives the required **geodesic** second derivative without a self-score term. No conjugation symmetry is needed. Consequently the diagonal norms are $O(e^{-c l_0})$ and the off-diagonal norms are $O(e^{-c l_0} e^{-c d(a_i,a_j)})$ with a smaller absolute $c>0$. The representatives are distinct link midpoints, so row and column sums are $O(e^{-c l_0})$ irrespective of aspect ratios or number of anchors.

Take $l_0$ large enough that the Hessian norm is at most one. Under Haar the free product variables are independent Haar before weighting, since each contains at least one free factor on a disjoint set. Their law with weight $\exp\Phi$ has log Sobolev constant at most one by GH §2. For each piece with $r$ free factors absorb the fixed factors by isometries into adjacent free ones keeping the ordered product. Under Haar use cumulative products $g_1,\ldots,g_{r-1},g_r=h_i$, with $g_0=1$. The internal products are independent Haar also after weighting. To return to the links use $g_{j-1}^{-1} g_j$ and undo the fixed multiplications. Each input occurs at most twice and each output uses at most two inputs by isometries. The squared differential norm is at most four. Thus the raw $F$ marginal has uniform constant at most four. This avoids differentiating a map that transports a single input along a line of unbounded length. Restore the other links by §2 and GH (5) with mixed norm at most $18b$. This proves all the log Sobolev claims and (1).

## 4. Signed boundary response

For even spatial side at least $l_0$ and **any integer** $t\ge l_0$, the true physical transfer satisfies, uniformly over all $x,z$,
$$
 \|\nabla_x\nabla_z\log K_t(x,z)\|
 \le \tfrac12(18\beta)^2 L\operatorname{sech}
 \left(\left\lfloor(t-3)/16\right\rfloor
                 \operatorname{arcosh}(1+1/(25\beta L))\right).       \tag{3}
$$
Increase $l_0$ to at least four. On the $2t$ circle pin the opposite rows $x,z$. Its pin log density is twice the log kernel up to a constant. The mixed derivative in any two unit directions is the covariance of the corresponding incident scores, since no face meets both pins. The scores have remaining gradients of norm at most $18\beta$ each, by the original mixed action bound. Their variances are at most $(18\beta)^2L$ by the just proved pinned inequality. Their supports have time separation at least $t-2$. Apply SP (3) on that pinned law and divide by two. This gives a direct answer in this range to [184i §2](sources184i.md)'s question about cancellations through the hidden links. In particular the comparison has passed the individual axial influence threshold of [IC184i §1](sharp184i.md).

The proof requires a long-line scale fixed in lattice units. It neither controls pinned short intervals at large inverse coupling nor matches a continuum field. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round185i.md). Independent checks pending.
