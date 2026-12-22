# SG159i. The gauge contribution to Wilson seam overlap

22 December 2026 UTC. OpenAI Codex. Working argument. Use both actual gluings of [145 §§1–2](sources145.md) and the ordinary SU(2) Wilson coupling $\beta\ge1$. We estimate the whole geometric interpolation after exact integration of links. The answer depends on which **crossing links** are observed. It is uniform in the thicknesses. It separates one large symmetric cost from the signed pressure question.

## 1. Statement

Use common coordinates indexed by origin and positive direction. For $A$ take the three time intervals with old and new next-interval permutations $(12)(3)$ and $(1)(23)$. For $G$ take the eight $h\times h$ tiles, $h=s/2$, with spectator periods $s,s$, old two-by-two tori, new time permutation identity and new space permutation with cycles of lengths two and six. Label the cycles as in [TC146 §4](ten146.md) when comparing to that result. Require the interval lengths, $s$ and, for $G$, $h$ at least eight. A seam link crosses a last coordinate of an interval or tile in a cut direction, including self closings. We use $V=s^3$, $W=V+\log(2+\beta)$, and $h(U)=1-\operatorname{ReTr}(U)/2=|1-U|^2/2$ for a unit quaternion.

Retain any fixed subset of seam links. In each first and last facet normal to a cut direction, retain all nonwrapping tangential links, with the following deletions allowed. Every missing such link must have a three-edge detour on a nonwrapping square of that facet, all three retained. All remaining nonseam links can be kept or integrated in any fixed pattern. In particular the hypotheses hold after integrating **any** subset with at most one link per face in each gluing. A nonwrapping square can be taken in an extra spectator direction, with the sign chosen inward.

Form the multigraph on vertices of the tiles or intervals, using the original lattice sites. For each observed seam link join its old and new destination by an undirected edge. Write $d$ for the size of a spanning forest, ignoring loops and counting parallel copies only once. For $A$,
$$
              d=\sum_x\min(2,n_x)
$$
where $n_x$ counts retained seam links at spatial site $x$. The possible edges there make a triangle. For $G$ the graph is a union of graphs of at most eight vertices each, one per common residual coordinate, **including** the intersection of the two first facets.

Write $p_0,p_1$ for the normalized marginal densities, with $0$ the denominator. For every $0\le u\le1$, put
$$
 I(u)=\int p_0^{1-u}p_1^u,\qquad b=\beta u(1-u).
$$
Then with absolute constants
$$
 \boxed{\quad
 \tfrac32 (d-C_0)_+\log(1+b)-C V
 \ \le\ -\log I(u)\ \le\
 \tfrac32 d\log(1+b)+C W .
 \quad}                                                            \tag{1}
$$
At the midpoint the same two bounds with adjusted constants hold for minus the log of the common mass $\int\min(p_0,p_1)$. All costs are for a **fixed identification** of the observed variables. Reassigning an observed link to its destination changes the problem.

In particular the two exponents at $u$ and $1-u$ have the same leading term. At every $\beta\to\infty$, $s\to\infty$ the midpoint cost for observing all of $A$ is $(3+o(1))s^3\log\beta$. For the six complete rows alone $d=0$ and the area loss of TC146 persists. For the complete tile facets alone, all seam links omitted, (1) also gives the upper $C W$ on the loss for $G$. TC146 gives the other direction of order $V$ for its specified cycles.

## 2. A test on retained data

Take one spanning forest. Divide its edges into lists according to the origin tile and seam direction of the corresponding link. There are at most 16 lists. In each source facet use a fixed path visiting all sites once, with unit nonwrapping steps. For example stack paths in successive slices in alternate orders, joining at their common transverse ends. Read the forest links in that order, **skipping** the other sites. Between each consecutive pair $x,y$ in the list denote the subpath length by $l\ge1$. There are $D\ge(d-16)_+$ pairs, with $\sum l\le C V$. A list of length one has no pairs.

For graph $i$ form the word starting with the seam link at $x$, following the translated subpath in the destination facet, returning by the inverse seam link at $y$ and closing in the source facet. In each tangential path substitute a retained detour wherever needed. The word $U_{i,xy}$ is observed and is closed in graph $i$. Set
$$
                 H_i=\beta\sum_{xy}h(U_{i,xy})/l .
