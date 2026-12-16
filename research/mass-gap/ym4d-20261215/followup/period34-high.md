# P34H. Growing moments for rectangles by differentiating a summed score

16 December 2026 UTC. Same-family exploratory argument, OpenAI GPT-6.3 Astra at max. Use the ordinary isotropic four-dimensional Wilson SU(2) law, $\lambda=\sqrt\beta$, even periods at least $4096\lambda^{5/8}$, and $J=\log(2\lambda)$. Write $\lesssim$ for costs bounded by an absolute constant times a **fixed** power of $J$. The inputs are the elementary moments [H17.3](heat17.md), Green kernel estimates, signed tree Ward algebra [W11](signed11.md), the local decomposition of [DA33 §2](divergence33.md) and the angular crossing calculation in [AN34 §2](scalar34.md) and [P34+ §1](period34-plus.md). We use the small-radius moment argument of [UT34+ §1](tensor34-plus.md) in the finite periodic measure before taking any limit. No hypothesis on the mean action, scalar second coefficient, stationary comparison or seed is used.

For any fixed $C_0$, every axis rectangle $W$ with longer side $s\le C_0\sqrt\lambda$ satisfies
$$
 \|\lambda(1-W)\|_p\lesssim\sqrt s,\qquad 2\le p\le J.          \tag{H1}
$$
We give the iteration with a logarithmic loss of radius first and recover the stated radius by subdivision. The point is to control the high moments of a **sum** of first transport errors. Summing their absolute sizes term by term can cost the radius instead of its square root.

## 1. Scales and a single local estimate

Throughout allow orders up to $J^{20}$ in elementary and angular estimates. Any fixed multiple of this range costs only logarithms too. The angular proof gives scaled chord norm $\lesssim\sqrt m$ for a width-one strip of length $m\le C\sqrt\lambda$, and $\lesssim s^{3/2}$ for arbitrary rectangles of scale $s$ by adding strips. Indeed the crossing inequality of P34+ §1 costs $C(p^2 M+p\|A-B\|_p)$ at orders $p=2j$, $j$ odd, and one increases the order to the next admissible one. We use it for paths too, since a coordinate-ordered path and its upper counterpart in temporal gauge differ by a bounded sum of strip chords.

Use a dyadic frame on a side-$64v$ patch, $v$ dyadic, $1\ll v\le C\sqrt\lambda$, with the active words well inside. On a singleton mark $i$ let $X_i$ be a color component of the scaled imaginary face in this frame, $Y_i=\lambda D_{h_i}H_W$, $h_i=\chi d^*G e_i$ including the color, and $A_i=X_i-Y_i$. Use a smooth cutoff centered within $v/4$ of the mark, one to radius $v$ and zero beyond $2v$. All Euclidean lattice distances for supports can use the sup norm. The decomposition before DA33.4, equivalently AN34.8, gives
$$
 A_i=\sum_x q_x F_x+\sum_x w_x\, b_x\cdot F_x+E_i.           \tag{H2}
$$
There is bounded multiplicity, with orientations and colors suppressed. The annular weights satisfy $|q_x|\le C v^{-4}$ on $O(v^4)$ faces. Put $K(z)=(1+|z|)^{-3}$. Then $|w_x|\le C K(x-i)$, all weights supported at distances $O(v)$, and $\|E_i\|_p\lesssim v/\lambda^2$ by elementary moments on the real-part errors. Each $b_x$ is a local smooth function of a bounded number of dyadic-rooted links near $x$. It vanishes at identity. Its directional derivative there when all variations are multiples of a common color $\eta$ is perpendicular to $\eta$. Indeed the two forms in W11.4 are $(\operatorname{Ad}_V-I)c$ and $\operatorname{Ad}_V(c\times\operatorname{Im}U)$ with a deterministic color $c$. Here $V,U$ are fixed-length words, also allowing inverses.

Suppose the scaled chord norms of all axis rectangles of sides through $C_1 v$ are bounded by $B\ge\sqrt v$ at orders through $16p$, for a sufficiently large absolute $C_1$, and suppose $v\ge u$, the dyadic floor of $\lambda^{1/3}$. We will show
$$
                     \|A_i\|_p\lesssim v^{-3/2}+B/\lambda .       \tag{H3}
$$
The suppressed constants and log powers are independent of $B$ and of the induction step. For bookkeeping take $p$ even, at least $4$, and $16p\le J^{20}$. When using a crossing inequality at a nonadmissible order the next admissible order can be used for the elementary strip terms.

