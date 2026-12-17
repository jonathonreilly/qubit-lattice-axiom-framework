# NT43. Many slow neutral levels in a small periodic box

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, neutral43, with the direct norm argument of neutralcheck43 in §8. Exploratory argument from [AR28.1](arithmetic28.md), [FK36 §1](fock36.md), [FC43](fancheck43.md) and the path and Fourier ideas of [FW43](fan43.md) and [SP43 §3](spread43.md). No assumed heat bound, matching, small-field law or empirical input. The flat-neutral sector here still contains functions of noncontractible loops.

## 1. Claim and plan

Use probability Haar, the ordinary four-dimensional isotropic pure Wilson SU(2) action $\beta\sum_p(1-\operatorname{Re} U_p)$ with half trace, a periodic spatial cube of even side $n\ge 8$ and infinite time first. Let $R^0$ be the physical transfer at its actual Perron normalization, restricted to invariance under the three flat center flips. Use the stationary representation on the slice law $\pi$. Fix $0<e<1/2$ and take
$$
              \beta\longrightarrow\infty,\qquad n\le\beta^{1/2-e}.
$$
For all sufficiently large $\beta$ there is a centered neutral spectral subspace of dimension at least $c_e\beta^{27e/160}$ with spectrum in $[1-d,1]$ where $d=\beta^{-e/32}/n$. In particular, throughout this subspace for every nonzero $v$, every integer wait $j\ge0$ and every integer increment $b\ge1$,
$$
 \frac{\langle v,(R^0)^{j+b}v\rangle}{\langle v,(R^0)^jv\rangle}
       \ge(1-d)^b,\qquad
 \operatorname{Tr}(R^0)^b\ge1+c_e\beta^{27e/160}(1-d)^b.              \tag{1}
$$
In particular the **neutral** heat diverges at fixed aspect. At spacing $a$ with $an$ bounded below, the ratios at fixed positive physical intervals tend uniformly to one. This does not put the unsmoothed first crossing on these boxes, nor identify a single one of these levels in a local continuum spectrum.

Sections 2–7 give the weaker dimension exponent $e/192$ and a separate small-interval estimate. Section 8 gives $e/32$ with the same parameters and then the displayed exponent with a longer time slab.

The earlier [WD38 §2](wind38.md) test needs a winding deficit above the ultraviolet noise of a straight path. Here a reversible change of variables spreads the angle, even when it is very close to a center element. We use many cosine functions of the angle. A dyadic choice of detours controls all derivative orders even for growing powers. The norm floor is for the vector of all these functions on a set of probability at least $1/3$, including its distance from every low dimensional linear space.

Use an ordinary periodic time circle of even length $N$ as large as necessary before taking $N\to\infty$ at fixed $n,\beta$. Write $Q$ for this law, $L=\log(2\beta)$ and $A=\sqrt{L/\beta}$. For each fixed $p\ge1$, [FC43 (1)](fancheck43.md) bounds the $2p$ norm of a coordinate rectangle chord of sides $i,j$ by $C_p\sqrt{ij}\,A$ in the ranges below. Spatial lengths up to a whole period are allowed by cutting into at most four rectangles with lengths at most half their periods, using bi-invariance and cancellation. The time lengths used below are at most $2\ell$ with $N>4\ell+4$. All the lengths are below $\beta$ eventually. Identical sides traversed backwards cost zero.

## 2. Paths with controlled intersections at every order

Take a half winding of $m=n/2$ links in $x$ with detours in $y$ at $z=t=0$. The horizontal heights $h_i$, $0\le i\le m-1$, are integers, with zero first and last height. Join successive horizontal edges vertically. To choose them, take all dyadic positive integers $r\le m$ and all multiples $c$ of $r$ for which $[c-r,c+r]\subset[0,m-1]$. With independent uniform $u_{r,c}$ on $[0,1]$ set
$$
 h_i=\left\lfloor\frac1{2D}\sum_{r,c} u_{r,c}(r-|i-c|)_+\right\rfloor ,
 \qquad D=1+\lfloor\log_2 m\rfloor .
$$
At most two tents per scale have nonzero slope at any noninteger point. The heights are 1-Lipschitz and the paths use each edge at most once. These auxiliary random variables specify a deterministic finite convex combination. For the second half use the reflected, reversed prescription. The two halves use disjoint link sets.

