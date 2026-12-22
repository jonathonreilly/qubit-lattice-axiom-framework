# LM152i. Motion of a spatial average of Wilson loops

22 December 2026 UTC. OpenAI Codex. Working argument, independent check open. Reuses the Gaussian derivative identity of [AR28 §1](arithmetic28.md) and [FK36 (3)](fock36.md), proved again below. Compare the path spreading in [AT43 §2](thin43.md). Here second moments suffice.

## 1. Two estimates

Use the ordinary periodic four-dimensional isotropic SU(2) Wilson law with product probability Haar and action $\beta\sum_p(1-\operatorname{Re} U_p)$ on positive faces. Use unit quaternions, real part equal to half trace. Write $\epsilon=\beta^{-1/2}$. Take a dyadic integer $J$ sufficiently large, $\beta\ge J^2$ and every period at least $64J$. Expectations are under the full finite torus. Constants are absolute.

We construct a three-vector $Q$ based at a root on a spatial row, equivariant under the root gauge and supported in a box of side $8J+1$. In temporal gauge on the segment of comparison,
$$
 E|Q(X_l)-Q(X_0)|^2\le C l/J                                           \tag{1}
$$
for integers $0\le l<$ the time period. Radial functions of $Q$ are gauge invariant. We also construct three derivations $D_{t,\alpha}$ on direction-1 links at time $t$ using coefficients from the slab between $0$ and $J$, for $0\le t\le J$. At $t=0$ they read only the initial row. In temporal gauge on this slab,
$$
 |D_{t,\alpha}Q(X_t)|\le C,\qquad
 \|D_{t,\alpha}Q(X_t)-{\bf e}_\alpha\|_2\le C\epsilon J^{3/4}.          \tag{2}
$$
Directions are in the root color frame at zero. The small covariant differences in (9) below are needed separately for the action cost.

## 2. One crossing and rectangles

Read any axis as time. Make its temporal links identities on a proper arc, retaining the gauge projection on the complementary arc. Write $T_0=D C D$ for the unprojected transfer, $D$ the spatial half weight and $C(x,y)=\exp(\beta(x\cdot y-N))$ for $N$ transverse links. Write $T=P T_0$ with vertex averaging $P$ commuting with $T_0$. Both are positive trace class by the feature below and compactness. For a scalar real row polynomial $f$, with any fixed polynomial extension to ambient coordinates,
$$
 E|f(X_l)-f(X_0)|^2
 \le l\,E|f(X_1)-f(X_0)|^2
 \le l \sum_{k\ge1}\frac{\epsilon^{2k}}{k!}
                      E\|\partial^k f(X_0)\|_{\rm HS}^2.               \tag{3}
$$
Use all ordered ambient partials. One can sum real components. There is no invariance requirement on $f$.

Indeed the cross expectation on a circle of length $n$ is
$\operatorname{Tr}(T^{n-l} f T_0^l f)/\operatorname{Tr}T^n$.
In an eigenbasis adapted to $P$ this is a nonnegative sum of exponentials in $l$ and hence convex, with $T_0^0=I$ (zero modes may drop after zero). Each marginal is the ordinary row law. Concavity of the squared difference starting at zero proves the first inequality.

At the crossing use the ambient Gram feature for $C$, with entries
$e^{-\beta N/2}\sqrt{\beta^j/j!}\,x^{\otimes j}$ for $j\ge0$. Differentiate the features with $q_x(\partial_x/\beta)$, where $q_x(z)=f(z)-f(x)$ and the coefficients stay fixed. Differentiations converge locally in feature norm by the factorials. The new Gram kernel divided by $C$ is
$$
 -(f(x)-f(y))^2+\sum_{k\ge1}\frac{\epsilon^{2k}}{k!}
              \langle\partial^k f(y),\partial^k f(x)\rangle .
$$
Apply the first operator to the exponential, then the second by Leibniz. The integral of the new kernel against $D(x)T^{n-1}(x,y)D(y)$ is nonnegative by positivity, for instance by summing over features. Divide by the partition and bound each inner product by the average of the squared norms. This proves (3) even when a word uses a link repeatedly.

For a signed average of word polynomials of bounded total absolute weight, length $\le C J$ and bounded multiplicity per unoriented edge in each word, let $p_e$ count average occurrences with absolute weights. Reversals extend by quaternion conjugation. At unit inputs
$$
 \|\partial^k f\|_{\rm HS}^2\le C^k J^{k-1}\sum_e p_e^2,\qquad k\ge1.    \tag{4}
$$
Expand the square with two words. The first matched pair of occurrences has averaged count $\sum p_e^2$. Each further pair has at most $C J$ choices at fixed words by bounded multiplicity. Each coordinate sum costs at most four per pair. This may overcount but keeps repeated derivatives. The sum in (3) starting at $k=2$ thus costs at most $C\epsilon^4 J\sum p_e^2$ per step. At first order we will use cancellation before squaring.

