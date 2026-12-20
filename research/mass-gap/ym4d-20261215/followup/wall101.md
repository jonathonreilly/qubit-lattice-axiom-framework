# SW101. Independent redraw inside sparse vertical walls

20 December 2026 UTC. Working proof, no framework or empirical input. Independent verification open. Start from [SW56](wall56.md), [WG56](wallgauge56.md), [DG98](dyadic98.md), [OC99](opposite99.md), [ES100](entropy100.md) and [CP100](period100.md). We use **ordinary samples** in place of the all-pins conclusion of WG56. This permits an improvement of the power of the box side for this information question. It does not improve the uniform cross ratio in WG56.

Use probability Haar, the isotropic pure four-dimensional SU(2) Wilson law with exponent $\beta$ times each plaquette half trace, $\beta\ge2$, even spatial side $s$, $V=s^3\ge\beta$, even period $B=2d$. Let $h_j=\log\operatorname{Tr}(T/\|T\|)^j$ on the full transfer. Use the Gaussian seam readings $G=U_\beta$, $Z$ at seams $0,d$ and the **same** starting path $U_w=wA+W_w$ as in ES100. Use independent common Haar vertex frames on the two seams, absorbed by gauge invariance. Write $m_w(z)=E[A\mid U_w,Z=z]-E[A\mid U_w]$.

Let $b\ge2$ be dyadic, $b\mid s$, $4b\le s$. Observe exactly the [SW56 §1](wall56.md) walls only on the closed strip of rows $d-n,\ldots,d+1+n$, $2\le n\le d/4$. Thus at every such row the observed spatial links are those with some **transverse spatial** coordinate zero modulo $b$. Observe temporal links only between these rows at vertices with some spatial coordinate zero modulo $b$. Call the list $S$. Its fraction in these layers is $O(1/b)$. No complete row or complete seam label is supplied. Constants $C,c$ below are absolute and may change. Put
$$
 H=1+\log b,\quad
 p=\min\{1,C[b^3 H^3/\log n+e^{-c\sqrt n}]\},
 \qquad E_b=CVp\log(eH^3/p).
$$
For $2\le l<d-n-1$ put $q=2(n+1)(h_l-h_B)/(d-n-l)$. Then
$$
 \boxed{\quad
 I(G;Z\mid S)\le E_b,\qquad I(G;S\mid Z)\le q ,
 \qquad |I(G;Z\mid U_u)-I(G;S\mid U_u)|\le E_b+q .
 \quad}                                                        \tag{1}
