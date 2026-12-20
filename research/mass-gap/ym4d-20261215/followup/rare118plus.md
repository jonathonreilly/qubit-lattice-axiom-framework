# RC118b. Further adaptive box argument

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, rare118. Exploratory extension for scrutiny, particularly the two uses of the stopped boxes. No independent check. Uses [RC118](rare118.md), its §2 and free continuation, and the same hypotheses. No physical upper at the required scale.

First consider a proposed sharpening of RC118 (1) to $O_{p,\nu}(m^{3+\nu})$ for every fixed $\nu>0$. It would suffice to use (7) of RC118 with lower $-C s M-C b^3 J$ and upper $-c s M+C b^3 J$ for every $b\le\beta^{1/3-\epsilon}$, at $s=\beta,\lambda\beta$ with fixed small $\lambda>0$. Here $0<c<C$ are absolute, $J=\log(2\beta)$ and $0<\epsilon<1/12$. In the two-temperature argument use $\lambda<c/(2C)$ and the cell tilt $1-\lambda$. Use the rectangular annuli of RC118. For $L<b$ in PX114i use tiles of size comparable to $L$ instead of the crude caps, costing $O(R^3 J)$, absorbed by $R^3\beta/L^3$ (use crude caps for bounded $L$). Thus $w=\beta^{1/4}(J/b)^{3/4}$, balancing $\beta$ against $m^3 w$ at exponent $3/(1-3\epsilon/4)$. All assertions below are uniform for sufficiently large coupling depending on $\epsilon,\lambda$.

## A. A nonlinear coordinate on a tile of side scale $l\le 2b$

Use the same notation as RC118 but **unscaled** logs. Rectangles have bounded aspect. Let $\mathcal H$ be horizontal relative edges, $T$ the orthogonal projection onto horizontal **free** edges and $P$ the face projection onto $D\mathcal H$ with the cell weights. Use all three colors. For prescribed boundary logs use the affine slice with interior divergence zero. On it write $A=A_*+x$, $x\in\mathcal H$, where $A_*$ minimizes quadratic energy. Set
$$
 q=\|D A_*\|_W^2/2,\qquad
 y=x+(D|_{\mathcal H})^{-1}P R(A),\quad
 R(A)=\operatorname{Im}U_p-DA .
$$
For $\|A\|_4\le\delta_0$ sufficiently small,
$$
 \|R\|_2\le C\|A\|_4^2,\qquad
 \|R'(A)h\|_2\le C\|A\|_4\|h\|_4.
$$
Thus $x\mapsto y$ is injective with derivative within $C\delta_0$ of identity in the $\|D\cdot\|_W$ norm by (3) and convexity. Its log determinant costs $O(l^3)$ as in (6). Indeed in an orthonormal basis for this norm every local evaluation has bounded norm by (3), so summing squared row norms of $R'$ gives $O(\|A\|_2^2)$. The exact projections give
$$
 H\ge\tfrac12\|Dy\|_W^2+c q-C\|A\|_4^4,\qquad
 H\le\tfrac12\|Dy\|_W^2+C q+C\|A\|_4^4 .
$$
The second inequality includes the squared *real* chord remainder by (4). Under the centered Gaussian in variable $y$ with precision $sD^*WD$, both $\|y\|_4$ and $\|Ty\|_4$ have expectation $O(l/\sqrt s)$ and Lipschitz constant $C/\sqrt s$ in standard normals. Indeed $DTy=Dy$, so (3) controls both maps. The exponential moment at $c s$ of either squared norm costs $O(l^2)$ in log by RC118 §4.

If $M\le c_*$ small, the free gauge of a minimizing field has fourth norm $O(\sqrt M)$, and as in RC118 §4 we have $q\le C M$ and $\|A_*\|_4\le C\sqrt M$. For $\|y\|_4$ sufficiently small, the inverse equation for $x$ contracts in fourth norm on a small ball, by (3) and the derivative bound, since $D^{-1}P$ maps second to fourth norm. Thus $\|A\|_4\le C(\sqrt M+\|y\|_4)$. Restrict to $\|y\|_4\le C'l/\sqrt s$ of Gaussian probability at least one half, apply (6) and the upper on $H$ to get
$$
                  Z_s/G_s\ge\exp(-C s M-C l^3).
$$
Indeed $l^4/s=O(l^3)$. This lower uses the free gauge of just one field to rotate the fixed pins.

For the upper classify a tile as good if it admits a **free** Coulomb representative with $\|A\|_4\le\delta$, $\|y\|_4\le\delta$, $\sqrt q\le\delta$, for a small fixed $\delta$. Use closed conditions within the log chart. Its restricted pinned integral satisfies
$$
                 Z_s(\mathrm{good})/G_s
                         \le\exp(-c s M+C l^3 J).                  \tag{a}