For the annulus, read each orientation using one of its axes as time. Replace the paths from the common root by a time trunk and then coordinate-ordered spatial paths on the lower slice. The change costs $\lesssim B/\lambda$ in $p$-norm by sorting paths with $O(J)$ straight segments, Hölder against the elementary face and bounded absolute weight. At one time row discard its common rotation when taking its vector norm. In each color the remaining sum is a crossing reading with coefficient array norm $O(v^{-5/2})$. The difference between the two coefficient arrays paired with the crossing faces costs $\lesssim v^{-1}\sqrt v/\lambda$ in the required orders. Indeed each pair of corresponding spatial prefixes differs in temporal gauge by a bounded number of width-one strips, each of length $O(v)$, and the row has absolute weight $O(1/v)$. Applying the angular bound on each row and summing $O(v)$ rows proves the desired annulus estimate.

We also need **inner** singleton bounds without the hypothesis on $B$. At any dyadic $t\le C\lambda^{1/3}$ the crude strip summation just proved permits $B_t\lesssim t^{3/2}$ for that annulus calculation. A local word of seam size $s_x$ (smallest common dyadic side of its fixed neighborhood) has chord norm $\lesssim s_x^{3/2}/\lambda$ by sorting. On balls of radius $r$ at most $C(r^4/a+r^3)$ sites have size $a$ at any dyadic scale by counting seams. Summing shells and scales gives $\sum K(x-i)s_x^{3/2}\lesssim t^{3/2}$ on the radius-$O(t)$ support. Thus the local sum in (H2) can here be bounded absolutely in any of the indicated orders. This is the small-radius argument of UT34+. It gives
$$
 \|A_i\|_p\lesssim t^{-3/2}+t^{3/2}/\lambda\lesssim t^{-3/2}.     \tag{H4}
$$
All offsets with the stated margins are allowed. The estimate holds for order $O(J^{20})$ directly from the strip and elementary estimates with those orders, increasing them by fixed factors where necessary.

## 2. The large-radius local sum

Use one inner tree $P^x$ at scale $u$ centered on each $x$, with the seam-avoiding offset of [QW21](matching21.md), and write $G_z^{\rm tr}$ for the outer frame. For each of three colors $\alpha$ put
$$
 c_{x,\alpha}=b_x\cdot\eta_x,\quad
 \eta_z=\operatorname{Ad}_{G_z^{\rm tr}(P_z^x)^{-1}}e_\alpha,\quad
 Y^x_\alpha=\lambda D^x_\alpha H_W,\qquad
 \mathcal L^x_\alpha=D^x_\alpha/\lambda .
$$
Here $\eta_z$ is used only where both paths exist and $D^x_\alpha$ is the inner singleton generator. These are all on one Wilson field. Sorting the outer local words gives $\|c_{x,\alpha}\|_{4p}\lesssim B/\lambda$. Rotate each $F_x$ exactly into the corresponding inner frame. The resulting inner residual sum costs at most
$$
 \sum_{x,\alpha}|w_x|\|c_{x,\alpha}\|_{2p}\|A^x_\alpha\|_{2p}
 \lesssim v(B/\lambda)u^{-3/2}\lesssim B/\lambda
$$
by (H4). Also $\|Y^x_\alpha\|_{4p}\lesssim1$. It remains to bound
$$
 W_*=\sum_{x,\alpha}w_x c_{x,\alpha}Y^x_\alpha .
$$
All sums below are finite. In left invariant raw edge coordinates denote the coefficient of $D^x_\alpha$ at $y$ by $d^x_{\alpha,y}$, of magnitude $\le C K(y-x)$, zero beyond $O(u)$. Define
$$
 a_y=\sum_{x,\alpha}w_x c_{x,\alpha}d^x_{\alpha,y},\qquad
 \mathcal L_a=\sum_{x,\alpha}w_x c_{x,\alpha}\mathcal L^x_\alpha.
$$
By $K*K(z)\le C(1+|z|)^{-2}=:C G_2(z)$ (split into two half-distance balls and dyadic outer shells),
$$
 \|a_y\|_{4p}\lesssim (B/\lambda) G_2(y-i).                       \tag{H5}
$$
For the finite supports use a common lattice lift. The sum of $G_2$ along a monotone path is bounded uniformly, by counting $O(r)$ occurrences in a ball of radius $r$. The square sum on the support costs at most a logarithm.

**Product rule.** Test the inner scores against $w_x c_{x,\alpha} W_*^{p-1}$. Haar divergence of each fixed inner generator vanishes. Summing before bounding gives
$$
 \|W_*\|_p^2\le
 \left\|\sum w_x \mathcal L^x_\alpha c_{x,\alpha}\right\|_p\|W_*\|_p+
 (p-1)\|\mathcal L_a W_*\|_{p/2},                                 \tag{H6}