$$
In particular for an independent posterior redraw $Z'$ given only $U_w,S$, at every $0\le u\le\beta$,
$$
 \int_u^\beta E|m_w(Z)-m_w(Z')|^2\,dw\le 8(E_b+q).                \tag{2}
$$
Take for example $n=\lfloor\sqrt B\rfloor$, $l=\lfloor d/2\rfloor$, $b$ dyadic of order $(\log B)^{1/3}/(\log\log B)^2$ on compatible sides. Both errors are $o(V)$ uniformly even in the permitted growing couplings, since $h_l\le CV$ by CP100 (1). The dependence on $b$ here uses mean square changes in common frames. Simply using the all-pin memory bound with $\exp(-C b^5)$ would not give this choice of $b$.

## 1. A gauge determined on the boundary by the boundary

For a single spatial cube $[0,b]^3$ and one row $U$ there are gauges $g_x$ depending on the cube and an independent random seed, with the gauge at every boundary vertex a function solely of the seed and that row's wall links. In the ordinary law
$$
 E\sum_{xy\ {\rm in\ cube}} |g_x U_{xy}g_y^{-1}-1|^2
          \le C b^3 H^3/\beta.                                  \tag{3}
$$
Use all positive edges, identifying a quaternion with its four real coordinates. Here and below DG98 (2) applies on the ordinary torus, using the plaquette first moment in [AT97c](arithmetic97c.md) or the corresponding ordinary moment used in CP100. In particular the expected squared chord of a dyadic $h$-square from one is at most $Ch^2/\beta$ for $h\le b$. The first moment and the rectangle inequality are used under the actual unconditioned law.

Here are details modifying the interpolation of DG98 to remove its top-scale $b^{-2}$ cost and to agree at a shared wall. At mesh $b$ assign a quaternion of norm one at one corner and extend by parallel transport along a fixed tree of the cube edges to all eight corners. The transport from $y$ to $x$ is $U_{xy}$, using straight products on mesh edges. Every remaining coarse edge discrepancy has second moment at most $Cb^2/\beta$, by filling its comparison loop with a bounded list of coarse squares (interchange coordinate steps and cancel reversals).

Use this as the start of a field $f^b$. Also start fields $f^r$ at every smaller dyadic mesh $1\le r<b$ with a distinct orthogonal quaternionic unit coordinate at each mesh vertex. Use disjoint coordinate spaces for different starts. For each field refine to mesh one, retaining old values and at each new vertex averaging the values of the corners of its smallest parent face, transported to it in a fixed coordinate order. Every value has norm at most one. Boundary values read boundary links only, including the top tree. Put $D_h^r$ for the largest second norm of the discrepancy across any single edge of mesh $h\le r$ in the field (maximum **after** the expectation). Pairing equal corner choices in transverse coordinates as in DG98 (3) gives
$$
 D_h^r\le \tfrac12 D_{2h}^r+C h/\sqrt\beta,\qquad
 D_h^r\le C\left({\bf1}_{r<b}h/r + h(1+\log(r/h))/\sqrt\beta\right).
                                                                    \tag{4}
$$
Indeed at one endpoint the varying coordinate is old. Half the choices at the other endpoint return to that coordinate, half go to its old neighbor. At most a constant number of $h$-squares commute the transports into that order. The triangle inequality in second norm proves the recurrence without a maximum over all squares in a large box.

For each fixed vertex $x$ and $r$, the probability that $\|f_x^r\|<1/4$ is at most $Cr^2/\beta$. To see this, choose one parent $r$-cube containing $x$. Descend through nested dyadic cubes containing $x$. At mesh $h$, the value at each corner of the current cube is a convex average over paths back to the top corners. Alternatively choose a fixed large integer $j$ and stop first at $k=\max(1,r/2^j)$. On the $k$ grid of the parent cube choose a tree gauge. All links differ from one in second norm by at most $C_j r/\sqrt\beta$ by filling the bounded comparison loops. For the start $b$ the transformed initial values also agree to that accuracy by the top discrepancy bound. Hence after at most $j$ refinements the value at any fixed $k$ vertex differs in second norm by $C_j r/\sqrt\beta$ or less from a convex combination of orthogonal unit vectors (for $r=b$, a single unit vector). The latter norm is at least $1/\sqrt8$. Below $k$ compare successive nearest vertices to $x$ on nested meshes using at most three mesh edges each time. By (4) the total loss in norm is bounded by a deterministic $C2^{-j}$ plus a nonnegative variable of second norm at most $Cr/\sqrt\beta$. For this last separation use the first recurrence before taking norms, expanding into convex weighted sums of square errors plus the bounded initial error $2h/r$. Equivalently apply the second-norm bound to the positive part of each discrepancy beyond $2h/r$. There is no lower stage for $k=1$. Choose $j$ once so $C2^{-j}<(1/\sqrt8-1/4)/2$ and use Markov's inequality.

Use the fields from largest to smallest. At each vertex let $\theta_r$ be a fixed Lipschitz function of $\|f_x^r\|$ equal to zero at and below $1/8$ and $\pi/2$ at and above $1/4$, and between them elsewhere. Use coefficients
$$
 a_r=\sin\theta_r\prod_{v>r}\cos\theta_v,\qquad F_x=\bigoplus_r a_r f^r_x .
$$
Their squares sum to one since $\|f_x^1\|=1$, and $\|F_x\|\ge1/8$. At $r<b$ the event $a_r(x)>0$ requires a failure at $2r$, so its probability is at most $Cr^2/\beta$. A nonzero angle difference along an edge requires a failure at one endpoint on that scale. The expected squared coefficient difference is bounded by the sum of expected squared angle differences by the elementary sine-cosine recursion in DG98 §3. Each angle difference is bounded by $C$ times the edge discrepancy of the corresponding field. For $r<b$ pay the deterministic part $2/r$ only on the failure event, and bound the remaining part by (4) with the deterministic part removed. This costs $CH^2/\beta$ per scale, as does the $b$ scale directly. The same estimate applies to the field changes with coefficients frozen at the first vertex, by the support bound on $a_r$. Thus the expected squared transport error of $F$ is at most $CH^3/\beta$ per edge.

Normalize the coefficient vectors and project by a common vector of independent standard Gaussian quaternions, then normalize each resulting quaternion $v_x$ to unit length and take $g_x=v_x^{-1}$. The projection preserves the squared error bound up to absolute constants. Indeed the pre-normalization squared discrepancy divided by the first squared length bounds the post-normalization squared discrepancy up to factor four. Use Hölder with exponents $3,3/2$, the Gaussian sixth moment with the scale of the discrepancy, and the finite inverse third moment in four dimensions. All operations at a boundary vertex depend only on the common seed and boundary data. This proves (3).

## 2. Two independent samples with one wall

Take $D$ to consist of the two end spatial rows of this strip and the exterior between them on the other arc, excluding temporal links into the strip, including the starting experiment. Use one cube at a time. Given $S$ and $D$ the interiors factor over the cubes because every plaquette containing interior links belongs to just one cube. Keep the actual joint law of $S,D$. In each strictly intermediate spatial row use (3) with a seed independent of the fields. For a fixed seed transform each interior temporal link by the endpoint gauges and leave the **original** spatial rows as integration labels. Conditional on spatial links this is just a product of Haar translations. Use identity gauges at the two pinned end rows. The boundary temporal links in that cube's action are now fixed functions of wall data and seeds. Different cubes may use different frames on their common wall, since the actions are being evaluated separately with that wall fixed.

For the cube's nonwall edges write $\mathcal U_i$ for its transformed spatial row, $\mathcal W_i$ for that row transported into the next frame by its transformed temporal links, and $M_i$ for the sum of the mixed plaquette deficits there. Thus $\|\mathcal W_i-\mathcal U_{i+1}\|^2=2M_i$. With original spatial links and transformed outgoing temporal links making one augmented row, the between-row log interaction, up to unary terms, is $\beta\mathcal W_i\cdot\mathcal U_{i+1}$. Take $F$ to be the two central augmented rows, or any function thereof at fixed wall and seeds. We claim
$$
 E_{S,\mathrm{seeds}}\,
 \|P_{F,D\mid S,\mathrm{seeds}}-
        P_{F\mid S,\mathrm{seeds}}\otimes P_{D\mid S,\mathrm{seeds}}\|_{\rm TV}
 \le p .                                                         \tag{5}
$$
Integrate the other cubes into an exterior weight on $D$. Draw two independent histories given $S$ and the same seeds. Keep the exteriors in their original order. One may include the outgoing interior temporal coordinates at the left endpoint in that ordered pair of exteriors. At each strictly intermediate time condition on the unordered pair of augmented rows. In any measurable reference order the signs of the assignments have the two fixed endpoint signs and nearest-neighbor couplings
$$
 J_i=(\beta/2)\Delta\mathcal W_i\cdot\Delta\mathcal U_{i+1}.
$$
Indeed summing the two interactions splits them into a common term and this coefficient times the two signs' product. All unary weights cancel as in [WG56 §3](wallgauge56.md). Here $\Delta$ means difference between copies. Ties may be randomly ordered. At the right endpoint only the spatial row enters.

Compare a test of $(F,D)$ of range $[0,1]$ with the same test after swapping the two central rows between copies while holding $D$ fixed. Its expectation after swapping is the product expectation by independent sampling. In the sign calculation, the joint law of the two central signs $x,y$ is proportional to
$$
 e^{J_dxy}(1+ax)(1+cy)
$$
where $|a|,|c|$ are the products of $|\tanh J_i|$ on the two outer arms. This follows by summing the chain from the fixed ends one sign at a time. Under simultaneous reversal the variation is at most $C(|a|+|c|)$, by expanding and using $1+ac\tanh J_d\ge 1-|ac|$ when the sum is below $1/2$, and the trivial bound otherwise.

Drop the two outermost bonds incident on end rows. On every remaining arm bond, in the original order,
$$
 |J_i|\le\beta(\|\Delta\mathcal U_{i+1}\|^2+M_i+M'_i),
 \qquad E|J_i|\le C b^3 H^3 .
$$
The absolute value is order invariant, so evaluate the upper bound **before** conditioning on unordered pairs. The first inequality is the triangle inequality and $2ab\le a^2+b^2$. The expectation uses (3), the ordinary first moments of mixed plaquettes and the fact that each copy separately has the original law after the wall average. Each shortened arm has $n-1$ factors. With probability at least $1-Cb^3H^3/\log n$ their mean absolute coupling is at most $(\log n)/4$. On that event concavity of $\log\tanh$ on the positive half line bounds the product by $\exp[-2(n-1)/\sqrt n]$, including zero factors by continuity. This proves (5).

## 3. Information without a factor growing with the coupling

Use the independent common Haar frame of the central seam. Give its values at the wall vertices as extra data independent of $(S,D)$, and give the independent seeds. Write $S^+$ for these enlarged data. At a nonwall edge, in the gauge of (3) on the first central row, the sum signal $A^g$ is the first transformed link plus the second transported back to its frame. It is a function of $F$ and the wall with its seeds. Consequently
$$
 X=\sqrt\beta(A^g-2\mathbf1),\qquad E|X|^2\le C b^3 H^3                 \tag{6}
$$
on the cube's nonwall edges by (3) and the mixed plaquette means. The effective observation in this gauge is $X+N$ with an independent standard normal in at most $12b^3$ coordinates. Adding the known offset back and rotating into the common seam frame is a postprocessing at fixed $S^+$. Interior rotations can be sampled by fresh Haar since multiplying the original independent Haar frames by the inverse gauges preserves conditional product Haar. At boundary vertices the gauges are known given $S^+$. The wall edges of $Z$ require just $S^+$ and independent Gaussian noises. Thus the nonwall observations factor over cubes given $D,S^+$, even though the cube endpoints need not be independent. By the chain rule and data processing,
$$
 I(G;Z\mid S)\le I(D;Z\mid S^+)
          \le\sum_{\rm cubes} I(D;X+N\mid S^+) .
$$
For the first inequality the extra frames and seeds are independent of $G,D$ given $S$. They need not be independent of $Z$.

For each term at fixed $S^+$ let $z$ be the variation of the joint law of $(D,X)$ from the product of its two marginals. Its average is at most $p$ by (5). Decompose the joint law into the common mass $1-z$ with that product and the remaining mass $z$. Give the component flag at cost $h_2(z)$ in nats. The normalized common part has divergence at most $-\log(1-z)$ to the product, bounding its information even after adding noise. On the residual use the Gaussian channel bound
$$
 I(D;X+N\mid\text{residual},S^+)
 \le 6b^3\log(1+E[|X|^2\mid S^+]/(12b^3 z)).
$$
This follows by comparing with a centered Gaussian of optimized scalar variance, padding dimensions with independent noise. Use the limits for zero masses. Multiply by the respective masses and average. Concavity of binary entropy and of the perspective of $\log(1+x)$, with (6), gives at most $C b^3 p\log(eH^3/p)$ per cube (use $h_2(z)\le z\log(e/z)$). There are $V/b^3$ cubes. This proves the first inequality of (1) without a worst-case bound on the amplitude of a rare input.

Finally generate the two surrounding labels at seams $d-(n+1),d+(n+1)$ as in ES100. At each insertion use the two independent Haar frame variables at the seam ends. Their relative gauge recovers the temporal transport. Conditional on the Gaussian label the two linear likelihoods separate into the two endpoint factors. The gauge variables at an outside cut need not be recovered jointly since its own temporal links are excluded from $S$. Thus the two rank-one insertions separate $(S,Z)$ from $G$, so $I(G;S\mid Z)$ is bounded by ES100 (6) with width $n+1$, giving $q$. Both conditional informations can only decrease on adding $U_u$ to the conditioning because it is a bridge from $G$ using independent randomness. Subtraction gives (1). For (2) compare the two predictions using $Z$ and $S$ to that using both, always with $U_w$ retained. By the integrated Gaussian derivative their respective squared distances integrate to $2I(G;S\mid Z,U_u)$ and $2I(G;Z\mid S,U_u)$. Twice the conditional variance of the first prediction given $U_w,S$ is the redraw cost. Projection followed by the squared triangle inequality gives (2).

**Limit and next test.** CP100 (10) now gives $h_B\le CV(u/\beta)^2+I(G;S\mid U_u)+E_b$ at small $u$. The side data are sparse *per layer*. The length of this vertical record diverges and the information in it could still be extensive. Test the common prediction from two translated grids against their separate predictions, keeping their common starting observation. An estimate on their difference alone would still allow a shared phase. One needs a contraction or an upper on the information carried by both grids. The hidden sign of [CR101](critic101.md) shows why such a step needs more than locality and small conditional error. The estimate here is a density estimate. It cannot supply the sublinear physical log heat of [GA30](activation30.md), distinguish a single hidden level from the vacuum, or exclude the massless Bose control on that scale.

[Exact finite checks](wall101.py) and [output](WALL101.txt) test the order-sign elimination and the wall compatibility of the interpolated frames. Independent review of all limits remains open.
