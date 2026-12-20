# DG98. Interior rectangle estimates and a longer Wilson seam interval

20 December 2026 UTC. Working proof, same-family self-check only. Use the unrestricted open Wilson law of [PR98](period98.md) with $j=B-1$, $s$ even, $\beta\le V=s^3$. This strengthens (5) when the side is sufficiently large. Set $J=\log(2+\beta)$. For all $j\ge1$ and $0\le t\le\beta$,
$$
 \boxed{\log(1+Q_j(t)/U_j(t))\le CV\min\{1,t[J^3/\beta+s^{-2}]\}.}  \tag{1}
$$
The $s^{-2}$ term allows flat holonomy. The proof also works for the spatial row of the ordinary periodic law whenever its mean plaquette action is bounded by $C/\beta$. It does not use a gauge fixing of typical orbit representatives in the transfer.

## 1. Gauge invariant inputs

For a rectangle of side lengths $a,b$ in the endpoint row, both at most $s/4$, write $W(a,b)=E\operatorname{Re}U_{a,b}$ in quaternion convention. Then
$$
 1-W(a,b)\le ab(1-W(1,1))\le C ab/\beta.                        \tag{2}
$$
For the last inequality spatial symmetry and the open moment in PR98 §3 suffice. That moment and the constant-per-site comparison use the vacuum bound on d_j and hold for every j≥1 without the separate prefix length hypothesis. For the first, the sequence $W(a,b)$ is convex in each integer argument separately. Reflect in a spatial plane perpendicular to the first direction. A half rectangle is an open transport between two points of the reflection plane, displaced a distance $d$ into its half. The reflected pairing of transports of depths $d,e$ is $W(d+e,b)$ by joining the two paths at their ends and taking the real part. Use integer depths at a site plane including depth zero, and half-integer depths at a link plane. The squared difference in this pairing gives
$$
 W(2d,b)+W(2d+2,b)-2W(2d+1,b)\ge0
$$
whenever the larger width is at most $s/4$. At a site plane condition on the two fixed boundary slices, leaving conditionally independent copies. At a link plane set all links across both cuts to one by endpoint gauges on disjoint edges, possible by Haar invariance for each joined loop. Each cut plaquette weight is then a positive semidefinite convolution on the opposite tangential links by the nonnegative character coefficients in PR98 §2. Their product pairs arbitrary real transport components positively, with the uncut weights in the two reflected halves. The half links contribute identity. Both arguments allow free time boundaries. Summing the first differences from $W(0,b)=1$ and then using the other axis proves (2).

## 2. Interpolate before projecting

Work in a lift of the torus to $\mathbb Z^3$. Let $R$ be the largest dyadic integer at most $\min(s/16,\sqrt\beta)$, with bounded small parameters treated by the trivial $w\le12V$. For a dyadic $h\le R$ let $e_h(x)$ be the largest chord of any elementary square of the $h\mathbb Z^3$ mesh within distance $100h$ of $x$ in maximum norm, using straight products of fine links. There are boundedly many. Equation (2) gives $E e_h(x)^2\le C h^2/\beta$.

For each dyadic start $r\le R$ assign distinct orthogonal unit coordinate vectors in a quaternionic coefficient space to the vertices of $r\mathbb Z^3$. Refine successively down to unit mesh. At a new vertex of the $h$ mesh take the average of the corners of its smallest containing face of the $2h$ mesh, transporting each old value to the new point along a fixed coordinate order inside that face. Old values remain unchanged. Denote the resulting field by $f^r$, of norm at most one. For an $h$-mesh edge $yz$ within distance $10h$ of $x$, put $D_h(yz)=\|f^r_y-U_{yz}f^r_z\|$ with the straight transport. Then
$$
 D_h(yz)\le 2h/r+C\sum_{h\le u<r}(h/u)e_u(x)                     \tag{3}
$$
with dyadic sums. Indeed orient the edge so $y$ is old in the varying coordinate. Pair the same corner choices in the other coordinates. At $z$ half the choices return to the old endpoint coordinate of $y$, and the other half use its neighbor at distance $2h$. Commuting the paths into agreement in the first case, or into agreement followed by the old edge in the second, costs at most $C e_h(x)$. Each comparison stays in one parent cube, using a bounded number of $h$ squares by interchanging coordinate steps and canceling backtracks. Thus the new error is at most half the maximal parent error plus $C e_h(x)$. The parent edges lie within $10(2h)$ of $x$. Iterate starting at two. No division by a possibly small norm enters the interpolation.

There is an absolute $\epsilon>0$ such that
$$
 \sum_{h\le r} e_h(x)\le\epsilon\quad\Longrightarrow\quad
 \|f_x^r\|\ge1/5 .                                                \tag{4}
$$
To see this take $k=\max(1,r/2^q)$ for a fixed large integer $q$. In the top cube containing $x$, all $k$-mesh links can be gauged to within $C_q$ times the maximal $k$ square chord there of identity. Use a tree and sort the bounded-length comparison loops inside the cube. For this step enlarge the fixed radius $100$ in the definition of $e_h$ to $100+2^{q+2}$ throughout. In that gauge the top vectors are still orthogonal. On the $k$ mesh the interpolants differ by at most $C_q e_k(x)$ from flat multilinear averages, by iterating the first $q$ steps. The latter have norm at least $1/\sqrt8$ since their nonnegative weights on at most eight corners sum to one. To reach $x$ from a nearest $k$ vertex, compare nearest vertices of each consecutive mesh. Each move uses at most three fine mesh edges near $x$, so loss of norm is at most $C 2^{-q}+C\sum_{h\le r} e_h(x)$ by (3) and geometric summation, with zero loss if $k=1$. These last constants do not depend on $q$. Fix $q$ first, then choose $\epsilon$. This proves (4).