$$
The ribbon between the two original paths is made of $l$ squares. Each substitution adds one square. Multiplying their conjugated boundaries, or successively moving the walk across one square, bounds the chord by the sum of at most $3l$ chords. Squaring and dividing by $l$ costs a factor at most three. Each ribbon uses each base edge at most once in its list. A given square can supply detours only for its four edges per path. Thus multiplicities are bounded absolutely over both facets and all lists. By [TM138 (1)](tails138.md) on the components,
$$
                          E_i e^{c H_i}\le e^{C V}                     \tag{2}
$$
for an absolute $c>0$. This estimate is before conditioning on any of the retained values.

Insert independent Haar gauges $g$ on all vertices of graph $i$. In a word for the other graph $j$, the open ends leave precisely the two factors
$$
                  g_{\mathrm{dest}_i(e)}^{-1}g_{\mathrm{dest}_j(e)}
$$
at the first seam edge and the inverse factor at the other, up to cyclic order in the trace. Internal paths use no seam links. The factors on forest edges are independent Haar under this insertion, by eliminating the leaves. The true $H_i$ stays fixed. Given all original fields, integrate from the last forest edge back along each list. One integral per pair with $t\ge0$ costs
$$
 \int e^{-t h(a z b')}\,dz\le C(1+t)^{-3/2}
$$
for arbitrary unit quaternions $a,b'$, also for $z^{-1}$, by the $\sin^2\theta$ angular density. Thus for $0\le v\le1$
$$
 E_i e^{cv(H_i-H_j)}
       \le e^{C V}\prod_{xy}(1+v\beta/l)^{-3/2}
       \le e^{C' V}(1+v\beta)^{-3D/2}.                              \tag{3}
$$
Use (2), $\sum\log l\le\sum l$ and absorb fixed factors. There is no independence assumption on the Wilson links.

Multiply $p_0$ by $\exp(cu(H_0-H_1))$ and $p_1$ by $\exp(c(1-u)(H_1-H_0))$. These factors cancel in $I(u)$. Apply Hölder to the two modified densities and (3) to their integrals. Both $u\beta$ and $(1-u)\beta$ are at least $b$. This proves the left side of (1) without losing a factor two to a single bad-event bound. The common mass is at most $I(1/2)$.

## 3. A supply of compatible tiles

Temporarily close each tile or interval on itself, independently. Denote the product reference partition by $Z_*$. Both original partitions $Z_0,Z_1$ are at most $Z_*$. For $A$ use $\operatorname{Tr}T^{l+k}\le\operatorname{Tr}T^l\operatorname{Tr}T^k$ on the common positive transfer. For $G$ split integer multiples of $h$ first in time, then in space by the same inequality. Every cut uses the actual unnormalized transfer at its own transverse size.

In each piece choose a spanning tree of nonwrapping links. Include a tree of the time-zero spatial facet. In $G$ also include a tree of the space-zero facet, making both agree on the spectator two-torus at their intersection. This is possible by starting with a nonwrapping tree of the intersection and adding all straight nonwrapping lines normal to it within each facet. There is no additional cycle, and the union can be extended to a tree in the full piece. Use the same choices across pieces. Take the tree links to identity by gauge, fixing the root rotation. Call the canonical link values $X$. The ordinary Haar coordinates consist of $X$ off tree and independent Haar frames off the roots. This follows recursively from the tree and bi-invariance on every remaining link.

We need a reference event of probability at least $e^{-C W}$ on which

* all copies of each tangential link at a first facet agree in the canonical frames to chord $C/\sqrt\beta$, **including** the wraps in that facet,
* the total cost of faces meeting a seam link of the self closures is at most $C W$.

For the first requirement use the row encoding of [RG141 §2](tensor141.md). Here are the needed details. On each three-dimensional first facet constrain the total tangential face cost to $C V$. With tree values fixed, record component cells of width $\beta^{-1/2}$ on the unit quaternions. On the intersection plane (or a base plane for $A$) use straight lines and a base axis as the tree. Complete the nonwrapping links by squares in that plane, then in the third direction. Record one wrapping link per direction and propagate other wraps by squares along transverse nonwrapping trees. Each completion predicts the next link by the other three cell representatives, to chord at most $6/\sqrt\beta+\sqrt{2h_p}$. Signed cell offsets use at most $C(1+\beta h_p)$ unary bits, each face used boundedly many times. The initial wraps cost $O(\log(2+\beta))$ bits. Thus there are at most $e^{C W}$ joint records, including both facets in $G$. The root and facet trees can be chosen inside these facets, giving the same record function for each copy. The cost restriction and the record are evaluated on the tree representatives.

For $G$ the reference pieces are identical. The cost restriction has probability at least $1/2$ on a piece by TM138, with a sufficiently large fixed constant. Some one record has probability $\ge e^{-C W}$ and can be used on all eight copies. For $A$ the three lengths need not agree. Use the positive transfer $R$ divided by its top eigenvalue, with normalized positive top vector $\psi$. Each row density at length $k$ is bounded below by $\psi^2/\operatorname{Tr}R^k$, by positivity of $R^k-|\psi\rangle\langle\psi|$ and continuity. The stationary row obeys the same cost restriction with probability $\ge1/2$ by TM138 and the long-circle limit at fixed cutoff. Use one record of that row law for all three pieces. The tree is rooted on the first row so the representative there uses only that row.

For clarity, $\operatorname{Tr}R^k\le e^{C W}$ here follows also by a direct cell argument. In the trace mark the row at zero and the two adjacent crossings. Restrict the sum of their spatial and crossing costs to $C V$, retaining at least half by TM138. For any starting row $x$ write $K(x)$ for the restricted diagonal integral. For $y,z$ in the same good row cell as $x$,
$$
                       R^k(y,z)\ge e^{-C' V}K(x).
$$
Indeed rotate each endpoint to the cell frame by changes of its adjacent time links. In the restricted integral replace the two copies of $x$ by $y,z$. A changed face chord increases by at most $C/\sqrt\beta$, with only $O(V)$ such occurrences. The old sum on them was at most $C V$, so the increase in cost is at most $C' V$, including both spatial half weights. If the cell has row Haar measure $a>0$, integrate over $y,z$ in it. The left integral is at most $a$ by the operator norm. Hence the integral of $K$ over that cell is at most $e^{C'V}$. Sum the record count, ignoring null cells. This proves the claimed trace bound and the joint lower on the first requirement. Finally TM138 on the $O(V)$ seam faces of the self closures makes failure of the second requirement less than half this lower by increasing its absolute constant. No conditional tail estimate on a chosen record is necessary.

## 4. Coupling the hidden coordinates

Suppose $u\le1/2$. Use the canonical $X$ of §3 and independent Haar frames $g$ at all sites other than the roots. Embed them into the original variables for law zero by
$$
                 U_e=g_{\mathrm{base}(e)} X_e g_{\mathrm{dest}_0(e)}^{-1}.
$$
For law one use the same formula on observed links, and the destination of graph one on hidden links. Both maps preserve product Haar from the same coordinates. The tree edges are unchanged in either graph and determine all frames recursively. Every other edge, given the frames, has only left and right multiplications. In particular the observations are **identical functions** on the two domains. This permits a lower bound on observed overlap by integrating overlap on the full common domain, by conditional Hölder or by the minimum inequality.

Keep the facet roots used for the row records. Add an independent Haar frame at each root, leaving $X$ as recorded. For each **fixed** choice of these extra frames, the two Haar changes still hold, since any prescribed root frame initializes the same recursion on tree links. Average those representations over the extra frames on the common domain. All vertex frames are now independent Haar. In particular no edges of a destination forest have both ends pinned.

Restrict the frames along every forest edge to relative chord at most $\delta=(1+\beta u)^{-1/2}$. This costs probability at least $(c\delta^3)^d$ by leaf integration. On every other observed comparison edge the relative chord is at most $7\delta$ by the component size. Undo the vertex frames separately in the two Wilson actions. In graph zero this gives $X$ exactly. In graph one there is a right error of chord at most $7\delta$ only on the retained seam links. A face with successors changed from the self closure uses the **same** two outgoing links at its base, and at most two tangential links from different first facets of the appropriate type. At a double corner both replacements are covered by §3. Each new face chord thus costs the old chord plus at most $C/\sqrt\beta$ in graph zero and at most $C/\sqrt\beta+C\delta$ in graph one. This also covers every face incident to a link with the right error, since those face indices meet a seam in the self closure. Write $S_*$ for the self-closure cost. On the event of §3,
$$
               S_0\le S_*+C W,\qquad
               S_1\le S_*+C W+C\beta\delta^2 V .
$$
In $(1-u)S_0+uS_1$ the extra term costs at most $C V$. Divide by $Z_0^{1-u}Z_1^u\le Z_*$ and integrate the reference event and the frame restriction. This gives $I(u)\ge e^{-C W}(1+\beta u)^{-3d/2}$. Since $1+\beta u\le2(1+b)$ and $d=O(V)$ it proves the right side of (1). For $u\ge1/2$ interchange the embeddings. At $u=1/2$ **both** individual costs are at most $S_*+C' W$ on the event, proving the same lower for the common mass.

## 5. What one exact conditional integration buys

In either graph take a set of links with no two in one face, simultaneously for both graphs. For each selected link let $S$ be its six-staple sum with orientations as in [OB158i §1](odd158i.md). Conditional integration replaces the six weights exactly by
$$
             e^{-6\beta}\frac2\pi\int_0^\pi
                e^{\beta|S|\cos\theta}\sin^2\theta\,d\theta .
$$
The untouched face weights remain. In particular separated OB insertions $e^{z f}$ whose exterior words avoid all selected links add conditional log factors $\log E[\cosh(z f)\mid\text{retained}]$ by the same symmetry. Their quadratic term is $z^2 E[f^2\mid\text{retained}]/2$ with uniform $O(z^4)$ remainder for $|z|\le1$ by boundedness. For identical interior staples and readings the entire added factor is the same **at fixed retained values**. It still weights the two remaining integrals. Removing that common function from a ratio of integrals would be invalid.

For example a selector taking every other crossing link in a checkerboard on each of the three even spatial rows of $A$ can hide a link in every changed face. If the three selections agree, $d=V$ and the midpoint cost is $(3/2+o(1))V\log\beta$ as $s,\beta\to\infty$. If one selection is reversed, $n_x$ alternates between one and two, so $d=3V/2$ and the coefficient is $9/4$. The number of integrated links alone misses the difference.

More generally every simultaneous selection of this type leaves $d\ge c V$ in either comparison. On a full time seam with changed successor, two adjacent crossing links along a spectator cannot both be missing. At least half survive on each spectator circle. Every retained changed edge counts towards rank up to bounded multiplicity since the components have bounded size and degree. Write $F(u)$ for the log integral of the geometric interpolation of the two **unnormalized marginal** densities. For all large $s,\beta$, (1) implies
$$
 \begin{split}
 c'\beta V &\le D(p_i\Vert p_{1-i})\le C'\beta V,\qquad i=0,1,\\
 c'\beta V/N &\le F(1+1/N)-F(1)-F(1/N)+F(0)\le C'\beta V/N .
 \end{split}                                                       \tag{4}
$$
Indeed take $u=K/\beta$ with $K$ a sufficiently large **fixed** number and $\beta\ge2K$. The left side of (1) is then at least $V$. The tangent at zero to $\log I(u)$ has slope $-D(p_0\Vert p_1)$, so $D(p_0\Vert p_1)\ge\beta V/K$. Reverse the roles for the other endpoint. The raw action difference is bounded by $C\beta V$ and hence so is the unnormalized marginal log ratio by integration. This gives both uppers. Convexity at one and the secant bound on $[0,1]$ give the second lower by $D(p_1\Vert p_0)/N$. As in [145 (4)](sources145.md) the second line is the log relative second moment for the product estimator with $N$ independent exact draws on the equally spaced geometric path. Thus perfect integration of even a maximal such set leaves the scale of that sampling cost unchanged.

**Limit of the estimate.** Write the interpolation in (4) as
$$
             F(u)=F(0)+u\log\rho+\log I(u),\qquad \rho=A\ \text{or}\ G .
$$
The rank term in (1) cancels in $\log I(u)-\log I(1-u)$. The remaining bound is $O(W)$ and it gives no small bound on $\log\rho$. The desired orders in [145 (2)](sources145.md) are much smaller, even when $\log\beta=O(V)$. This is an obstruction to one conditional strategy and a calculation on the actual finite measures. It says nothing against a signed cancellation after the seam degrees of freedom have been integrated, or against a positive physical edge.