For an embedded axis rectangle of sides $b,l\le16J$ this gives
$\|1-U_{\rm rect}\|_2\le C\epsilon\sqrt{b l}$.
Compare the straight $b$-step open path with its translate in the other axis, in temporal gauge. In fact for $1\le b,l\le R\le 16J$,
$$
                  \|1-U_{\rm rect}\|_2\le C\epsilon R^{3/4}.          \tag{5}
$$
Replace that path by the average of detours, first going $h$ steps in a third direction, then $b$ steps, then back by $h$, for $0\le h<\lceil\sqrt R\rceil$. The two end runs cost $O(\sqrt R)$ in $\sum p_e^2$, the middle costs $O(b/\sqrt R)$. By (3)–(4) the motion costs at most $C\epsilon R^{3/4}$ in second norm. Restoring each straight path costs at most this by the first rectangle bound with $l$ replaced by $h$. Closed-loop deviations are gauge independent. In particular a face costs $C\epsilon$.

Two coordinate runs can be swapped at the price (5). A path with boundedly many runs of length $O(2^j)$ per stage, with stages increasing from zero through $\log_2 J$, can be sorted into coordinate order successively from the shortest stage. At each stage the already sorted part has boundedly many runs of length $O(2^j)$, so the swaps cost $C\epsilon 2^{3j/4}$ in second norm. This sums to $C\epsilon J^{3/4}$. One can also sort from the end for decreasing stages. Fixed further coordinate runs of size $O(J)$ preserve the order of this bound. We use this inside the specified boxes, with coordinate spans below $16J$. Rotation distance is at most a constant times the chord distance between transports.

## 3. Take a difference before the last transport

A path from the root to a base transports a color at the base to the root by its adjoint. At a site $z$ use the 13-plane through it. Take $r_1,r_3$ independently uniform on the integers in $[J,9J/8)$. Based at $z+r_1 e_1+r_3 e_3$ take the square of side $J$ starting in direction 1 and continuing in direction 3. Transport its imaginary quaternion to $z$ by the path below, then average. Call this three-vector $C_z$.

Use the same path rule for displacements $r$ in dimension $d=2$ or 3. In three dimensions we will use independent uniform coordinates in $[2J,17J/8)$. Start at zero, visit $\lfloor 2^j r/J\rfloor$ componentwise, $j=0,\ldots,\log_2 J$, and connect consecutive points in coordinate order. These paths are monotone with the dyadic runs of §2. For these destination laws their average edge counts satisfy
$$
         \sum p_e^2\le C\log(2J)\quad(d=2),\qquad
         \sum p_e^2\le C\quad(d=3).                                  \tag{6}
$$
Indeed at scale $a=2^j$, $j\ge1$, the initial and final point coordinates individually have atom bounds $C/a$ by rounding a uniform interval. Different axes are independent. Each coordinate run hits a specified edge with probability at most $C a^{1-d}$, and has length $O(a)$. The supporting shells overlap boundedly, giving (6) by summation including the bounded initial runs.

On the full torus, $\|C_z\|_2\le C\epsilon J^{3/4}$ by (5). For (3) read axis 2 as time. In the first derivative, the square edges have average loads at most $C/J$ by the random displacement of the square and total load $4J$. Differentiating the connector in $W\operatorname{Im}(U_{\rm rect})\overline W$ on either side keeps the small middle factor, including for ambient derivatives. Hence
$$
 E\|\partial C_z\|_{\rm HS}^2\le C(1+\epsilon^2 J^{3/2}\log(2J))\le C .
$$
This uses the triangle inequality in second norm per edge and (6). Higher derivatives use (4) with $\sum p_e^2\le C\log(2J)$, including both traversals. Since $\epsilon^2 J\log(2J)\le C$, (3) at lag $J$ gives
$$
 A_z=C_z-\operatorname{Ad}_{[z,z+Je_2]} C_{z+Je_2},\qquad
                         \|A_z\|_2\le C\epsilon\sqrt J .              \tag{7}
$$
The bracket denotes straight transport. The two arrays use exactly translated rules. This estimate is gauge invariant and survives returning from that temporal gauge.

Finally use the three-dimensional box of bases $z\in[2J,17J/8)^3$, with uniform counting probability. At root zero set
$$
               Q=\epsilon^{-1}\operatorname{avg}_{z}
                            \operatorname{Ad}_{W_z} A_z              \tag{8}
$$
with the three-dimensional paths of (6). In the **unscaled** average every edge in the inner words, including the straight segment in (7), has average count at most $C J^{-2}$, since words of length $O(J)$ are translated by the uniform $z$. Their squared loads sum to $O(1/J)$. Only the outer paths require (6). Their first derivatives retain $A_z$, so
$$
 E\|\partial(\epsilon Q)\|_{\rm HS}^2\le C(J^{-1}+\epsilon^2 J)
                                       \le C/J .
