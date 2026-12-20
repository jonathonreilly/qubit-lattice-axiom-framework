# HW114i. Nested trees and an enlarged range for the full spectrum

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [MP114i](planes114i.md) 134b6de93, [PC114i](patch114i.md) 44fb6e626 and [LR114i](likelihood114i.md) 86a5664b4. Independent verification open.

## 1. Statement

The conclusions of [RR114i (1)–(5)](rare114i.md), [SP114i §§1–4](spectrum114i.md) and [CX114i (1)–(4)](crossing114i.md) hold throughout
$$
        m\to\infty,\qquad
        \frac{\lambda}{m^4\log^2(2m)}\to\infty,\qquad
        \lambda=\sqrt\beta .                                    \tag{1}
$$
For example one may take $m\le\beta^{1/8-\epsilon}$ for any fixed $0<\epsilon<1/8$. The laws are the stationary Wilson Gibbs laws used in MP114i. This result uses a specific tree family in the proof of the comparison. The Wilson readings themselves can be arbitrary as in SP114i (1). There is no hypothesis on existence of a last crossing. If MA57's growing last crossing at its specified levels exists on such laws, (1) cannot hold on any subsequence of those crossings.

Choose an integer patch scale $r$ with $r/m\to\infty$, $r\le m\log(2m)+1$ and $\lambda/(r^4\log^2(2r))\to\infty$, possible by taking the factor above $m$ sufficiently slow. We prove [PC114i (1)](patch114i.md) with this $r$ for the trees below. The error $e^{-cr^4}$ is retained. Ordinary probability convergence alone would lose unrestricted raw second norms.

## 2. Tree geometry and a deterministic chord bound

In the patch of radius $8r$ partition each vertex interval into a bounded number of subintervals, allowing singletons. This gives a rectangular grid of disjoint vertex sets. Use singleton cuts at the endpoints of each prescribed coordinate interval. Thus one may specify the whole patch surface, an enclosing cube, and inside it a bounded number of disjoint smaller cubes or cubical surfaces, including the nested pair of RR114i. Use only connected records and nested or vertex-disjoint prescriptions. Full cubes and pure surfaces are unions of cells.

Within a rectangular cell intersect it with a nested axis-aligned dyadic grid up to a scale comparable to $r$ that contains it. In each parent connect the nonempty child trees by a spanning tree of nearest-neighbor links between the children. Their adjacency graph is connected and has at most sixteen vertices. Use a corner of the rectangle as dyadic origin, with the same grid for all four coordinates within it. Connect the finished cells by a tree respecting the prescribed subtrees. This is possible by first connecting the cells of each smallest prescribed record, then contracting it inside the next one and continuing. At the end include the pure patch surface tree before connecting the entire patch. One can keep a chosen internal tree of each smaller cubical record unchanged under translation and reflection. For example use a single dyadic tree in each such cube, even when cuts for a disjoint cube would pass through it. In that case **replace** all its cells by the one cube before taking the cell adjacency tree. The coarse partition still has bounded size. Each rectangle or cube may choose its own dyadic origin and reflected coordinate directions.

Here is a common scale assignment that also works with these different grids. For each coordinate step across a pair of consecutive integer levels take the largest dyadic parent side needed to join those levels in any of the finitely many grids where both occur inside the corresponding intervals. Assign top scale $R\asymp r$ (a common power of two) at **every** coarse interval boundary of any piece, including replaced cells. Use at least scale one. All parallel edges at this same step use that same number $h$. For each dyadic $h$ at most $C r/h$ steps per axis have assigned scale $h$, by counting dyadic half cuts in each interval. For a plaquette with two step scales $h,k$ there are at most $C r^4/(h k)$ such plaquettes.

The tree path joining the endpoints of an edge of scale $h$ has length $\le C h$. In a dyadic parent of side $l$ the diameter bound follows from $D(l)\le2D(l/2)+15$ when the children are joined by edges **at the common middle corners**. More explicitly the children all contain their respective nearest vertex to the split center, one per child, forming a connected elementary grid (use the nearest endpoint on an unsplit truncated axis). Join these vertices only. Intermediate children on a route thus contribute no internal path. This convention is used at every split. On the top graph of bounded size the diameter is $O(r)$. Moreover any simple tree path has at most $C b$ edges meeting any ball of radius $1\le b\le r$. Indeed in each rectangle only boundedly many dyadic cells at side between $b$ and $2b$ meet the ball enlarged by one. Each subtree is connected, so a path visits it in one segment, of length at most $C b$. Count the entering and leaving links as well. Small rectangles can be taken whole.

