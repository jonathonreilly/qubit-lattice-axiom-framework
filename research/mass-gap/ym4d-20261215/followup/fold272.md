# FP272. From one oriented Wilson face to the isotropic pressure

29 December 2026 UTC. Working argument. [Geometry checks](fold272.py). The weights in [AN34 (4)](scalar34.md) act on cubes. Here we need individual face weights, including within one crossing, and simultaneous prediction from one record.

## 1. A thermodynamic comparison

In four dimensions use probability Haar SU(2) links, $h_p=1-\operatorname{Tr}U_p/2$, one copy of each square. For periodic coefficients $b_p\ge0$ let $P(b)$ be the thermodynamic raw log partition per **site** with exponent $-\sum b_p h_p$. Let $p(b)$ for a scalar mean the isotropic version. Then
$$
 \boxed{P(b)\le {\rm av}_{\rm faces}\ p(b_p).}                       \tag{1}
$$
Count six faces per site. The limit exists along growing period multiples, also for any fixed skew period basis. Indeed deleting interactions across boxes of side $r$ costs at most $C\max b_p/r$ per site. Tile a large domain with such boxes using period multiples for $r$, bounding the untiled fraction by its volume times the interaction bound per site. Take the large-domain limit then $r\to\infty$. The same tiling gives the error $C\max b_p/r$ for rectangular tori of minimum side $r$ with constant, possibly orientation-dependent, coefficients.

### A single fold

Choose one of twelve normals $v=e_i\pm e_j$, $i<j$. Use all planes $h=v\cdot x=l$ for integer $l$. Reflection takes $x$ to $x+(l-h)v$. Give the slab $[l,l+1]$ all labels with face centers in it including its boundaries. Extend by successive reflections to $b^{[l]}$. A face centered on a boundary is fixed as an unoriented square by its reflection. We claim
$$
 P(b)\le {\rm av}_l P(b^{[l]}).                                    \tag{2}
$$
For this step alone take the torus with periods $N v$, $N(e_i\mp e_j)$ and $N e_k$ for the other two directions, $N$ a large multiple of a common coordinate period $d$ of $b$. There are $2N$ equal slabs. The tangential periods respect the mirrors and $2N$ successive reflections compose to the identity on the torus. The average is uniform over these slabs, equivalently over $2d$ by translation. A fixed rectangular torus need not admit these reflections.

At each plane keep the Haar links contained in it. A face of constant height has half its action on each side. A face of height range one belongs to a unique slab. At range two the opposite vertices at middle height lie on the plane, the others on opposite sides. The two paths between the middle vertices have products $a,c\in SU(2)$ directed from the same endpoint. The weight in real quaternion coordinates is
$$
 e^{-b_p(1-a\cdot c)}=\langle \xi_{b_p}(a),\xi_{b_p}(c)\rangle,\qquad
 \xi_b(a)=e^{-b/2}\bigoplus_{j\ge0}\sqrt{b^j/j!}\ a^{\otimes j}.
$$
Keep the feature index on the plane, using one vector on each side. Integrate the links between consecutive heights. This contracts slab kernels $K_l$ around a circle, with no additional gauge constraint. They are Hilbert–Schmidt by unit feature norms, bounded weights and probability Haar. Reversal is adjunction with matching endpoint convention and reflected link orientations. Schatten Hölder bounds the absolute trace of the product by $\prod_l [\operatorname{Tr}((K_l^* K_l)^N)]^{1/(2N)}$. Under the boundary identifications each trace is the partition of the repeated slab. Divide logs by volume and take the limit to prove (2).

### Mixing orientations

Join two squares when they share an edge and are perpendicular. This graph is connected. At any link the incident squares are connected through perpendicular neighbors. Collinear consecutive links can use a third perpendicular link at the shared vertex. Let $D$ count disagreeing graph edges per site.

Averaging the fold over $l$ preserves one-face label frequencies, counting a face centered on a boundary half on each side. The same holds for disagreements on graph edges contained in a closed slab, using halves for those lying in a boundary. Every graph edge strictly straddling a plane is instead made agreeing. Indeed its centers are $x+\sigma e_a/2,x+\tau e_b/2$ with $x$ the common link midpoint, $a,b$ distinct transverse axes and $\sigma,\tau=\pm1$. Heights differ by at most one. Strict crossing requires $v$ supported on $a,b$, the link tangent to the plane and the offsets opposite in height. Thus the faces are mirror images. Conversely each graph edge strictly crosses for exactly one of the twelve normals. A uniform normal and slab give
$$
                   E D_{\rm new}=(11/12)D.                         \tag{3}