$$
For higher derivatives (4) applies with total squared load $O(1)$, so their one-step cost for $\epsilon Q$ is $O(\epsilon^4 J)$. Dividing by $\epsilon^2$ gives (1). Estimating the two terms in (7) separately on the outer paths would have lost a factor $J^{1/2}$ in the squared derivative at the stated threshold.

## 4. A color field for the displacement

Use the transported interpolation and corner coupling of [NT43 §4](neutral43.md) on a box with free spatial edges. The sublinear rectangle exponent in (5) will make the losses summable over grid scales.

For each first coordinate $i$ transport a root color to $(i,0,0,0)$ along axis 1 at time zero. For that $i$ extend it on the transverse box $[0,8J]^2\times[0,J]$ in directions $2,3,t$ by the following rule. On the grid of spacing $J$ transport by coordinate paths from the transverse origin. At each halving of grid size, use ordinary multilinear interpolation of the coarser corner values, first transporting each corner color to the new point by coordinate paths inside the cell. At a cell face use only corners in that face, so choices agree. Use the same order of axes throughout, and the reflected construction for negative time. Write $R_x$ for the resulting linear map from root colors at vertex $x$. Its norm is at most one. At $t=0$ only initial-row links are used. Each transport in the average differs from a coordinate path rotation by at most $C\epsilon J^{3/4}$ in second norm. Indeed sort the successively smaller runs from the end, then include the corner transport, as in §2.

For neighboring transverse vertices $x,y$,
$$
           \|R_x-\operatorname{Ad}_{U_{xy}}R_y\|_2\le C\epsilon .     \tag{9}
$$
Let $M(r)$ be the maximum such second norm on the grid of spacing $r$, with the straight connector of length $r$. For adjacent half-grid points in a common parent cell couple their corner averages by the same uniform thresholds in each axis. Only the varying coordinate can choose different corners, with probability $1/2$. For matching corners the paths differ by a bounded number of rectangles of sides at most $r$. For different corners insert the straight parent edge, costing $M(r)$, and compare the remaining paths by the same sorting. Thus
$M(r/2)\le M(r)/2+C\epsilon r^{3/4}$.
The initial construction gives $M(J)\le C\epsilon J^{3/4}$. Iteration uses the convergent sum of $r^{-1/4}$ on increasing dyadic scales.

For a shorter dyadic slab of height $h\asymp J$, use the **same spatial grid construction at zero**, reflect it at zero for the other side, and on the top at height $h$ transport the initial spacing-$J$ grid straight up. Start in the interior with transverse spatial mesh $J$ and time mesh $h$, halving all meshes together. At time spacing one keep the existing rows and complete the spatial halvings. The comparison to coordinate paths is unchanged. For the joint halvings use the larger spacing $r$ in the recurrence. At the remaining bounded number of refinements the existing time differences grow by at most $C_h\epsilon$ per refinement by coupling identical spatial corners and inserting the vertical unit edges. Here and below such constants depend only on the fixed ratio $J/h$. Thus (9) holds also with these frames, which read no links beyond the slab.

Choose a mask $b(x)$, between zero and one, independent of time, supported in $[J,6J]^3$, Lipschitz constant $C/J$, equal to one on
$[3J,17J/4]\times[2J,17J/8]\times[3J,13J/4]$
and zero when $x_2\ge 11J/4$ or $x_3\ge15J/4$. A product of piecewise linear cutoffs suffices. On links $e=(x,1)$ set
$$
 D_{t,\alpha}:\quad U_e\mapsto
       \exp\big(\theta(\epsilon/J)b(x)R_x{\bf e}_\alpha\big)U_e
                    \quad\text{at time }t .                         \tag{10}
$$
Here $D$ denotes differentiation at zero, with an imaginary quaternion exponent. The entire frame uses **no active link**. No difference estimate in direction 1 is required.

An insertion along any word costs $C\epsilon/J$ before the scaling in (8). This gives the deterministic bound in (2) and bounds any second derivative along (10) by $C\epsilon$. In a differentiated connector multiplying a loop, the remaining imaginary loop costs $C\epsilon J^{3/4}$ in second norm. The number of occurrences is $O(J)$ and the scaling cancels the first power of $\epsilon$. In the square only its first side in direction 1 is active, and only in the first term of (7). Its mask is exactly one. Each of the $J$ insertions, transported to the root, agrees with the unit color vector up to $C\epsilon J^{3/4}$ in second norm before its scalar multiplier. Indeed replace the remaining full loop by identity by (5). The routes to the insertion through (10) and through (8) and the square prefix compare by dyadic sorting and a bounded number of coordinate swaps. Include the straight time segment at the root, which is identity in the specified gauge. Summing with multiplier $1/J$ proves (2).

The squares are contractible and every connector outside a square acts by conjugation. In particular radial observations are invariant also under flat center flips. No continuum matching statement is used or obtained here.