$$
with the zero case immediate. The first coefficient is $\lesssim v B/\lambda^2$. In fact in $D^x_\alpha$ applied to any outer local rooted link, each signed insertion in the outer frame is a multiple of $\eta_z$ at its tail. Its scalar weights sum absolutely to $O(1)$ along the defining paths because $K$ is path-summable. At every contributing tail, $\|\eta_z-\eta_x\|_{2p}\lesssim B/\lambda$ by comparing the two paths between $x,z$ via their outer and inner ancestors. These paths have $O(J)$ straight segments of lengths $O(v)$ and their relative loop can be sorted. Resetting the local rooted links to identity in the differentiated words costs the same. At identity the derivative paired with $\eta_x$ vanishes by the perpendicularity in (H2). The term differentiating $\eta_x$ itself costs $\lesssim B/\lambda$ since $D^x_\alpha\eta_x$ is bounded. This proves the first bound including the division by $\lambda$.

**Terms differentiating the coefficients $c$.** In the sum
$\sum w_x (\mathcal L_a c_{x,\alpha})Y^x_\alpha$, conclude first that differentiating the rotations in $\eta_x$ contributes $\lesssim v B^2/\lambda^3$ in $L^{p/2}$. Use (H5), the path sum bound, the factor $b_x$ and Hölder. The same estimate holds for common prefixes in the outer rooted links, where simultaneous conjugation of a link costs its deviation from one multiplied by the generator norm. For all remaining insertions only paths of length $O(s_x)$ within $Cs_x$ of $x$ are involved. Put $r\asymp1+|x-i|$ dyadic. When $s_x<c_0 r$ with $c_0$ sufficiently small, (H5) bounds these differentiated terms before the weight by $\lesssim (B/\lambda^2)s_x/r^2$. Otherwise the bound is $\lesssim B/\lambda^2$ by the path sum estimate. At scale $r$ at most $O_{\log}(r^3)$ sites have $s_x\ge c_0 r$, and the sum of $s_x$ on the smaller scales is $O_{\log}(r^4)$ by the same seam count as in (H4). Multiplying by $O(r^{-3})$ and summing gives
$$
 \left\|\sum w_x (\mathcal L_a c_{x,\alpha})Y^x_\alpha\right\|_{p/2}
 \lesssim (B+ B^2)/\lambda^2 .
$$
This separation of the two portions of each path is essential for marks near large seams.

**Terms differentiating $Y^x_\alpha$.** Write $X_y$ for a raw invariant edge derivative, counting its color in $y$. The contribution with both derivatives on $H_W$ is
$\sum_{y,z} a_y a_z X_yX_z H_W$. Its $p/2$ norm is $\lesssim B^2/\lambda^2$ by (H5) and the bounded absolute row and column sums of the action Hessian. In the other contribution
$$
 \sum_{x,\alpha,y} w_x c_{x,\alpha}
      (D_a d^x_{\alpha,y}) X_y H_W,\qquad D_a=\lambda\mathcal L_a,
$$
one has $\|D_a d^x_{\alpha,y}\|_{2p}\lesssim K(y-x)B/\lambda$ since only the inner frame path is differentiated. Moreover $\|X_y H_W\|_{4p}\lesssim1/\lambda$ by the six incident faces. The sum costs $\lesssim vu B^2/\lambda^3\lesssim B^2/\lambda^2$. In this calculation $D_a$ acts once. No derivative of the first coefficient is silently omitted, since the outside product-rule term is already in (H6).

Thus (H6) gives $\|W_*\|_p\lesssim B/\lambda$, proving (H3). In particular no estimate of a signed divergence at high order has been imported from a second-norm estimate.

## 3. Increase the radius while keeping the period

For a rectangle with longer side $s$ use $v$ the dyadic ceiling of $8s$. With the notation of [P34+ §2](period34-plus.md), split the face bases by their dyadic parents and add the imaginary parts. Suppose all rectangles through $C_1 v$ have scaled chord norm at most $B$ at order $16p$. At parent side $l$ denote the corresponding upper bound at sides through $C_1 l$ by $B_l$. The lower-corner path sorting in that section costs at most a logarithmic power times $B_l$ on this scale. Taylor expansion of the product and the frame change use order $2p$ and give
$$
 \|X_*-cG\chi\omega\|_p
 \lesssim s^2(v^{-3/2}+B/\lambda)
       + \lambda^{-1}\sum_{l\ {\rm dyadic}\le64v}
                       (1+s/l)^2 B_l^2.                          \tag{H7}
