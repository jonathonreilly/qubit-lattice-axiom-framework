# Perimeter through every fixed sublinear power of the Wilson parameter

OpenAI Codex plane worker, 15 December 2026. Conditional working argument in the periodic isotropic pure four-dimensional Wilson $SU(2)$ law with seed (J9.1) of [joint9](joint9.md). Assume the inputs of [perimeter14](perimeter14.md). For each fixed $0<a<1$ replace the upper limit on $T$ in (A14.1) by $\lambda^a$, allowing constants and logarithm powers depending on $a$. As there, fix $n,\beta$ passing, $\lambda=\sqrt\beta\ge2$, and the finite maximum desired length before taking all sufficiently large even periods. Use (P13.3) of [mart13](mart13.md) at arbitrarily large **fixed** orders and lengths as needed before this last choice.

The new test uses the cubic of a boundary holonomy component. Its derivative lives on paths even when the inserted generator has a different color. A finite induction improves expectations against that cubic, retaining signs in all the merge errors.

## Step of the argument

Suppose (A14.1) holds through exponent $t$ starting with $t=2/3$. Put
$$
 \delta=(1-t)/32,\qquad a=(1+t)/2,\qquad
 s=\max(u,v),\quad \Lambda=s^{1/a}\le\lambda,\quad
 M\asymp\Lambda^{1-\delta},\quad T\asymp\Lambda^t ,
$$
with dyadic sizes rounded down. Use large $s$, ordinary area moments otherwise. Put $d=M/\lambda$, $N=\lceil 5/\delta\rceil$ and
$$
 b=t/2-\delta,\qquad G=\Lambda^{-b},\quad
 G_i=\Lambda^{-\min(i\delta,b)},\qquad I=\lceil b/\delta\rceil.
$$
All inequalities allow constants depending on $t$ and fixed powers of $\log(2s)$. In particular $G_{i-1}d\lesssim G_i$, $G_{i-1} T/M\lesssim G_i$ and $s^{3/2}G/M\lesssim1$. Use the [signed11](signed11.md) tree on a sufficiently large dyadic multiple of $M$, placing the tested rectangle in a central aligned cell of side comparable to $s$. Margins below are fixed multiples depending only on $t$.

Write $W$ for its boundary brought to the tree root, $X=\lambda(\operatorname{Im}W)_c$ for a fixed component, $h=\|X\|_4$ and $Y=X^3$. Assume $h\ge\sqrt s$ or there is nothing to prove for that component. Thus $1/h\le G$. Global conjugation gives $\mathbb E Y=0$. For a singleton variation $D_v$ at $v$ as in [der14](der14.md), also in any changed frame with the same generator bound,
$$
 \|\lambda^{-1} D_vY\|_2\lesssim h^2 H(v),\qquad
 H(v)=\sum_{u\in\gamma}K(v-u),\qquad
 \sum_{v\in P}H(v)\lesssim p .                                      \tag{A16.1}
$$
Here $K(z)=(1+|z|)^{-3}$, $\gamma$ consists of the two tree traversals and the boundary, and $P$ is any planar rectangle of sides at most $p\ge1$. Differentiate the actual link product, using unitarity and $\|X^2\|_2=h^2$. Each monotone piece has length $O(r)$ in any radius-$r$ ball. Within distance $O(p)$ of a corner of $P$, use $\sum_{v\in P} K(v-u)\lesssim1$ per edge, and outside sum $O(p^2/r^3)$ per edge on dyadic shells. Also $H\lesssim1$.

## Lists and the exact filling rule

We prove at level $i$ for every fixed finite list, including coincidences,
$$
 |\mathbb E[Y B_1\cdots B_n]|\lesssim h^3 G_i\prod_j(p_j/\lambda).    \tag{A16.2}
$$
A factor of size $p$ can be a component of a loop deviation from identity in the tree frame, made of at most fixed powers of $\log(2s)$ coordinate segments inside a common side-$p$ dyadic cell after stripping its common prefix. Include also rectangular boundaries with basepoints inside that cell and a far edge one beyond, rooted at their lower corner. Include bounded-degree polynomials with bounded deterministic coefficients and zero constant in such deviations, each of size at most $p$. In particular (W11.4) and (W11.7) at enlarged seam size are allowed by (W11.2). Every factor costs $\lesssim p/\lambda$ in any required fixed norm by sorting and area moments. In order four it costs $\lesssim(\sqrt p+p/\sqrt T)/\lambda$ by the input perimeter estimate. If $p\ge T$, interpolating with order eight with weight $\delta$ on the latter gives $\lesssim (p/\lambda)G$ at reciprocal exponent $1/4-\delta/8$, leaving room for $Y$ in order $4/3$ and any fixed number of other factors at sufficiently high orders. This proves all levels for such lists.