$$
To see this, first allow the full divergence constraint to be relaxed to $\|(1-T)A\|_2\le\beta^{-2}$ while retaining exact interior divergence zero, and double the three thresholds. Since $D(A-y)=DA_*-P R(A)$,
$$
 \|A\|_4\le\|Ty\|_4+C\sqrt q+C\|A\|_4^2+\beta^{-2}.
$$
The trial fill $A-y$ has the same pins and gives $M\le C(q+\|A\|_4^4+\|y\|_4^4)$. Absorbing small factors yields
$$
 H\ge \tfrac12\|Dy\|_W^2+c'M
            -C\delta^2(\|Ty\|_4^2+\|y\|_4^2+\beta^{-4}).
$$
Integrate by the preceding Gaussian estimates and (6).

For precision about the pin rotation, take a boundary vertex net of mesh $\beta^{-10}$ in the gauges, costing $\exp(C l^3 J)$ choices. For any exact free representative move the boundary gauge to the nearest net value along short geodesics. Restore zero interior divergence continuously by interior rotations. The RC118 coercivity on relative variations bounds $\|d\phi\|_2$ of the compensating velocity by $C$ times the second norm of the imposed edge velocity, by testing the divergence equation against $\phi$. Total change of the logs in second norm is $O(l^{3/2}\beta^{-10})$ by bounded incidence. This stays in the small ball and compactness continues the path. The changes of $\sqrt q$ and $\|y\|_4$ are at most a constant times this amount by projecting $DA$ and $\operatorname{Im}U_p$ and using (3). For each net value the original measure is carried to the rotated pin measure by a fixed gauge change. Integrate the entire relaxed slice saturated under interior rotations, with (6). Then sum over the net. This proves (a).

The same reasoning gives a second upper $G_s\exp(-c_\delta s+C l^3 J)$ for fields admitting a free representative with $\|A\|_4\le K\delta$ but at least one of $\|A\|_4,\sqrt q,\|y\|_4$ at least $\delta$, for fixed $K$ and sufficiently small $\delta$. Use the net as above with doubled upper and halved lower. Retain $c q$ in the lower bound on $H$, absorbing the quartic by $C(K\delta)^2(q+\|Ty\|_4^2+\beta^{-4})$. If $\|A\|_4$ is large then $\sqrt q$ or $\|Ty\|_4$ is large. Each Gaussian tail costs $e^{-c_\delta s}$ even after this small tilt. Dropping the lower threshold gives a plain upper $G_s\exp(C l^3 J)$, also valid if the witness is just a small fourth-norm log gauge without Coulomb condition, **provided** one can put it in free Coulomb gauge with comparably small fourth norm. For such a gauge use the path $\exp(tB)$ of the given logs, now applying (3) to the horizontal projection of the relation between the two gauges as detailed below.

## B. Logarithmic slack and stopping

Use $\delta/J$ in all three **good** thresholds instead of $\delta$ from now on. All of (a) still holds. In the second upper allow a fixed small upper $K\delta$ for the gauge and a lower threshold $\delta/J$ on any of the three tests. This costs $\exp(-c_\delta s/J^2+C l^3 J)$ by the same Gaussian argument, since $l/\sqrt{s}=o(1/J)$.

Here is the needed conversion for a witness $B$ of norm $\le C_1\delta/J$. The free gradient projection $1-T$ has fourth-to-fourth norm $O(J)$. Indeed extend a vertex function by even reflection at the half steps outside the box, with period twice the vertex count in each direction. Extend the matching edge component oddly in its own direction with zero seam edges, evenly in the others. Incidence and its adjoint commute with these extensions. On the product circle use $d\int_0^\infty e^{-t d^*d}\,dt\, d^*$. A single difference of the one-dimensional heat kernel has first norm $O((1+t)^{-1/2})$. On the line the kernel is symmetric and decreasing away from zero by the positive evolution of consecutive differences on the half-line (the initial difference is at zero and the reflected ghost value is its negative). The first norm thus telescopes to twice the value at zero, bounded by integrating $e^{-4t\sin^2(u/2)}$ in Fourier space. Periodizing does not increase this norm. Split time in half for two differences and use the product kernel. Integrate $C/(1+t)$ to $C' l^2\log(2l)$, and bound the rest by the circle gap $c/l^2$ in second norm with the polynomial dimension loss to fourth norm. Also $d(d^*d)^{-1}$ on mean-zero inputs sends second to fourth norm by (3) on gradients.