## 3. Charge only the scales that fail

Call an $h$ square bad if its chord exceeds $\epsilon/(1+\log_2 R)$. Let $A=100+2^{q+2}$. For $r<R$ let $\theta_r(x)\in[0,\pi/2]$ equal $\pi/2$ within distance $2Ar$ of any bad $2r$ square, decrease linearly to zero by distance $2(A+2)r$ from the nearest such square, and vanish elsewhere. Take $\theta_R=\pi/2$. In mutually orthogonal coefficient spaces use
$$
 F_x=\bigoplus_{r\le R} a_r(x) f^r_x,\qquad
 a_r=\sin\theta_r\prod_{u<r}\cos\theta_u .
$$
The squares of the coefficients sum to one by telescoping. Wherever $a_r>0$ there is no bad square at any scale $2\le h\le r$ entering $e_h(x)$, because $\theta_{h/2}$ would equal $\pi/2$. A bad **unit** square requires a final stop too. Add a separate first component of unit coordinate vectors, one per site, before all scales, with angle $\pi/2$ within $A$ of a bad unit square decreasing linearly to zero by distance $A+2$. Multiply all later coefficients by its cosine. Thus $\|F_x\|\ge1/5$ by (4).

For an edge $xy$, the squared change of the coefficient vector is at most the sum of squared angle changes. Indeed the squared difference of $(\sin u,\cos u\,v)$ and $(\sin u',\cos u'\,v')$ for unit $v,v'$ is $2-2\cos(u-u')+\cos u\cos u'\|v-v'\|^2$. At scale $r<R$ either endpoint in the cutoff support costs probability $\le C J^2 r^2/\beta$ by (2) and a bounded union, and the angle change is at most $C/r$. The first extra angle has the same estimate at unit scale. Thus the expected squared change is $O(J^3/\beta)$. Freeze the coefficients at $x$ for the other part of the edge difference. By (3) this costs in square at most
$$
 C\sum_r a_r(x)^2/r^2+C\left(\sum_{h\le R}e_h(x)/h\right)^2
$$
including the extra component as another unit scale. The same support estimate bounds the expectation of the first term by $C(R^{-2}+J^3/\beta)$, and Cauchy bounds the second by $CJ^2/\beta$. Using a global distance to the nearest bad square instead would have an unsummable inverse-square cost in dimension three.

To descend to the torus, use two cuts in each axis separated by half the side. In each chart use a straight lift with a scalar weight zero at distance $\le s/16$ from a cut and one at distance $\ge s/8$ in every axis, with linear ramps multiplied across axes. Take the direct sum over the eight charts with these weights. At least one weight equals one, and changing weights costs $O(s^{-2})$ in squared discrepancy. Across a cut both endpoint weights of its chart vanish. Normalize the final coefficient rows to unit norm, which costs a bounded factor. Only finitely many coordinates occur.

Finally apply the projection of [TW97b §9.2](improved97b.md). Multiply the rows by the same column of independent standard Gaussian quaternions and divide the resulting site values by their lengths. Each site output before division is standard and each transported difference is Gaussian with scale equal to the coefficient discrepancy. The squared difference after normalization is bounded by four times the squared difference before normalization divided by the first site's squared length. Hölder with exponents $3$ and $3/2$ and the finite inverse third moment in dimension four bounds its expectation by a constant times the squared discrepancy. These site values give a vertex gauge. Summing yields $E w\le CV(s^{-2}+J^3/\beta)$. Apply PR98 (6) and its constant-per-site comparison to finish (1).

## 4. Controls and decision

For an adverse geometric control take a flat torus row with links $-1$ across one full coordinate cut and identity elsewhere. Its plaquettes are trivial. After every vertex gauge each of the $s^2$ lines around that axis has product $-1$, so its sum of squared chords is at least $4/s$ by telescoping and Cauchy. Consequently $w\ge4V/s^2$. This example tests a deterministic inference from contractible rectangles alone. It does not assert that the Wilson law concentrates on such rows.

[Exact local checks](dyadic98.py) use a pure gauge and three noncommuting twists on a $2\times2\times2$ cell. For all 54 edges the script compares direct interpolation against half the transported parent differences. For a corner returning to the old endpoint coordinate, commuting the extra step past earlier axes takes at most two swaps. At the opposite corner the two parallel steps must also pass any later axes, costing at most four swaps in all. Each swap costs one face chord. Averaging therefore bounds the squared correction by 16 times the maximal squared face chord. Dropping the correction fails on the twisted cell. The script also compares all 256 pairs of two angles from four rational sine-cosine pairs followed by a compulsory stop, and rejects omitting the first cosine. These are same-family checks of the algebra only.

**Decision.** At $s\ge\sqrt\beta$ this reaches subextensive cost for $t=o(\beta/J^3)$. At $s^3\asymp\beta$ the torus term still permits the previous power. The full endpoint remains extensive and allows the massless control of PR98. Keep the rectangle interpolation for the growing interval, and test cancellation in the remaining normalized connected numerator at full strength. Independent review is open. The critical checks are both spatial reflection planes and the coefficient changes near bad squares. Used PR98's prior searches, [TW97b §9](improved97b.md) for transported coefficients and projection, and the same spatial reflections as [MS97c](mixed97c.md).
