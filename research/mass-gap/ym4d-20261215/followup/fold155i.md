# CF155i. A Wilson filling with a whole row prescribed

22 December 2026 UTC. OpenAI Codex. Working proof. Input is the ordinary cubical filling of [BG107 §2](bulk107.md), including its thin version in §3. The construction here is deterministic. It replaces the flat auxiliary hemisphere of [RH108 §2](hole108.md) by a hemisphere of a different field. Its use for two random completions is in [RC155i](replica155i.md).

## 1. Prescribing the disk

Write $Q=[-l,l]^4$, $D=Q\cap\{t=0\}$, $\Sigma=\partial Q$ on the integer lattice. All boundaries carry tangential edges and squares. Use $SU(2)$ edges with reversed edge the inverse, and $h_p=|1-U_p|^2/2$ in unit quaternions. Write $H_l$ for the sum on all squares of $Q$ and $Y_l$ for the surface sum. Let $A$ be any field on $Q$ and $B$ any field on $\Sigma$ which agrees with $A$ on $\partial D$. There exists a field $V$ with
$$
 V|_D=A|_D,\qquad V|_\Sigma=B,\qquad
 H_l(V)\le C H_l(A)+C l\big(Y_l(A)+Y_l(B)\big).                    \tag{1}
$$
For $0<\delta\le1/100$, $l\ge2/\delta$ another such field satisfies
$$
 H_l(V)\le C H_l(A)+C\delta l\big(Y_l(A)+Y_l(B)\big)+C\delta^{-3}.   \tag{2}
$$
All $C$ are absolute. In particular we have no $l$ multiplying the action on the disk. Taking the disk itself as the base of a boundary estimate would charge just such a factor. This matters for a rough row.

Construct the upper half first. Take a copy $M$ of the closed upper half with field $A$. Its upper boundary $S$ means the top and vertical sides, including the rim but excluding the open base. Take a second, **full** cube $F$ with upper boundary $B$ and lower boundary the reflection of $A|_S$. The rim data agree. Their combined face cost is at most $Y_l(A)+Y_l(B)$. Fill $F$ by BG107 (4) for (1) or the thin taper there for (2). In the latter use $L=\lfloor\delta l\rfloor$ and $L^{-2}z^2\le z^4+L^{-4}$ in the taper estimate together with the fourth sum $\le C Y$ there. No gauge change at the end is left on the boundary. Identify $S$ in $M$ with its reflection in $F$. The fields agree exactly on the identified links. The exposed pieces are the base of $M$ and the upper boundary of $F$.

## 2. Fitting the two pieces into a half cube

Here are details ensuring bounded action cost under this change of geometry. First use real polytopes scaled to $l=1$. Split $[-1,1]^3\times[0,1]$ by the graph
$$
                  t=(1-\|x\|_\infty)/2 .
$$
Send $M$ to the part below the graph, keeping the base fixed, and $F$ to the part above it, keeping the upper boundary fixed. On $S$ the common map, using the $M$ coordinates, is
$$
 (x,t)\mapsto (y,(1-\|y\|_\infty)/2),\qquad y=x/(1+t).              \tag{3}
$$
It is identity on the rim. Its inverse on the graph has $t=1/\max(1/2,\|y\|_\infty)-1$, $x=(1+t)y$. Thus both directions are Lipschitz.

Extend the specified boundary maps along radii, linearly in the fraction of each radius. Take the centers of $M,F$ to $(0,1/4),(0,3/4)$ respectively, writing spatial zero first. These maps and inverses are uniformly Lipschitz. To verify this, the lower piece is an intersection of the box with finitely many half spaces and contains a ball about its indicated point. The upper piece is the **union** of the box cut by each of $t\ge(1\pm x_i)/2$ separately. Every one of these convex pieces contains a fixed ball about $(0,3/4)$. For a polytope about such a center the reciprocal radial length on unit directions is a maximum of finitely many linear forms with bounded coefficients, bounded away from zero. Take the minimum for the union. Radial parametrizations by the sphere are therefore bi-Lipschitz. The maps on boundaries are bi-Lipschitz also across the joins. One way to see this is to use the sphere parametrizations and subdivide a shorter great-circle arc at the finitely many face changes. The graph faces and the faces fixed pointwise are planar pieces. On each piece the displayed maps or their inverses have bounded Lipschitz constant, and subdivisions on a seam use the same values. Finally the distance of two points at radius fractions $a,b$ is comparable to $|a-b|+\min(a,b)\,d_{\rm ang}$, where $d_{\rm ang}$ is the distance between directions on the unit sphere. This follows first for the unit ball from the squared distance formula and then for a Lipschitz radial length bounded above and below by positive constants. This proves the assertion. Dilating to $l$ preserves the constants.

## 3. Lattice pullback

Send each lattice vertex back by these inverses and round to a nearest lattice vertex in the corresponding rectangle. On the interface use a nearest vertex of $S$ and its reflected copy. The rounding distance is bounded. On either exposed boundary take the exact given vertices and for each exposed edge take the actual edge in its chart, consistently at the rim. For all other edges with endpoints in one closed piece join the chosen vertices by a shortest coordinate path inside that chart. For endpoints in different pieces, pick a point of the interface on the segment, round its antecedent in $S$ as above and use one coordinate path in each chart. All lengths are bounded by an absolute constant by the inverse Lipschitz bounds, even if a segment meets the graph more than once. Use reversed paths on reversal. The assigned link is the path product.

An elementary square maps to a loop of bounded length. In one chart it fills by boundedly many squares in its coordinate bounding box, by exchanging consecutive coordinate steps and cancelling inverses. If it visits both charts, cut at changes of chart. Join the endpoints of each excursion in $M$ along $S$ by a bounded path. Indeed for two nearby points on the same face use that face, and on incident faces go first to their common face by changing the other fixed coordinate. Opposite faces within bounded distance require only bounded $l$. Fill each resulting loop in $M$ and the remaining loop in $F$, where the joining paths have identical transporters. This covers also chart changes along the rim. By bi-invariance the chord of the original loop is at most the sum of the filling chords, since the words differ by conjugates of square words. Squaring costs only a bounded factor.

Every filling square stays a bounded distance in its chart from a path vertex or interface join of the original loop. Its image in the physical half cube is thus at bounded distance from the original elementary square, by the forward Lipschitz bounds and the rounding estimate. Hence each chart square is charged a bounded number of times, including charges across the interface. The total cost is at most $C(H_M(A)+H_F)$, with $H_M$ the half-cube sum and $H_F$ the action of the filled full cube. Reflect the construction for the bottom half, using the bottom of $A$. The two fields agree on $D$, and every square belongs to a closed half. This proves (1) and (2).

The argument requires exact agreement on the rim. It changes no variable of the Wilson integral by a many-to-one map. It produces only a trial configuration for a lower bound on a normalizer. Independent review of the discrete pullback and the cubical input is requested.