Continue the free Coulomb equation from $\exp(tB)$ as in RC118. If $e^{A_e}g_y=g_x e^{tB_e}$, then $dg=A_e g_y+E$ with $|E_e|\le C(|A_e|^2+|B_e|)$. The part bounded by $C|A|^2$ is bounded in second norm by $C\|A\|_4^2$ and can be projected to gradients with norm one in second norm. The $B$ part costs $C J\|B\|_4$ in fourth norm. For the first term, $d^*(A_e g_y)$ is bounded in second norm by $C\|A\|_4\|dg\|_4$ after subtracting the gauge value at each vertex using $d^*A=0$. Hence
$$
   \|dg\|_4\le C(\|A\|_4^2+J\|B\|_4+\|A\|_4\|dg\|_4),
   \qquad \|A\|_4\le C(\|dg\|_4+\|B\|_4).
$$
This closes continuation in a fixed small ball at $\|A\|_4\le C' C_1\delta$ for small enough $\delta$. No curvature smallness entered this conversion.

## C. Cost of a prescribed tree

Split a failed tile into sixteen near-halves in the four directions until all leaves pass or have bounded side, stopping before any side would vanish. Use aspect ratios bounded by a fixed constant throughout. Bounded failed leaves can always be integrated at cost $G_s\exp(-sM+C J)$ by probability Haar. If their minimum is small but sampled field fails, it has $H\ge c\delta^2/J^2$ by the tree, (3), and RC118 free gauge construction on bounded sides.

For a fixed resulting tree let $N$ be the number of minimal failures. Count a terminal failed leaf, or a failed node all of whose children pass. These chosen boxes are pairwise incomparable. Conditional on the walls the interior integrals factor. Shared faces are split by cells. The sum of leaf minima is at least the total minimum for the original pins because minimizing interiors with common walls glue. Thus (a) gives the first upper
$$
              G_s\exp(-csM+C b^3 J^2(N+1)).
$$
To compare products of Gaussian factors, a subdivision into bounded-aspect rectangles costs at most $C J$ times the total boundary sizes in log. In RC118 (6) and $G_s$ the nontrivial determinants are those of $d^*d$ and $D^*WD+dd^*$ on relative edges, since on gradients the latter has the nonzero scalar eigenvalues of $d^*d$ and on horizontal edges it is the curvature Hessian. Pad deleted coordinates by identities on subdivisions. The matrices differ only in rows or columns within a fixed distance of the walls. All extreme eigenvalues and inverses are polynomial in $b$ by (3), so interlacing gives the stated cost. The number of subdivisions is $O((N+1)J)$ since every failed node has a minimal failed descendant.

A second upper on this same tree is
$$
              G_s\exp(-c_\delta sN/J^2+C b^3 J^3(N+1)).
$$
Indeed discard the tests except at minimal failures and their passing children, integrating all other passing leaves by (a). On a minimal failed node, if a free representative has norm at most $K\delta$ for the fixed sufficiently large $K$ from the conversion, the second upper in §B applies directly. Otherwise some subbox has a small *raw* gauge of norm $\le C_1\delta/J$ but none of norm at most $\delta/J$, or there is a face with chord $\ge c\delta/J$. To see this, grow boxes layerwise as in RC118, stopping at first failure of the raw norm bound. In extending the witness across the next layer the fourth norm of **all** mixed face chords is at most $C\delta/J$ if the layer is within a passing child, but this argument needs care when crossing child walls. In fact every face is contained in some closed child since subdivisions are on integer coordinate planes. Each child's total fourth norm of all its face chords is bounded by $C\delta/J$ by its passing gauge and bounded incidence. There are only sixteen children. The initial unit cell likewise has a tree with that bound. Hence one obtains the stated subbox, and the face alternative is unnecessary in a nonterminal failure. Conversion supplies a free representative there with norm in $[\delta/J,K\delta]$, so charge the second upper on that subbox.

Sum over the polynomially many possible subboxes. Tile the complement inside the passing children by recursively halving each child and stopping when a piece is wholly inside or wholly outside the subbox. At bounded size resolve remaining pieces into unit cells. At each size $h$ only $O((b/h)^3)$ pieces touch the subbox boundary, by counting along its eight planes. This adds $O(b^3 J)$ total wall size. Every complement piece inherits a small raw gauge by restriction from a passing child and thus has the plain upper of §A by conversion. Unit cells need only the crude $O(J)$ log allowance. Apply the determinant comparison to this subdivision, with the chosen subbox itself kept whole, and condition on the **new** walls only. Discard the original child walls inside the selected subbox. Retain on every complement piece just the event that it has a sufficiently small raw representative. This is a restriction on its own closed links, so the integral bound can be applied after conditioning on the new walls. These operations are disjoint across minimal failures and give the second upper.

Take a geometric mean of the two bounds. The number of trees with given $N$ is at most $\exp(C(N+1)J)$ by recording split flags and using the subdivision count. The single-node case without any failures uses (a). Otherwise $b^3 J^3=o(s/J^2)$ so summation leaves the required upper with $-c' sM+O(b^3 J)$.