For two independent paths in the same half let $J$ count their common unoriented links. For every integer $q\ge1$,
$$
                      \mathbb E J^q\le q!(C L^2)^q.                \tag{2}
$$
Indeed, given the whole second path and the values of the first at previously queried positions, a new height at distance $s\ge1$ from the nearest queried position or endpoint has point masses at most $C D/s$. For $s\ge2$ use the largest dyadic $r\le s/2$, with $c$ the nearest multiple. The support stays inside the interval and avoids the queried positions, and the unfloored coefficient is at least $r/(4D)$. For $s=1$ the bound is trivial. At a horizontal step or at its preceding vertical column, sharing a link requires $|h_i-h'_i|\le1$. Thus $J$ is at most twice the count of these near coincidences. Sum the $q$-th power over sorted positions with a factor $q!$. After the preceding position $j$ (initially zero), the conditional near-coincidence bound at $i\ge j$ is at most
$C D[(1+i-j)^{-1}+(m-i)^{-1}]$,
including equal indices and endpoints. Its sum is at most $C L^2$ uniformly in $j$. Iterate to get (2). For opposite halves $J=0$.

Let $Y$ be each half's averaged quaternion. Use $V=Y/|Y|$ with the straight half when $Y=0$, and
$$
 U=Y\sum_{r=0}^{p-1}\binom{2r}{r}4^{-r}(1-|Y|^2)^r
$$
for a fixed integer $p>2/e$. Write $H$ and $B$ for the full products of the two $V$ and two $U$, respectively. All bounded path comparisons in what follows also hold for any prefix on the unwrapped winding, comparing with the straight $x$ prefix followed by the final $y$ adjustment. The $2p$ norm of their chord is at most $C_p n L A$. To see this for a single path, recursively replace heights in each half or truncated half by the interval minimum as in FW43 §2. A raise on a child of length at most $s$ in a parent of length $s$ sweeps a rectangle with both sides at most $s$. Keep the vertical connection at the unfinished end. The sum of parent lengths per generation is at most $2n$, with $O(L)$ generations. This gives the bound by Minkowski, uniformly for each deterministic path. It suffices to average it over paths. In particular for the straight winding $W$ at time zero,
$$
 \|H-W\|_{2,Q}\le C n L A,\qquad Q|H-B|\le C_p(n L A)^{2p}.         \tag{3}
$$
Indeed $|U|\le1$, $|U-V|\le(1-|Y|^2)^p$ by the decreasing coefficients of the inverse square root, and $1-|Y|^2$ is at most the mean squared path distance from the straight product. Also $|V-P|\le 2|Y-P|$ for the unit straight half $P$.

## 3. Even powers on the actual transfer

Let $K=\lfloor\beta^{1/2-e/32}\rfloor$, $0\le k\le K$. For $f_k=\operatorname{Re}B^{2k}$ the ambient derivative sum on unit links satisfies
$$
 \sum_{\alpha\ne0}\frac{\beta^{-|\alpha|}}{\alpha!}
       |\partial^\alpha f_k|^2\le C_p K^2 L^2/\beta=:D_* .         \tag{4}
$$
Use real quaternion coordinates, conjugation for inverses and $Y\bar Y$ for the square norm. For $q$ ordered derivatives assign each to one of the $4k$ half factors. In the squared norm there are at most $(4k)^{2q}$ paired assignments. For each assignment expand **only the hit factors** on each side. Each such factor has a bounded absolute coefficient sum $C_p$ times averages of words in at most $2p$ paths and conjugates. The other factors have norm at most one. Choose one path occurrence per derivative in its assigned word, at most $(2p)^{2q}$ choices in the pair. The two words use independent draws across the two sides. In a fixed occurrence an individual link can be differentiated at most once, with a unit coordinate insertion. Dropping repeated-link exclusions only enlarges the estimate. The number of coordinate lists for these choices is at most $\prod_{i=1}^q 4J_i$, with $J_i$ counting common links in the two paths assigned to position $i$. The $J_i$ may repeat. Hölder and (2) bound its expectation by $q!(C L^2)^q$. The ordered sum is divided by $q!$. Thus the cost at order $q$ is bounded by $(C_p K^2 L^2/\beta)^q$, summable as claimed. Replacing the independent draws across the two sides by the same path would lose the estimate.