Use the logs $X$, additive curl $F$, four-coordinate differences $Z$ and scaled action norm $W=\|Z\|_2$ of PC114i. Put $B=\max_e |X_e|/\sqrt{h_e}$. For any surface data and any interior filling in this tree section,
$$
             B\le C W,\qquad
             B\le C\|F\|_2\quad\text{in the additive section}.     \tag{2}
$$
For the first inequality consider the chord loop of an edge of scale $h$. Cone it to a uniformly random vertex of the whole patch. From each loop vertex $x$ to this target $z$ take the rounded segment at $N\asymp r$ steps. Connect consecutive samples by short coordinate paths, and connect corresponding samples for adjacent vertices likewise. Each small strip boundary fills by boundedly many squares near its samples inside the box, by coordinate interchanges. The initial connector is the given loop edge. The final connector is trivial. Thus the chord of the holonomy is bounded by the sum of the plaquette chords in these strips. This follows by multiplying the little loops with the appropriate conjugations or telescoping transports, with no commutativity assumption.

At index $l\ge1$ a square with base $y$ can occur for a fraction at most $C l^{-4}$ of targets, since $z$ must lie in a box of side $O(r/l)$, and only when $|x-y|\le C l$. Including the initial step, the expected multiplicity per loop edge is bounded by $C(1+|x-y|)^{-3}$. The convolution of this majorant with itself in four dimensions is at most $C(1+|x-x'|)^{-2}$, by summing near either endpoint, then in doubled shells outside the separation. The linear ball count on the loop shows the sum of the latter kernel over $x'$ is bounded uniformly in $x$. Hence the second norm of the expected total multiplicities is $\le C\sqrt h$. Average the chord bound, apply Cauchy against $W$, then compare angle to chord. The same argument for sums on the additive loops proves the other assertion. In particular for every edge $X_e/\sqrt{h_e}$ is a linear functional of $F$ with a deterministic scalar face list of second norm $\le C$, acting identically on the three colors. One may use the expected **signed** fillings.

## 3. Why two opposite long links cost less

On $W\le K' r^2$ use (2) to put every link in a small chart since $\sqrt r B/\lambda=o(1)$. For a face write $h\ge k$ for its two step scales and $w_p=|Z_p|$. The error satisfies
$$
 |Z_p-F_p|\le \frac{C\sqrt h\,B}{\lambda}
                              (w_p+\sqrt k\, B).                  \tag{3}
$$
Here $F$ is included as an imaginary quaternion. To see this, start the oriented product on one long edge, writing the four scaled logs in order $x,y,-z,-v$, with $y,v$ on the short pair. With the usual base, if the shorter edge comes first, use instead $y,x,-v,-z$ with the corresponding signs. In either order $|x-z|\le C(w_p+|y|+|v|)$ by the chord triangle inequality and the local Lipschitz logarithm. The scaled product difference minus its linear part vanishes at $z=x,y=v=0$. Its first derivatives have norm $\le C\sqrt h B/\lambda$ throughout the intervening segment by Taylor's theorem. This proves (3). In the additive section one can instead put $w_p=|F_p|$ on the right by the ordinary sum. Counting the pairs of scales gives
$$
 \|Z-F\|_2\le C\lambda^{-1}
       \big(\sqrt r B W+r^2\log(2r) B^2\big),                      \tag{4}
$$
or with $\|F\|_2$ for $W$ in the reverse direction. The count uses $\sum_p h k\le C r^4\log^2(2r)$. Estimating individual large logs to second order before taking the plaquette would lose this bound.

Keep the good exteriors of PC114i §4, defined by the conditional probability of $W\le K r^2$. As there the omitted exterior mass is at most $e^{-cr^4}$ by LR114i (2). On these exteriors a witness and (2),(4) give $\|F_0\|_2\le C r^2$ in the notation of PC114i (3). The conditional Gaussian then satisfies $\|F\|_2\le C' r^2$ off mass $e^{-cr^4}$. By (2),(4) in the additive direction these coordinates are principal and $W\le K' r^2$ after fixed enlargement of $K'$. Conversely $\|F\|_2\le C_{K'}r^2$ on this latter set. Here $r^6\log(2r)/\lambda=o(r^2)$. Thus the common set $\mathcal B$ and the two exponentially small conditional errors of PC114i §4 hold.

## 4. The actual boundary shift and the density

In the true law on $\mathcal B$, replace $F$ by the imaginary parts of the plaquettes transported as in MP114i for each of the six orientations, one temporal direction per orientation. Choose the initial point of the temporal root line common to the patch, using simple lower-row paths. Express their values in its frame. Up to a common rotation per orientation the error in second norm is at most
$$
        \mathcal E=C\lambda^{-1}
               (r^{3/2}B W+r^2\log(2r)B^2)=o(1)B .                \tag{5}