For the lower fix one actual minimizing fill. Split only when its energy on a tile exceeds a sufficiently small fixed constant $c_*/4$ and its size allows splitting. There are at most $4M/c_*$ failed tiles per depth by additivity. Restrict all new wall links to $s^{-1/2}$ caps about this fill. The log volume and determinant comparison cost $C b^3 J(1+M J)$, absorbed by $C b^3J+C sM$. The trial energies on leaves increase to at most twice their original values plus $C l^3/s$ per leaf by bounded incidence, since only the wall links moved. Apply the §A lower for each small-energy leaf and elementary cap integration at bounded size. This proves the proposed lower and completes the argument.

The gain still leaves polynomial likelihood thresholds untreated. The heat-kernel gradient proof above avoids a continuum singular integral input. Finite incidence and determinant checks of RC118 apply to the same matrices only, with no new test of adaptive stopping. In particular the new treatment of the nonlinear chart and the two constrained integrals has no independent verification.

## D. Keeping the logarithms

The same proof allows $b=\lfloor\beta^{1/3}/J^2\rfloor$. Here $l/\sqrt s=O_\lambda(\beta^{-1/6}/J^2)$, and $b^3J^3/(s/J^2)=O_\lambda(1/J)$ pays the entire stopped-tree loss, including the first failed subbox. The lower construction has $b^3 J^2 M=O(\beta M/J^4)$. The preceding upper and lower therefore apply for all tile scales from bounded size up to this $b$. Take $\lambda$ after fixing the constants in the two energy coefficients, which depend on the local smallness constants and not on $\lambda$. Then take $\beta$ large.

For the rectangular comparison RC118 §5 choose the side scale $b$ above. In each strip of width $16L$ with $L<b$ instead use scale $L$ and the same estimates with that size. Its wall cost $C R^3 J$ fits $C R^3\beta/L^3$, since $\beta/b^3\ge J^6$. For the thin-strip exponential moment use the same cell tilt $1-\lambda$ and the pressure cancellation with this smaller tile. Thus [PX114i (4)–(6)](pins114i.md) apply with $\epsilon=J/b$, giving
$$
 \Gamma(r,R)\le C R^3\{\beta/(R-r)^3+J^{9/4}\}.
$$
Indeed $\beta^{1/4}(J/b)^{3/4}=O(J^{9/4})$. For $\beta\le m^3\log^{9/4}(2m)$ take the pointwise comparison. From that threshold through $m^{10}$ use the large-annulus comparison with size capped at $\lfloor m/4\rfloor$. Its error is at most $C_p(m^3J+m^4\beta^{-1/3}J^3)$. Use the same short-scale input as RC118 beyond $m^{10}$. Consequently in the geometry and under the assumptions of RC118 (1), with the fixed separation ratio sufficiently large for the chosen $p>1$, the proposed improvement is
$$
        \log\|dP/dQ\|_{L^p(Q)}\le C_p m^3\log^{9/4}(2m).            \tag{b}
$$
No claim of optimality. The new pointwise bound still contains $\beta$ at comparable width, so (b) cannot be used as a pointwise comparison over exterior pins.

On this input [AP118](packing118.md) allows $\delta<15/22$, and [LT118](late118.md) allows $a+\delta<8/11$ with the unchanged $a<19/44$ for matching. In fact at the original late margin choose $K=K_0 m^3\log^{9/4}(2m)$ in AP118. Take $K_0$ sufficiently large for the box and buffer so the reflected clipping error still vanishes. In the spacing replace $TK\log m$ by $A TK$ with a sufficiently large fixed $A$. One has $c_1 A K$ in the gap exponent, while at most $2k$ slabs cost $3K+O(\log m)$ each on $k$ proper gaps. The return to stationary time costs $\exp[-c s/(4T)+N(3K+O(\log m))]$, again small for large $A$. Thus $N\asymp S^{15/22}/\log^{9/4} S$. Even the endpoint assumption $G_{2d}=o(S^{15/22}/\log^{5/4} S)$ gives a conditional edge $(3-15/22)/C$. Indeed (7) of AP118 gives $D c_d\le\exp((G_{2d}+o(1))/N)-1\le S^{o(1)}$ on the relevant subsequence and $ND\asymp S^3$.

Run [rare118plus.py](rare118plus.py) with Python 3 for closed-face coverage, changed partitions, boundary cell weights and the exponents. No finite test here certifies the nonlinear measure comparison. A direct challenge is to find a small raw subbox for which the conversion fails, or a passing leaf whose restricted integral violates (a). Even (b) permits a persistent rare bit at probability $e^{-m}$. Further gains in the likelihood exponent alone have no evident route to logarithmic cost, so prioritize the actual period bounds.