Put $F_k$ equal to the average of the $n$ translates of $f_k$ in $z$. These are gauge invariant and flat-neutral since every path has the same relative homology and $2k$ is even. They are bounded by one. Nonempty derivatives of different translates have disjoint supports. Hence [FK36 §1](fock36.md) gives
$$
 \langle F_k,(1-R^0)F_k\rangle_\pi\le D_*/(2n),\qquad
       \|f_k-F_k\|_{2,\pi}^2\le C D_* \log(2n).                   \tag{5}
$$
For the second bound do the [FW43 §4](fan43.md) infrared sum first on the $z,t$ torus. A unit Fourier combination along one direction costs at most $D_*$ for a step in the other by (4), including the positive projected return. The nonzero frequency bound in [CW36 (3)](charge36.md) is $D_* /(1-\cos k_j)$ for each nonzero directional component. Only nonzero $z$ frequencies enter. The maximum absolute normalized frequency $x$ is then at least $1/n$ and the fraction with $x\le s$ is at most $9s^2$ for $s\ge1/n$ since $N\ge n$. Integrating $C D_*/x^2$ and then taking $N\to\infty$ gives (5).

Write $\alpha=\arccos|\operatorname{Re}H|\in[0,\pi/2]$, and introduce coordinate vectors
$$
 V_*(\alpha)=\frac{(\cos(2k\alpha))_{k=0}^K}{\sqrt{K+1}},
 \qquad F_*=\frac{(F_k)_{k=0}^K}{\sqrt{K+1}}.
$$
Telescoping powers in (3) and using boundedness gives
$$
                \mathbb E_\pi|V_*-F_*|^2
            \le C D_* \log(2n)+C_p K(n L A)^{2p}=o(1).            \tag{6}
$$
What remains is a lower bound for the dimension needed to approximate $V_*$.

## 4. A slowly varying color field independent of the links to be moved

Take
$$
 \ell=n\lceil\beta^{e/4}\rceil,\qquad
 \kappa=\beta^{-e/2},\qquad \theta=\beta^{-1/2+e/16}.
$$
Use the event $E$ at the root $(0,0,0,-\ell)$ that the straight $x$ winding $W_x$ there maximizes the imaginary length among the three straight spatial windings at the root. Include ties. Thus $Q(E)\ge1/3$. Choose an imaginary quaternion $J_0$ as follows.

* Off $E$ put $J_0=0$.
* On $E$ with $|\operatorname{Im}W_x|>\kappa$ use $\operatorname{Im} W_x/|\operatorname{Im} W_x|$.
* On the rest of $E$ use an independent uniform unit vector of the imaginary three-space.

The external uniform variable may always be included in $Q$, held fixed in each change of variables. For the convention that a positive path from $v$ to $w$ has product $P$, the map $\operatorname{Ad}_P$ transports color from $w$ to $v$.

At each $0\le x<n$ build a color field $X$ in its $y,z,t$ layer for $-\ell\le t\le\ell$. At coarse points $(x,0,0,t)$ with $t$ a multiple of $n$, transport $J_0$ from the root along $x$ at $-\ell$ first and then along time. The coarse cells have side $n$, with the $y,z$ endpoints identified separately. A coarse $t$ edge has zero covariant difference. For a $y$ or $z$ edge the $L^2(Q)$ norm of this difference is at most
$$
                  C(\kappa+n A/\kappa+\sqrt{n\ell}\,A).            \tag{7}
$$
Indeed at the root, on the small branch all the loops have imaginary length at most $\kappa$. On the other branch the cost for a root loop $W_i$ is $|W_iW_x-W_xW_i|/|\operatorname{Im}W_x|$ by quaternion conjugation. This commutator chord is that of the $n$ by $n$ square. Comparing the translated loop after transport to the root costs two more rectangle chords, $n$ by $x$ and $n$ by $|t+\ell|$. Conjugation by two unit quaternions differing by a chord $s$ differs in norm by at most $2s$. This proves (7) even though the choice of branch depends on the field.