Here is the rule used to fill a factor at level $i>0$. Against $Y$ and an external list of ordinary size product $L=\prod(p_j/\lambda)$, (A16.2) at level $i-1$ allows replacing the factor by a deterministic sum of signed rooted fields $F_v/\lambda$ on a number of coordinate rectangles bounded by a fixed power of the logarithm, each of sides at most $p$, at expectation cost
$$
                 \lesssim h^3 L G_{i-1}p^2/\lambda^2 .               \tag{A16.3}
$$
The same rule applies with $G_i$ once that level has been proved. To verify it, expand a bounded polynomial exactly in deviations. For the separately allowed lower-corner rectangular boundaries skip sorting and recurse directly, including a far edge one beyond. For the remaining linear loop sort signed coordinate segments stably by axis, cancelling each axis word at the end. The order within each axis is preserved so intermediate vertices stay inside the cell. Each swap contributes a rectangular holonomy brought to the root along the current prefix. The difference of this frame from the tree path to the lower corner is a loop of the allowed type, using also boundary segments to change corner. For a product of many swap holonomies telescope the difference from the sum of deviations a second time. This leaves pairs of deviations times unitary partial products, each partial product itself the difference-path holonomy between two intermediate words, hence identity plus an allowed deviation. The number of terms is polylogarithmic. Conjugating a deviation into a new frame gives precisely that deviation plus products of at least two deviations by expanding the conjugator and inverse around identity. Real parts of linear deviations use $\operatorname{Re}(W-1)=-|W-1|^2/2$.

For each rectangular boundary recurse on dyadic intersections of its basepoints as in [quarter14](quarter14.md). The exact boundary product in the parent frame is a bounded product of conjugated children. Connecting paths between the lower corners lie in the parent cell, even for partial nodes, and frame discrepancies are allowed loops there. Subtracting the linear imaginary children leaves polynomials of degree at least two in allowed deviations at parent side $r$. Apply the previous list estimate to every monomial, at cost $\lesssim h^3 L G_{i-1} r^2/\lambda^2$ since $r\lesssim M\lesssim\lambda$. There are $O((p/r)^2)$ nodes per level. This proves (A16.3) including the terms of higher degree, with no uncontrolled cubic remainder.

## Field estimate with partners

Assume level $i-1$. Apply the singleton expansions of [three15](three15.md) at cutoff $M$ through $N$ incoming transports to $\mathbb E[Y(\prod B_j) F_v]$ with external list of size product $L$. Except for derivatives on external factors, the total bound is
$$
 \lesssim h^3 L\left[G_{i-1}/M+d^N+H(v)/h\right].                    \tag{A16.4}
$$
We give details since fourth-order residuals cannot be replaced by second norms here. Each intermediate site $z$ with enlarged seam size $s_z$ costs $s_z/\lambda$ in ordinary high moments. The kernel elimination of (C12.3) in [chain12](chain12.md) costs $d$ per site even preserving a final kernel to a path point. This yields the $H(v)/h$ term by (A16.1) and the terminal $d^N$ by high moments.

* For a residual at depth $j$ keep all $j$ factors. Its smooth singleton weights have mixed planar differences of orders $k=0,1,2$ bounded by $C M^{-4-k}$ by the cutoff calculation of perimeter14. On each aligned side-$M$ cell use planar Abel summation including edge and corner terms. The sum of absolute rectangle coefficients over all sections is $\lesssim M^{-2}$. Each plane sum is a scaled imaginary boundary plus merge errors as in (A16.3), now in reverse. The boundary costs $\lesssim M G$ in the slightly higher than fourth norm above, and the errors cost $\lesssim M^2 G_{i-1}/\lambda$ after factoring out $h^3 L$ and the ordinary sizes of all incoming transports. This gives $\lesssim d^j G_{i-1}/M$ after summing.
* Matched derivatives use the previous list estimate on the resulting polynomial and remaining list, giving $\lesssim G_{i-1} d^j/\lambda$ in the same units. For an earlier derivative at $x$ from center $y$, evaluate at identity. Its deterministic bound is $C H_x(y)$ from the paths of that factor. The error in the slightly higher than fourth norm is $\lesssim H_x(y)dG$ by (W11.2) and the perimeter bound at patch size. Use the previous level for the constant times the remaining list. The reserve after (M12.5) in [mixed12](mixed12.md) gives $\sum_{x,y} K(v-x)K(x-y)H_x(y)s_y\lesssim M$, hence cost $\lesssim G_{i-1}(M/\lambda^2)d^{j-2}$ for $j\ge2$.
* For real stops use the cubic argument of three15 with dyadic $U\asymp\Lambda^b,D\asymp\Lambda^{1/2}$. Replacement and hits on incoming factors cost respectively $\lesssim d^j M/\lambda^3$ and $\lesssim d^{j-1} M/\lambda^3$ for the latter when $j\ge1$. The odd test of [wick13](wick13.md) away from side-$U$ seams costs before its cubic denominator $\lesssim D^{-1}+D/\lambda+1/h\lesssim G$ by the local seam sum of quarter14 and (A16.1) at one point. Seam exceptions have kernel mass $\lesssim 1+M/U$. Thus these costs fit (A16.4). For a hit in this odd test on an external partner of size $q$, its derivative is bounded by a path sum $H_q(z)$ at cube $z$. Use $\sup_w\sum_z K(w-z)H_q(z)\lesssim1$, since $K*K$ decays as $(1+|x|)^{-2}$ and the paths have linear growth up to logs. Including the derivative prefactor and removing $q/\lambda$, this adds $\lesssim d^j/(q\lambda^2)$, also covered.