$$
Indeed (4) handles the face expansion, and the frame paths have length $O(r)$ with scaled edge logs $\le\sqrt R B$ in the tree gauge. Their adjoint difference from identity costs $C r^{3/2}B/\lambda$. A reversed face orientation uses the opposite imaginary part with the same base. The final estimate uses $B,W\le C r^2$. In estimates below sum the six vector lengths, so even the initial rotations have no cost.

Take the deterministic normalized coefficient lists of (2) and those for $c_e=(P_f-P_0)e$ at central faces in PC114i §3. Split each list by orientation and normalize each nonzero part to second norm one. Let $Z_*$ be the maximum length of the resulting transported vector sums. There are polynomially many such tests. On $\mathcal B$ each is bounded by $K'r^2$. By MP114i (1), using the three coordinates, both signs and a union bound,
$$
                 P(\mathcal B,Z_*>v)\le C r^C e^{-c v^2}.
$$
Indeed the Chernoff parameters needed through $K' r^2$ lie in the allowed interval and $r^3/\lambda=o(1)$. Applying (5) to (2) now gives $B\le C Z_*+o(1)B$, hence $B\le C Z_*$. For $c_e$ the coefficient norm is $O(r^{-2})$, so $(F_0)_e$ has size $\le C r^{-2} Z_*$.

For the central mean $v=(F_0)_C$ we need a sharper summation than using the maximum on every face, because $r/m$ may grow very slowly. Write $Z_e'$ for the sum of the at most six normalized vector lengths used just for $c_e$. Then
$$
 \|v\|^2\le C (m/r)^4
          \left(\operatorname{avg}_{e\subset C}(Z_e')^2+
                          \delta_r^2 B^2\right),\qquad
 \delta_r=C(r^{7/2}+r^4\log(2r))/\lambda=o(1/\log(2r)).
$$
Each $Z_e'$ has the preceding tail **without** the polynomial prefactor on $\mathcal B$. Convexity bounds the exponential of the average by the average of exponentials. At each fixed moment order the coefficient $(m/r)^4$ tends to zero. For the second term $\delta_r^2\log(2r)=o(1)$ suffices by the maximum bound. Cauchy and the conditional lower mass of $\mathcal B$ on good exteriors now give PC114i (7). The whitened trace error is $O((m/r)^4)$ by PC114i (4).

It remains to justify the true exponential moments of the chart log ratio $L$ in PC114i §5. Use (3), multiplying the error by $w_p$ before summing, then add the squared error (4) and the Haar log. With $U=\sum_p\sqrt{h(p)}\,w_p^2$ for the larger scale on each face, this gives
$$
 |L|\le C\lambda^{-1}\big(B U+r^4\log(2r)B^2\big)
       + C\mathcal E^2+C\lambda^{-2}r^5 B^2.                     \tag{6}
$$
In fact $\sum_p\sqrt{hk}\,w_p\le Cr^2\log(2r)W$. The second, third and fourth terms in (6) are bounded together by $o(1/\log(2r))B^2$. For $U$, $\sum_p\sqrt{h(p)}\le C r^4$ by the step count. Weighted LR114i (2), as at the end of MP114i, yields
$$
             \log E\exp(c U/\sqrt r)\le C r^{7/2}.
$$
For $U\le K''r^4$ use $C K'' r^4 B/\lambda$ in (6), with any sufficiently large fixed $K''$. On the complement, $B\le C r^2$ on $\mathcal B$ allows any fixed multiple of $C B U/\lambda$ to be absorbed by $c U/(2\sqrt r)$ eventually. The other half in the exponential estimate pays the threshold $K'' r^4$ with a net $e^{-c' r^{7/2}}$ bound. Thus for every fixed $q>0$, Cauchy and the tail of $Z_*$ give
$$
                       E[1_{\mathcal B}e^{q|L|}]\le1+o(1).
$$
This is a moment estimate on the common set, so the last, weaker auxiliary tail in $U$ does **not** replace the error $e^{-c r^4}$ in probability.

Use PC114i §5 unchanged for normalization and whitening. This proves its two event bounds and total variation for the present trees. For RR114i use the prescribed inner and surface trees of §2. The two separate laws still follow by Haar restoration and $r^4/m^4\to\infty$ still absorbs the LR114i cost. For SP114i and CX114i prescribe one local tree per cube, translating and reflecting it unchanged. For any two disjoint such cubes the simultaneous construction in §2 has a bounded number of coarse pieces independent of their sizes. In particular all comparisons required for the common clipping heights and the common mask are uniform. This proves the extension in §1. A uniform heat estimate at the interacting scale remains open.