Refine the three coordinate partitions by halving each integer length at least two, rounding the midpoint down. Stop once all lengths are one. At each refinement define the new values by trilinear interpolation of the preceding corner values, transporting each corner to the new vertex by the coordinate path from vertex to corner in the fixed order $y,z,t$. Keep the corner labels in the unwrapped cell, including when two corners label the same periodic vertex. On shared cell boundaries this definition agrees because only the common face is used. Thus $|X|\le1$. For each fine unit edge $v\to w$ in these three directions, with link $Y_{vw}$,
$$
 \|X(v)-\operatorname{Ad}_{Y_{vw}}X(w)\|_{2,Q}
 \le G:=C\left[L A+\frac{\kappa+n A/\kappa+\sqrt{n\ell}\,A}{n}\right],
 \qquad nG\le C\beta^{-e/2} L^{3/2}.                              \tag{8}
$$
To prove it, bound at each level the maximum $L^2$ norm of a transported difference divided by its edge length. For a new edge of length $d$ in a parent cell of maximum side $s$, one has $s/d\le4$ by bisection into comparable lengths. Couple the two sets of interpolation weights by identical corner choices in the perpendicular coordinates and monotone coupling in the edge coordinate, of parent length $h$. The two corner labels differ only there and then with probability $d/h$. In that case compare them along the corresponding parent edge. By Minkowski the contribution after division by $d$ is bounded by the preceding maximum, with factor one. The path discrepancy from the comparison costs a bounded number of coordinate rectangles of sides at most $s$, hence $C s A$ before division by $d$. Indeed move the segment in the edge coordinate past the perpendicular segments by rectangle swaps and cancel collinear retracing. All paths in this comparison are in the unwrapped parent cell. The same bound applies when the two corner labels coincide. This proves (8) by adding $C A$ per level to the coarse maximum. Importantly, no normalization of $X$ and no independence of the corner values are used.

The entire field $X$ is determined without reading any $x$ link at $-\ell<t<\ell$. This will allow a volume-preserving change of variables. At time zero write $J$ for the transport of $J_0$ from the root straight in time. For each horizontal edge at position $x$ on any fixed path of §2, write $P$ for the prefix to its left endpoint $v$ from $(0,0,0,0)$ along that path, including the preceding half when needed. Then
$$
       \|\operatorname{Ad}_P X(v)-J\|_{2,Q}
                  \le C(nG+n L A+\sqrt{n\ell}\,A)=:\rho .         \tag{9}
$$
Indeed compare the prefix to the straight prefix followed by the final transverse adjustment using §2. The adjustment transports $X$ with at most $nG$ error since time zero is a coarse time and the adjustment starts at a coarse point. Compare the straight prefix with its copy at $-\ell$ by the rectangle of sides $x,\ell$. These bounds also give, upon transporting $W_x$ to the base at time zero, denoting the result by $W_x'$,
$$
                  \|H-W_x'\|_{2,Q}\le C(n L A+\sqrt{n\ell}\,A).
                                                                    \tag{10}
$$
In particular $\rho=O(\beta^{-e/2}L^{3/2})$ and the right side of (10) is $o(\kappa)$.

## 5. A nearly invariant rotation of a time slab

For $|u|\le\theta$ left multiply each positive $x$ link starting at $v$ by
$$
         \exp\!\left[\frac{u}{n}\,(1-|t|/\ell)_+ X(v)\right] .
$$
Leave every other link fixed. Call this map $S_u$, writing the tent as zero outside the chosen arc. It preserves product Haar, has inverse $S_{-u}$ and fixes $E$ and the choice of $J_0$ because all the controlling links are untouched. These assertions apply conditional on the external uniform variable.

Writing $S$ for Wilson action, the relative entropy of the changed law against $Q$ is $Q[S\circ S_u-S]$. The sum of this entropy for $u$ and $-u$ is at most
$$
        C\beta n\ell\,\theta^2 \left[G^2+\ell^{-2}+A^2\right]
                                \le C\beta^{-e/8} L^3.             \tag{11}
$$
For a proof, in a plaquette containing $x$ links at $v,w$, let $P$ be its original product starting along $x$ from $v$, with last link the inverse of $Y_{vw}$. Its changed real part is
$\operatorname{Re}(\exp(a)P\exp(-b))$,
where $a=(u/n)\eta_v X(v)$, $b=(u/n)\eta_w\operatorname{Ad}_{Y_{vw}}X(w)$ and $\eta$ is the tent. By cyclicity, average $\exp(-b)\exp(a)$ and $\exp(b)\exp(-a)$ before multiplying by $P$. The real part differs from one by at most $C|a-b|^2$ since the exponential map on imaginary quaternions is Lipschitz on the unit ball. The imaginary part has magnitude at most $C|a|\,|a-b|$ since the linear sine terms cancel and the cross product is bounded by $|a\times b|$. The averaged half-trace change is therefore at most
$$
             C\{ |a-b|^2+(\theta/n)^2 |1-P|^2\}