$$
Including coplanar neighbors would invalidate this argument.

Iterate with a compatible period basis at each step. Only the original finite set of labels occurs. Tile by ordinary cubes of fixed side $r$ with a uniform shift. The expected fraction of cubes with nonconstant labels on faces based there is at most $C_r D$, since any two such squares can be joined in a fixed enlargement. Deleting interactions across boundaries costs $O(\max b_p/r)$ per site. On constant cubes the open pressure differs from the corresponding isotropic one by this order. On exceptional cubes both quantities are bounded by $C\max b_p$. Hence the absolute difference of $P$ and the average isotropic pressure is at most $C\max b_p(1/r+C_r D)$. Iterate (2), send the number of folds to infinity by (3) at fixed $r$, then send $r$ to infinity. This proves (1), allowing growth of the periods.

## 2. Sparse tilts on the actual torus

On an ordinary rectangular torus of minimum side $s_0\ge4$ and isotropic $\beta\ge2$ use $H_p=\beta h_p$. For any set $\mathcal F$ of squares in one orientation and $|a_p|\le1/2$,
$$
 \log E \exp\sum_{\mathcal F} a_p H_p
 \le \sum_{\mathcal F}
       \left[\frac{p(\beta(1-a_p))-p(\beta)}6+C\frac{\beta}{s_0}\right].
                                                                       \tag{4}
$$
First apply the argument of [CP110 §2](period110.md) on the finite torus. In each of the two in-plane directions take the whole array at a step as one modified crossing operator. The coefficients are nonnegative and the kernel positive semidefinite by the feature expansion, commuting gauge projection and unchanged spatial half weights. Schatten Hölder replaces the product by a geometric mean of repeated single steps. In each remaining axis use positive operators $T^{1/2}M_j T^{1/2}$ with $M_j$ the multiplier for that layer. Cyclicity recovers the tilted trace. This bounds the log ratio by the sum over tested faces of the **per-site** log ratios on the same torus with just that orientation uniformly tilted. Zero tilts have ratio one. Replace each uniform pressure by its thermodynamic limit at the displayed surface price. Apply (1) to each tilted numerator, leaving five orientations unchanged.

Suppose for real $c$, $L\ge1$, $\epsilon\ge0$, $0<\eta\le1/2$,
$$
 [p(\beta(1-z))-p(\beta)]/6-cz\le L z^2+\epsilon |z|
                    \quad (|z|\le\eta).                             \tag{5}
$$
For a common record $Y$, put $m_p=E[H_p\mid Y]-c$, $N=|\mathcal F|>0$, $I=I((H_p)_{\mathcal F};Y)$ in nats. If $|m_p|\le B$ almost surely,
$$
 \boxed{\displaystyle
 N^{-1}\sum_{\mathcal F} E m_p^2
 \le C\left[(L+B/\eta)(I/N+\beta/s_0)+\epsilon^2\right].}             \tag{6}
$$
One may always take $B=2\beta+|c|$. At a fixed record use $a_p=\alpha m_p$ in (4), with $\alpha=1/[4(L+B/\eta)]$. The divergence of the conditional law from the ordinary one dominates the conditional mean of the tilted sum minus its ordinary log moment by Jensen. Apply (5) and $\epsilon |m|\le m^2/4+\epsilon^2$. Average over $Y$. This spends the information once for the whole array. Applying the ordinary pressure directly to the conditioned field would be unjustified.

On the inputs of [UT34H (10)](tensor34-high.md), integration as in [SD244 §4](scalar244.md) gives (5) with $6c=9/2+d/\beta$, absolute $L$, $\eta=1/2$ and $\epsilon=C\log^C(2\beta)\beta^{-21/20}$. Take the volume limit after integrating the uniform means. No derivative of the error is taken.

**Decision.** Use (6) with the opposite display and all radii to bound low precisions of [DC271](critic271.md). A remote bit with common shift $\epsilon$ can still have mean square $\epsilon^2$ at very small information per site, consistent with a linear error in the array log moment. Independent fair noise signs plus the common fair shift realize this by $\cosh t\le e^{t^2/2}$ on the former. The remaining information upper and a physical gap are open.

Compare Friedli and Velenik, [Reflection Positivity, Theorem 10.11, (10.9) and the reflection step (10.13), pp. 445–447](https://www.unige.ch/~velenik/smbook/Reflection_Positivity.pdf#page=9). Their periodic block hypotheses are not imposed across arbitrary diagonal planes of a rectangular Wilson torus. The slab feature argument supplies the required reflection step.