## Induction and closure

Level zero follows by ordinary moments. At a positive level induct on list length, starting with $\mathbb E Y=0$. Fill the smallest factor $p$ with all sizes below $T$. Relative to $h^3 L p/\lambda$ the filling error and (A16.4) together cost
$$
       \lesssim G_{i-1}(p/\lambda+p/M)+p d^N+1/h\lesssim G_i
$$
by (A16.1). For each remaining external partner $q\ge p$ hit in the original singleton chain, the deterministic identity derivative is bounded by a path sum $\lesssim1$. Its error costs $\lesssim dG$ in the slightly higher than fourth norm. For a loop this follows exactly by closing both sides of each insertion with the tree path to the positive tail, as in [residual15](residual15.md), and sorting on the whole patch. For a polynomial use the product rule. Hence at depth $j$ the relative error costs $\lesssim (p/q)d^j dG$. The constant derivative costs $\lesssim(p/q)d^j$ times the gain for the remaining $n-2+j$ factors. Indeed the filling and derivative cost $p^2/\lambda^2$, removing $pq/\lambda^2$. For $j=0$ use the current level at smaller length. For $j>0$ use the previous level, since $dG_{i-1}\lesssim G_i$. This completes (A16.2).

All inductions involve only finite resources. Starting with the final empty external list, dependencies strictly decrease the level or decrease length at the same level, and each operation adds boundedly many factors for the given degree and $N$. Choose high orders after this finite recursion, for example above $1000/\delta$ times the maximal number of simultaneous factors including those used in norm comparisons. A list requiring filling has all sizes below $T$, so each new filled cell and singleton chain enlarges the region of required basepoints by $O((N+1)M)$. Larger factors terminate immediately. Choose the initial patch with margins for the maximal recursion length. This does not require the tree prefix to stay in the interior, since no singleton is started along that prefix.

Finally use (A16.3) in reverse for the tested boundary at level $I$, and (A16.4) with that same available gain and no partners. Then
$$
 h^4\lesssim h^3 s^2(G/\lambda+G/M+d^N)+h^2s,
$$
giving $h\lesssim\sqrt s$. On $|1-W|\le1$ the imaginary norm controls the deviation. On its complement use (P13.3) through order $P>8/(1-a)$, so $\lambda(s/\lambda)^{P/4}\lesssim1$. This proves the fourth norm bound on the entire rectangle through side $\lambda^a$. The two stationary samplings of perimeter14 extend it to (A14.1) for arbitrary finite lengths. Iterating $t\mapsto(1+t)/2$ finitely often gives the assertion.

The single normalized Wilson integral is essential. Independent sampling of the centered multiplier would give zero, deleting even the path derivative that controls $h^4$. The perimeter bound is compatible with a massless exact Gaussian projection, where the variance is bounded by the boundary Green sum of perimeter order. There is no matched scale, vacuum uniqueness or physical spectral lower bound here.


## Extension to all fixed moments

The argument also gives the same perimeter estimate in every fixed even order $k\ge4$, allowing dependence on $k$. To seed that induction take $t=1/2$ directly. For $s\le\lambda^{1/2}$ put $\Lambda=s^2$, $M\asymp\Lambda^{9/10}$, $N=50$, $X$ as above, $h=\|X\|_k$, $Y=X^{k-1}$. Replace $h^3,h^2$ throughout by $h^{k-1},h^{k-2}$ and use derivative norm $k/(k-2)$ in (A16.1). Use (A16.3) at gain one by ordinary moments. In (A16.4) with no partners and gain one use (P13.5) at order $2k$ by the identical planar recursion with order $4k$ on the loops, and ordinary moments for all coefficient stops. The real stops need only their raw $M/\lambda^2$ cost per face. This gives
$$
 h^k\lesssim h^{k-1}s^2(1/M+1/\lambda+d^{50})+h^{k-2}s
$$
which suffices. For this and later steps take $P>2k/(1-a)$ in the exceptional real-part bound for exponent $a$, and use (P13.2) at order $k$ on each subsampled chain. Now run the displayed induction starting at $t=1/2$, interpolating orders $k$ and $2k$ at weight $\delta$ on the latter, leaving reciprocal exponent $\delta/(2k)$ after including $Y$. Increase all ordinary comparison orders accordingly. Every derivative uses at most one hit on $Y$, leaving reciprocal exponent $2/k$ for all other factors there. All scalar gain inequalities continue to hold for $1/2\le t<1$. Hölder then covers any smaller fixed order. There is no uniform claim as $k$ grows.