$$
in absolute value. Use (8), the tent slope $1/\ell$, the plaquette estimate from FC43 and the $O(n^3\ell)$ affected plaquettes. This proves (11). Each entropy is nonnegative. By the entropy bound on total variation, uniformly for $|u|\le\theta$,
$$
                 \|(S_u)_*Q-Q\|_{\rm TV}\le C\beta^{-e/16}L^{3/2}.
                                                                    \tag{12}
$$

At time zero the effect on $H$ is approximately a single rotation. In fact,
$$
         Q|H\circ S_u-\exp(uJ)H|
                   \le C_p\{\theta\rho+(n L A)^{2p}\}.            \tag{13}
$$
For a fixed path product move all the inserted factors to the left, in order. Each new axis is $\operatorname{Ad}_P X(v)$ with the **original** prefix, so (9) and telescoping give a first-norm cost $C\theta\rho$ for replacing all these axes by $J$. Every path uses exactly $n$ positive horizontal links. Average over the two halves' paths to obtain this bound for the product of the **unnormalized** averages $Y_1Y_2$. The unit product is the radial normalization of this product whenever neither vanishes. Each original $|Y_i|$ is at least $3/4$ except on a set of probability $O_p((n L A)^{2p})$ by §2. The corresponding changed half differs by at most $\theta$ deterministically by telescoping rotations. On the good set radial normalization has bounded Lipschitz cost. On the exceptional set use the bound two. This proves (13).

## 6. A norm floor on a set of positive probability

Set $w=\theta\beta^{-e/64}$ and $\sigma=\beta^{-e/192}$ so $w=\theta\sigma^3$. For every interval $I$ of length $w$,
$$
                       Q(E,\alpha\in I)\le C_e\sigma.              \tag{14}
$$
Average (12) over independent uniform $u\in[-\theta,\theta]$. Since the event $E$ is fixed by the transformations we may test $E$ with the new angle. The angle is spherical distance from $\{1,-1\}$ and hence Lipschitz in chord distance. By (13) the new angle can be replaced by
$$
          \alpha'=\arccos|\operatorname{Re}(\exp(uJ)H)|
$$
at the price of enlarging the interval to length $3w$ and adding $C_p(\theta\rho+(n L A)^{2p})/w=o(\sigma)$. The error from (12) is also $o(\sigma)$.

On the large branch of $E$, by (10) outside an exceptional set of probability at most $C(n L A+\sqrt{n\ell}\,A)^2/\kappa^2=o(\sigma)$, one has
$|\operatorname{Im}H|\ge\kappa/2$ and
$|J\cdot\operatorname{Im} H|\ge|\operatorname{Im} H|/2$.
For example discard $|H-W_x'|>\kappa/8$. Condition on the original field. With $a=\operatorname{Re}H$ and $b=J\cdot\operatorname{Im}H$, the signed real part after rotation is
$a\cos u-b\sin u$.
It is monotone with derivative of magnitude at least $|\operatorname{Im}H|/4$ since $\theta=o(\kappa)$. Its values giving angles in the enlarged interval are contained in two intervals of total length $O(w|\operatorname{Im}H|)$, using $|\alpha'-\alpha|\le\theta$ and $\sin\alpha=|\operatorname{Im}H|$. Thus the probability costs $O(w/\theta)$, including when the interval meets $\pi/2$.

On the small branch, conditional on the original field $J$ is independently uniform on the sphere. When $\alpha\le\sigma\theta$, the angle $\alpha'$ differs from $|u|$ by at most $\sigma\theta$ by bi-invariance. This gives probability $O(\sigma)$. Otherwise discard $|u|<\sigma\theta$, at cost $\sigma$. Given the remaining $u$, the signed real part is uniform on an interval of length $2|\sin u|\sin\alpha$ because the projection of the uniform two-sphere onto one coordinate is uniform. The two relevant signed intervals have total length $O(w(\sin\alpha+\theta))$. The probability is at most
$C w/(\sigma^2\theta)=C\sigma$ since $\sin\alpha\ge c\sigma\theta$. This proves (14). The use of the **same** event of positive mass for all intervals is essential.