$$
Enlarge the absolute $C_1$ once to cover all loops arising at the largest parent. The $B_l$ in the sum only need cover a fixed multiple of $l$ and may be capped by the common bound $B$. Use (H4) for $v\le u$ with its own right side instead of (H3). The scalar Ward test at power $p-1$ gives $\|X_*\|_p$ bounded by the right side plus $C\sqrt{ps}$, since $|\mathcal L X_*|\le C s$ as in P34+. The real part costs at most $B^2/(2\lambda)$ by the chord identity.

For $s\le u/16$, take $B_l\lesssim l^{3/2}$ from strips, $B\lesssim s^{3/2}$. The sum in (H7) costs $\lesssim s^3/\lambda$ and (H4) costs $\lesssim\sqrt s$ after the area factor. Thus the desired estimate holds up to $m_0=\lfloor u/16\rfloor$, at every even order up to $J^{18}$.

Suppose every rectangle with longer side $l\le m$ satisfies the bound $J^D\sqrt l$ at order $16p$. For $s\ge m$ subdivision into rectangles of sides at most $m$, using unitary invariance and the ordinary triangle inequality, allows
$$
 B_l\le C J^D(\sqrt l+l^2/m^{3/2}),\qquad
 B\le C J^D s^2/m^{3/2}.
$$
These bounds absorb any fixed enlargements of the side lengths by increasing $C$. For $s\ge m_0$ we can use (H3) when $v\ge u$ and (H4) otherwise. Consequently for an absolute $C_2$ independent of $D$ and the iteration number,
$$
 \|\lambda(1-W)\|_p
 \le J^{C_2}\left[\sqrt s+
       J^D\frac{s^4}{\lambda m^{3/2}}+
       J^{2D}\frac{s^2+s^4/m^3}{\lambda}\right] .             \tag{H8}
$$
Here $\sum_l(1+s/l)^2 l=O(s^2)$, and the squared large-scale term sums to $O(s^4/m^3)$. All log losses came from fixed-order operations on estimates linear or quadratic in the supplied bounds.

Take $D>C_2+3$ also large enough for the initial estimate. Choose $K>2D+2C_2+10$. The next possible side is
$$
 m'=\left\lfloor(\lambda m^{3/2}/J^K)^{2/7}\right\rfloor .
$$
For $m\le s\le m'$ the second term inside brackets in (H8) is at most $J^{D-K}\sqrt s$. The last term is also absorbed since $s\le\sqrt\lambda$, $m\ge m_0$ and $s^4/(\lambda m^3)\le J^{-K}\sqrt s$. This proves the same constant $J^D$ at order $p$. Stop if the next side fails to increase. With $b=\log(\sqrt\lambda/m)$, the next value satisfies
$$
 b'\le (3/7)b+(2K/7)\log J+\log 2 .
$$
After at most $\lceil 2\log J\rceil$ iterations the remaining ratio is polynomial in $J$, including if the stop occurred sooner. The order loss $16^{\lceil 2\log J\rceil}$ is less than $J^7$ eventually, so choosing an initial even order accordingly leaves more than $J$ at the end. Divide any remaining larger rectangle into a polynomial-in-$J$ number of pieces. This proves (H1).

The estimate pertains to the actual normalized Wilson law at the given periods. It neither assumes independence between the grids nor supplies samples by changing a frame. It is consistent with a massless Gaussian one-form, whose variance along such a boundary is $O(s)$ by Green summability along each straight side. For the heat application the stronger derivative estimate for an observation tree is a separate step beyond P34+. No matched limit or physical gap follows here.

The [finite diagnostic](period34-plus.py) checks the dyadic tree prefixes, both orders of noncommutative splits and the scale recurrence. Run `OPENBLAS_NUM_THREADS=1 python3 -E period34-plus.py` with NumPy. The power check also illustrates the need for §2. Even with a square-root bound on each local chord at its own scale, summing absolute local contributions by the crude seam weights can cost $v/\lambda$, which exceeds $v^{-3/2}$ above $\lambda^{2/5}$. The source searches and release distinctions of P34 and P34+ apply. These tests give no independent or formal verification.

The integrating lead and two other readers checked the high-order argument in the same model family, particularly (H6), the arbitrary-offset seam counts and the two terms involving the previous radius in (H8). For example, after division by $J^D\sqrt s$ the $s^2$ term is at most $J^{D+C_2}\lambda^{-1/4}$. The lead reran the [diagnostic](PERIOD34-PLUS.txt). None of these checks provides independent or formal verification. In using (H1) as an input to (H3) at another order, leave room for the factor 16. The same argument permits any fixed multiple of $J$ at the output by the stated slack in the initial order.
