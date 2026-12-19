# LO96. Local trace increments at fixed coupling, including joins of observed components

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open.

This estimate uses **no weak-coupling window**. Use a spatial row $Y$ on the ordinary Wilson circle, $R$ the two distant spatial rows, $0<\beta<\infty$, $V=s^3$. For the transported forward row use its joint law with $R$ as in [PC96 §1](percolation96.md). There is **no** simultaneous Gaussian observation in this statement. This is the $h=0$ endpoint. It suffices for upper bounds on the clean information since
$$
          -q_{d+1}\le I(Y;R)-I(X;R)\le q_d
$$
by IC94 §2 and the independence of the intervening frame given $Y,R$.

Partition the spatial torus into boxes with side lengths in $[m,2m]$, $2\le m\le s/2$. A seam is an edge between boxes. For each edge $e$ let $M_v^{(-e)}$ be the independent reveal list at probability $v$ on all other edges, with flags. For an internal $e$ build the following **finite vector** $T_e$ using only the reported edges of its box and the new edge $e$. Choose a deterministic rooted spanning tree of each resulting component. Take fundamental loops based at the root and all half traces of words of one, two or three of these loops in each component. At a seam use a constant. Every word has length at most $C m^3$. The list can be padded according to the flags. Then for every Borel $J\subset[0,1]$,
$$
 \boxed{\quad 0\le\int_J\sum_e
    \left[I(R;Y_e\mid M_v^{(-e)})-I(R;T_e\mid M_v^{(-e)})\right]\,dv
                \le C V\log(2+\beta)/m .\quad}                    \tag{1}
$$
The **conditioning** still includes all earlier observations throughout space. The replacement of the new reading by local gauge invariants has a surface cost even under this conditioning. In particular, the bound is uniform in the length of the time circle. The argument gives a deterministic exceptional-edge count for every exposure order.

## 1. What an edge joining two components can reveal

For a fixed graph $G$ of revealed edges on the vertices, let $K_G$ be the group of vertex gauges fixing those readings. On each connected component a fixing gauge is determined by its value at the root, propagated along the spanning tree. Its root value must commute with every fundamental holonomy. For generic readings these allowed groups are SU(2), a maximal circle, or the center $\{\pm1\}$ according as the number of independent cycles is zero, one, or at least two. To verify this, the imaginary parts transform by ordinary proper rotations. A nonzero axis leaves a circle in SU(2) and two nonparallel axes leave the center. The exceptional cases are Haar-null by the free chords in tree gauge. This holds simultaneously for all subgraphs at finite size by absolute continuity.

At fixed earlier readings $K_G$ acts on a new quaternion $u$ by the two endpoint gauges. Both its conditional law and that conditional also on $R$ are invariant under this action. Indeed gauge changes at the observed time fix $R$, and the strictly positive continuous joint density is invariant pointwise. Integrating unobserved links gives the same invariance for each marginal. If two new quaternions are on the same orbit, the likelihood ratio for $R$ is identical there.

The trace vector above distinguishes the gauge orbits of the augmented graph. In tree gauge the real parts and pairwise dot products of the imaginary vectors follow from words of lengths one and two, and the scalar triple products follow from words of length three by quaternion multiplication. Equal Gram data give an isometry on the span. In dimension three the triple products fix orientation, and in smaller dimension one may choose a proper extension. Every proper rotation is conjugation by a unit quaternion. Undo tree gauge. Thus with the old readings fixed, equality of the local trace vector is exactly orbit equivalence for the old **local** stabilizer on the new link.

It is generally false that a joining edge carries no information just because it creates no new graph cycle. For example with a loop at each endpoint having nonzero imaginary part, the trace of the first times the conjugate of the second by $u$ can vary with $u$. With two independent loops on each side the remaining freedom may be only $u\mapsto\pm u$. This is a statement about available invariants, not a claim that every such invariant correlates with $R$.

## 2. Counting the occasions where the rest of the graph matters

For a component $C$ let $s(C)$ be the generic stabilizer dimension $3,1,0$ above. Include isolated vertices, and let $n$ be the number of vertices. Put
$$
 r(G)=3|G|-3n+\sum_C s(C),\qquad
 a(G)=|G|-n+\#\{C\},\qquad D(G)=r(G)+a(G),
$$
where $|G|$ counts edges. Both $r,a$ vanish on the empty graph. At an addition the change of $r$ is three minus the generic dimension of the orbit of $u$ under $K_G$. This follows by subtracting the stabilizer dimensions before and after fixing $u$. The change of $a$ is one for endpoints already connected and zero otherwise. Each increment is nonnegative and **nondecreasing under inclusion of the earlier graph**. Indeed the fixing group can only shrink, hence so does its orbit, and connectivity persists. This comparison can be made on a simultaneous generic realization. Each increment of $D$ is at most four.

Suppose the $D$ increments are equal for the local and full earlier graph at an internal edge. Then connectivity agrees and the two orbit dimensions agree. In this SU(2) setting the orbits themselves agree for generic $u$:

* For endpoints already connected, transport along a local path to reduce to conjugation by the root group. Generic orbit dimensions are respectively $2,1,0$ for the three group types. A contained group of the same type coincides with the original one.
* For disconnected endpoints the two groups act independently. If either is full, the orbit is the whole sphere. Otherwise circle-circle, circle-center and center-center give dimensions $2,1,0$. For two circles the infinitesimal axes are independent except on the null set where $u$ aligns them. Containment with equal dimension preserves each of these types and the endpoint groups themselves. In particular the two-point center-center orbit cannot silently become a singleton. It is for this point that the connectivity counter $a$ was included.

Equivalently one may use the whole internal graph with all seams suppressed in place of the local earlier graph, since unrelated components do not act on $u$. By §1, whenever the increments agree the two informations in (1) coincide at this mask. All orbit statements can be restricted to generic readings, since the conditional densities have no singular part. The trace maps on compact groups give measurable orbit tests.

For a deterministic order sum the full $D$ increments minus the internal increments, putting zero on the internal side for seam additions. The differences are nonnegative integers and sum to
$$
          D(\text{full graph})-D(\text{all internal edges})
                              \le4\,\#\{\text{seams}\}.
$$
Hence at most $5\,\#\{\text{seams}\}$ additions, including the seams themselves, need any additional information beyond $T_e$. For each such addition the upper is $C\log(2+\beta)$ by comparing the conditional single-link density to Haar as in TH96 §1. Finally use independent continuous uniform priorities, exposing edges in increasing order. Conditional on the priority of $e$ being $v$, its earlier data have the stated mask law. Restricting to priorities in $J$ cannot increase the count. Since there are at most $3V/m$ seams this proves (1).

## 3. The remaining problem

Taking $J=[0,1]$ the integral of the first term alone is $I(R;Y)$. Hence at fixed $\beta$ a positive residual would require a nonvanishing integrated prediction gain on bounded trace lists in a **fixed** finite box size, with the full random earlier data supplied. More precisely choose $m$ so the right side of (1) divided by $V$ is less than half a putative positive lower. One can then retain a single local pattern by finite pigeonholing along a subsequence, using translation and the finitely many box sizes and positions. The same conclusion for the clean row $X$ follows directly by using it as $Y$. The estimate does not delete the exterior from the conditioning, nor infer a physical rate. It separates loss from gauge alignment across boxes from the unresolved prediction using observations outside them.