All estimates pass to the stationary process at fixed $n,\beta$ before the limit in the claim. Indeed the expectations in (14) concern finitely many consecutive slices, with gauge-invariant insertions after integrating the external variable. The positive compact transfer with simple Perron top gives convergence of these marginals even for bounded measurable insertions, by the trace-norm convergence of the long positive return at Perron normalization. Equivalently the finite block is integrated by a bounded kernel dominated by its unmarked transfer power.

Write $\nu$ for the resulting angle subprobability on $E$, of mass at least $1/3$. The coordinate Gram matrix $M=\int V_*(\alpha)V_*(\alpha)^*\,d\nu(\alpha)$ satisfies
$$
               \operatorname{Tr}M\ge c,\qquad
                           \|M\|\le C_e \sigma .                   \tag{15}
$$
Indeed $|V_*(\alpha)|^2\ge c$ uniformly. If $|\sin(2\alpha)|\ge 2/(K+1)$, use $\cos^2 s=(1+\cos(2s))/2$ and the geometric sum. Otherwise $\alpha$ lies within $C/(K+1)$ of either endpoint and a positive fraction of the initial terms have absolute value at least $1/2$. The norm is also the norm on $L^2(\nu)$ of the integral kernel $\langle V_*(\alpha),V_*(\gamma)\rangle$. By the geometric sum its absolute value is at most
$$
           \min(1,C/(K|\alpha-\gamma|)),
$$
since both the distance of $\alpha+\gamma$ to $\pi\mathbb Z$ and the distance of $\alpha-\gamma$ to $\pi\mathbb Z$ are at least $|\alpha-\gamma|$ in this range. Integrating the row within distance $w$ costs $O_e(\sigma)$ by (14), and the rest costs $O(1/(Kw))=O(\beta^{-e/64})$. The symmetric row bound proves (15). The trace in (15) includes actual squared norms even though no individual cosine norm was assumed.

## 7. Passing the floor to a spectral subspace

Let $P$ be the spectral projection of $R^0$ on $[1-d,1]$. By (5),
$$
        \mathbb E_\pi |(1-P)F_*|^2\le D_*/(2nd)=o(1),
$$
where $P$ acts on each coordinate as a function of the slice. Together with (6) this gives $\mathbb E_\pi|V_*-P F_*|^2=o(1)$. The coordinate vector $P F_*$ takes its values in a fixed linear space of dimension at most $\operatorname{rank}P$, by expanding the projected functions in an orthonormal basis of that spectral space. If $\Pi$ denotes the coordinate projection to this fixed space, the mean squared approximation error even just on $E$ is at least
$$
     \operatorname{Tr}[(1-\Pi) M]\ge c-C_e\sigma\operatorname{rank}P .
$$
Thus $\operatorname{rank}P\ge c_e/\sigma$. Remove the one vacuum vector, decreasing $c_e$ for sufficiently large $\beta$. The remaining vectors are genuine centered neutral states of the original cutoff. Spectral calculus now gives (1) with exponent $e/192$, with no inverse-overlap loss after a long wait.

## 8. A stronger floor by direct rotation averaging

Here is the simpler dimension argument suggested by neutralcheck43. It uses §§2–5 directly. It avoids a small interval cutoff and its losses in (14)–(15), while the latter remain available for the distribution of the actual reading.

Take $u$ uniform on $[\theta/2,\theta]$. For any deterministic orthogonal coordinate projection $\Pi$ of rank $m$, consider $|\Pi V_*(\alpha)|^2$. This is bounded by one and has Lipschitz constant at most $4K$ in the angle by the derivative of the cosine vector. On $E$ the mean of this test differs from the mean on $E$ with $\alpha'$ in place of $\alpha$ by at most
$$
          C_e\left[\beta^{-e/16}L^{3/2}
                       +K\theta\rho+K(n L A)^{2p}\right]=o(1)      \tag{16}
$$
by (12), (13) and the invariance of $E$ under the change of variables. The bound holds for the unnormalized integrals, uniformly in the projection. We first keep the original parameters.

On the large branch outside the exceptional set in §6, conditional on the original links the unfolded angle $\arccos\operatorname{Re}(\exp(uJ)H)$ has density at most $C/\theta$. Indeed the signed real part is monotone with derivative of magnitude at least $|\operatorname{Im}H|/4$, and the new sine is at most $|\operatorname{Im}H|+\theta$. On the small branch let $r=\arccos\operatorname{Re}H$. For $\sin r\ge\theta/8$, conditional on the original links and on $u$, the unfolded angle $s$ has density
$$
                \frac{\sin s}{2\sin r\sin u}
$$
on its support by the uniform spherical projection. Since $\sin s\le\sin r+\theta$ this costs at most $C/\theta$. When $\sin r<\theta/8$ replace $H$ by its nearer sign times $H$ so its real part is positive. For every $J$ the derivative of the signed real part has magnitude at least $\sqrt{1-\theta^2/64}\sin(\theta/2)-\theta/8\ge c\theta$ eventually, and the new sine is at most $9\theta/8$. The monotone derivative gives the same density bound on averaging over $u$. Folding at $\pi/2$ costs a factor of at most two in all cases.

By orthogonality of the cosines in Lebesgue measure on $[0,\pi/2]$,
$$
 \mathbb E_\pi[1_E|\Pi V_*(\alpha)|^2]
       \le \frac{C}{\theta}\int_0^{\pi/2}|\Pi V_*(s)|^2 ds +o(1)
       \le \frac{C m}{K\theta}+o(1).                              \tag{17}
$$
Here and below the stationary expectation with $E$ includes the finite time slab as in §6, with the exceptional probability added to the error. Together with the elementary squared norm floor from (15), the projection argument of §7 yields centered rank at least $c_e K\theta\ge c'_e\beta^{e/32}$.

Finally keep $K,p,\kappa,d$ unchanged and take instead
$$
             \ell=n\lceil\beta^{e/2}\rceil,\qquad
             \theta=\beta^{-1/2+e/5}.
$$
The two contributions in (10) are now at most $C\beta^{-e}L^{3/2}$ and $C\beta^{-3e/4}\sqrt L$, still $o(\kappa)$, with exceptional probability $o(1)$. The bound on $nG$ in (8) and on $\rho$ in (9) is unchanged. In (11) the tent term is $O(\beta^{-e/10})$ and the remaining terms are $O(\beta^{-e/10}L^3)$, so replace the first error in (16) by $O(\beta^{-e/20}L^{3/2})$. Also $\theta=o(\kappa)$ and $K\theta\rho=O(\beta^{(27/160-1/2)e}L^{3/2})=o(1)$. Thus (17) holds with these parameters and $K\theta\asymp\beta^{27e/160}$. This proves the stated (1).

## 9. Scope and controls

A positive check of discrimination is the reversible circle heat semigroup restricted to even functions, with eigenvalues $\exp(-k^2 s/n)$, $k\ge0$. At $s=1$ its aspect-$n$ heat stays bounded. Its high cosines have large loss, despite a uniform angle. At $s=1/\beta$ the slow band grows and the heat diverges. An exactly static sign can have vanishing loss but cannot meet the common interval bound on a set of mass $1/3$. A tensor product with any fixed charged sign process changes none of these neutral tests. These examples concern the inference and supply no Wilson estimates.

The proof pays $n^2/\beta$ up to powers of logarithms in the color gradient price and requires angular spreading at a scale larger than the inverse available cosine degree. It does not treat $n$ of order $\sqrt\beta$, much less a spatial side comparable to a matching scale outside this range. The construction does not identify any noncontractible cosine in a local matching. A proposed neutral seed requiring bounded heat at fixed aspect in the stated range is excluded, without a conclusion at a larger seed.

Targeted searches on main and open PRs for neutral torons, winding deficit and finite-volume SU(2) zero modes found no corresponding bound. The broader zero-mode query included the existing mass-gap effort. The literature search led to Yuhma Asano and Jun Nishimura, [The dynamics of zero modes in lattice gauge theory](https://arxiv.org/abs/2303.01008), on weak-coupling Wilson loops and Polyakov lines by different methods. No outside estimate from that work or novelty claim is used. The [finite diagnostic](neutral43.py) and [output](NEUTRAL43.txt) concern deterministic path, interpolation, rotation and Fourier checks. They supply no estimate of a Wilson expectation. Same-family argument pending review.

