# TM317. Two positive mixtures with unresolved clusters of zeros

31 December 2026 UTC. Working argument with [finite controls](transfer317.py), following [SW316](switch316.md), [NC316](narrow316.md) and [WT315 §2](wilson315.md). The tests use exact rational controls for the strip kernel, the boundary comparison, a product of independent plaquette modes, split zeros and two-state transfers. The initial disk has a uniform Wilson estimate below. The physical estimate on the rest, the interacting match and independent verification remain open.

## 1. A test that ignores multiplicity and permits splitting

Use SW316's full isotropic Wilson SU(2) transfer and true normalization. At spatial side $s\ge5$, even period $b\ge4$, set $n=4b$. In the disk variable $w$ compose the raw traces with any map $f$ holomorphic across the closed disk, $f(0)=0$, $f(q)=\beta>0$, $0<q<1$. Put
$$
 A=D_b^2,\quad C=D_{2b},\quad p=C/A,\qquad W_t=(1-t)A+tC.
$$
The meromorphic ratio, with common factors removed, satisfies $p=1+O(w^n)$ by WT315, and $0<p(q)\le1$. Mark all preimages of $-1,-2$ and all **simple** poles of $p$ in the open disk. Every mark is a zero of $W_{1/2}$ or $W_{1/3}$. Indeed, at a simple pole the even order of the zero of $A$ forces $C$ also to vanish. Thus one may just use the union of the two raw zero sets. Common scalar factors have no effect on the marked version.

Write $d(w,a)=|(w-a)/(1-\bar a w)|$, $G_w(a)=-\log d(w,a)$ and $\ell(a)=-\log|a|$. Cover the marks by finitely many disks $d(w,a)<r_a/4$, $0<r_a\le |a|/8$, with arbitrary centers $a$ in the punctured unit disk. Allow overlap. Count a disk **once**, however many marks it contains. Define
$$
 S=\sum_a\theta_a G_q(a),\qquad
 \theta_a=1+\frac{\log 2+2n\ell(a)}{\log(1/r_a)},\qquad
 L=\operatorname{arctanh}q,\qquad D=n e^{-2L}=n\frac{1-q}{1+q}.
$$
There are absolute $c_0,c_1,C_1>0$ such that
$$
 \boxed{\quad L\ge6,\quad D\ge1,\quad S\le c_0 D
   \quad\Longrightarrow\quad 1-p(q)\le C_1e^{-c_1D}.\quad}             \tag{1}
$$
The infimum of costs works after halving $c_0$. Taking radii to zero permits the distinct point sum. A cluster covered with $\log(1/r_a)\ge\kappa(1+n\ell(a))$ costs at most $(1+2/\kappa)G_q(a)$, even if an arbitrary number of zeros split within it. No count of zeros of the difference $A-C$ is needed. This does not compare all costs favorably to SW316 (2).

### Curvature comparison

For $v=p+2$ use the density
$$
 \lambda(v)=c\,\frac{(1+|v|^{2/5}+|1-v|^{2/5})^{1/4}}
                       {|v(1-v)|^{4/5}}.
$$
Off $0,1,\infty$ it satisfies $\Delta\log\lambda\ge\lambda^2$ for $c=1/40$, and $\lambda(v)\ge c'/(1+|p|^2)$. Indeed, for $F=(1,v^{1/5},(1-v)^{1/5})$ on any local branches, $\Delta\log\lambda=\sum_{i<j}|F_iF_j'-F_jF_i'|^2/\|F\|^4$ by differentiation. Put $a_1=|v|^{2/5},a_2=|1-v|^{2/5}$. The terms involving the constant component alone give $\Delta\log\lambda/\lambda^2\ge (a_1^4+a_2^4)/(25 c^2(1+a_1+a_2)^{5/2})\ge1$, since $a_1+a_2\ge1$ and $a_1^4+a_2^4\ge(a_1+a_2)^4/8$. The spherical lower follows by continuity and the orders at the three ends.

Set $P(w)=\lambda(v(w))|v'(w)|$. It satisfies $\Delta\log P\ge P^2$ at regular points. At a pole of order $k$ it has order $k/2-1$, so extends continuously and boundedly when $k\ge2$. At ordinary critical points it vanishes. In particular on any mark-free disk $d(w_0,w)<h$,
$$
               P(w_0)\le M_1(w_0)/h,\qquad
 M_j(w)=\frac{2j|w|^{j-1}}{1-|w|^{2j}}.                              \tag{2}
$$
To see this, map the disk to the unit disk and transform densities by the absolute derivative, preserving the differential inequality. Compare with $2R/(R^2-|z|^2)$ on smaller disks of radius $R$ tending to one. A positive maximum of the log ratio is impossible since its Laplacian would be strictly positive there. Isolated exceptional points with bounded log ratio above are removable for subharmonicity on the region of positive log ratio. This follows also by adding a small positive multiple of $\log|z-z_0|$ at each such point before the maximum argument. Zeros of the numerator need no removal.

Write $H(w)=\sum_a\theta_aG_w(a)$. Outside all enlarged disks $d(w,a)\le r_a$ we claim
$$
                          P(w)e^{-H(w)}\le M_n(w).                     \tag{3}
$$
At a boundary point of their union let $d_*$ be the smallest distance to any center. Every mark is at distance at least $d_*/2$, by the triangle inequality for $d$ and $d(w,a)\ge r_a$. Thus $P\le 2M_1/d_*$ by (2). The nearest center's first power cancels $d_*^{-1}$. For any touching center $a$, the remaining power there contributes $r_a^{\theta_a-1}=|a|^{2n}/2$. These two charges can use the same center. Throughout that disk,
$$
 |w|\ge (|a|-r_a)/(1-r_a|a|)\ge|a|^2.
$$
Since $M_n/M_1=n|w|^{n-1}/\sum_{j=0}^{n-1}|w|^{2j}\ge |w|^{n-1}$, this proves the boundary comparison. In the interior $H$ is harmonic and nonnegative, so $Pe^{-H}$ still satisfies the differential inequality. The ratio to $M_n$ is bounded at zero by the order of contact, and $\Delta\log M_n=M_n^2$ off zero. First compare to $2nR^n|w|^{n-1}/(R^{2n}-|w|^{2n})$ on $|w|<R$ with $R$ near one. It dominates $M_n$ and blows up on that circle. The same maximum argument and $R\uparrow1$ prove (3). The constant function $p=1$ satisfies (1) directly.

### Passing around the disks

Here are details to avoid assuming that the real segment misses the holes. In $w=\tanh z$, $z=x+iy$, $|y|<\pi/4$, write $a=\tanh(u+iv_a)$. For all positive charges there is a path from $0$ to $L$ with $|y|\le1/8$ and $0\le x\le L$, of bounded length in each unit vertical strip, such that along it for $x>0$,
$$
 H(\tanh z)\le C S e^{2(L-x)}(1+\log^+(1/x))
          \le C' S e^{2L}\ell(\tanh z).                             \tag{4}
$$
Indeed the exact kernel is
$$
 G_{\tanh z}(a)=\tfrac12\log\left(1+
 \frac{2\cos(2y)\cos(2v_a)}{\cosh(2(x-u))-\cos(2(y-v_a))}\right).
$$
At $z=L$ it is at least $c e^{-2|L-u|}\cos(2v_a)$. For $|x-u|\ge1$ or $|v_a|\ge1/4$ the corresponding upper bound $C e^{-2|x-u|}\cos(2v_a)$ holds for all allowed $y$. Otherwise use $C+\log^+(1/|z-u-iv_a|)$.

For precision let $N=\lfloor L\rfloor$, $h=L/N$. At each $jh$, $1\le j<N$, choose one vertical segment across $|y|\le1/8$ with abscissa in $[jh-h/4,jh+h/4]$. Between consecutive such intervals choose a horizontal segment at height in $[-1/8,1/8]$ extending across both intervals and the gap. For each candidate family average the supremum of the kernel over the segment, taking its adjustable coordinate uniformly. The logarithmic term is bounded in mean by integrating $\log^+(1/|t-t_0|)$ in that coordinate. When a singular term is needed anywhere in a segment, $|u-jh|\le3$ and $\cos(2v_a)$ is bounded below, so this mean is at most $C e^{2(L-jh)}G_q(a)$, also valid for the nonsingular terms by the triangle inequality on the real axis. Sum with the charges and select a segment at or below the mean for each family. Trim at intersections.

Connect the ends by rays $y=tx$ and $y=t(L-x)$ over the first and last $5h/4$ respectively, with $t$ uniform on $[-1/16,1/16]$ for each choice. For the first ray average the supremum **after division** by $1+\log^+(1/x)$. If $u\le0$ or $u\notin[x/2,2x]$, the distance is at least $x/2$. Otherwise projection normal to the ray gives distance at least $c x|t-v_a/u|$. This yields the same uniform logarithmic integral. For the last ray the distance to the line is at least $c|L-u||t-v_a/(L-u)|$ when $|L-u|\ge |v_a|$ and $u\ne L$. In the other case it is at least $c|v_a|$. Thus the averaged supremum costs at most $C+\log^+(1/|L-u-iv_a|)$ near that end, bounded by $C'G_q(a)$ for the singular terms. These rays meet the end verticals. The second inequality of (4) follows from $1-|\tanh z|^2=2\cos(2y)/(\cosh(2x)+\cos(2y))$ and $|\tanh z|=O(x)$ along the first ray near zero.

For small enough $c_0$ the right side of (4) is at most $n\ell(w)/4$. Every enlarged disk has $H\ge 2n\ell(a)\ge n\ell(w)$ inside, so the path avoids all of them. By (3), $n\ge4$ and $D\ge1$, on this path
$$
 \frac{|dp|}{1+|p|^2}
 \le C n e^{-2x}\exp(-c n e^{-2x})|dz|.
$$
Here $1-|w|^{2n}$ is bounded below since $n(1-|w|)\gtrsim D$. The bounded lengths per unit strip give a sum bounded by $C_1 e^{-c_1D}$, by geometric growth of $ne^{-2x}$ back from $L$. The length dominates the spherical chord $|1-p(q)|/\sqrt{2(1+p(q)^2)}$. This proves (1).

## 2. What happens inside the Wilson disk

Use NC316's maps with its fixed parameters and bounded positive range of $\beta_m/\log m$. On a fixed disk $|w|<R$ about zero and for all sufficiently large $m$, WT315's bounded-degree estimate gives analytic logs for $A,C$, fixed to vanish at zero. Uniformity follows since the maps are uniformly small near zero and their derivatives there have a uniform positive lower bound. In fact, for all even $b\ge4$ and $s\ge5$,
$$
 g=s^{-3}\log p,\qquad |g|\le C b(|w|/R)^n,\qquad
 [w^n]g=-6(f'(0)/4)^n.                                               \tag{5}
$$
The bound follows by dividing out the contact order from the raw log bound. For the coefficient use the $3s^3$ fundamental plaquette modes of WT315 §2, each contributing $(z/4)^{4b}$ to the period-$b$ trace after Perron normalization, twice with negative sign in $\log p$. The longer period has no such term.

Consequently **both mixtures are zero-free** in $|w|\le R/2$ as soon as $C b s^3 2^{-4b}<\pi$. This holds eventually for $s=2b$ and also for period first at each fixed side. The initial disk costs zero even for the raw version of (1).

The same estimate in the coupling $z$ itself uses an absolute small disk, by taking the identity in the proof of (5). Thus the first alternative of NC316 (1) is covered entirely when both $h$ and $X$ are chosen sufficiently small. Its long tail remains.

### Reversing the size order costs the full logarithm

Shrink $R<1/8$ if necessary. Write $S_{\mathrm{in}}$ for the infimum cost of covering just the marks in $|w|<R/2$. With constants depending only on the fixed NC316 choices, for every even $b\ge4$, all sufficiently large $m$ and $\log s\ge C_2 n$ one has
$$
                  S_{\mathrm{in}}\asymp (1-q)\log s.                  \tag{6}
$$
Thus a period of physical length chosen first cannot pass this cover test uniformly as the side then grows without bound. Both ordinary traces stay zero-free in this disk. This is compatible with zero cost at $s=2b\to\infty$ and with taking the period limit before the side.

For the upper bound a mark requires $s^3|g|\ge\pi$. By (5) it has radius at least $R(\pi/(Cbs^3))^{1/n}$. Cover each successive factor-two annulus out to $R/2$ by a bounded number of disks with centers there and $r_a=|a|/8$. Indeed each such disk in the cover contains a Euclidean disk of radius $c|a|$, so scale a fixed finite net on the annulus. Each costs $O(n(1-q))$ since $G_q(a)\asymp1-q$ for $|a|<1/4$, $q$ near one. There are $O(1+\log s/n)$ annuli.

For the lower bound put $K=6(f'(0)/4)^n$. The analytic function
$$
        H_1=-g'/(nKw^{n-1})
$$
equals one at zero and is bounded by $e^{Cn}$ in $|w|\le3R/4$ by (5), Cauchy and $K\ge e^{-Cn}$. In every $0<r<R/16$ there is a set of radii $t\in[r/2,r]$ of length at least $r/4$ on which $|H_1|\ge e^{-C'n}$ on the **whole** circle. To see this, factor all zeros $a$ of $H_1$ in $|a|\le R/4$ with multiplicity using $1-w/a$. There are $O(n)$ by Jensen. The quotient is one at zero and bounded by $e^{Cn}$ on $|w|=R/2$, since each removed factor has modulus at least one there. Harnack applied to $Cn$ minus its log modulus gives a lower $e^{-C'n}$ for the modulus in $|w|\le R/8$. Each removed factor has negative log part on radius $t$ at most $\log^+\!\left(1/\left|1-t/|a|\right|\right)$, of bounded average over $[r/2,r]$ uniformly in $a$. For $|a|\ge2r$ use $\log2$, and otherwise integrate $\log^+\!\left(2r/\left|t-|a|\right|\right)$. Sum these bounds and discard at most half the radii.

At each remaining radius take $|w|=t$ with $\Re g(w)=0$ by the harmonic mean at zero. Then $|g'(w)|\ge e^{-C'n}t^{n-1}$, while $|g''|\le e^{C'n}t^{n-2}$ within distance $t/4$ by (5) and Cauchy. Choose $C_3$ sufficiently large. On the circle of radius $d=t e^{-C_3 n}$ about $w$, the Taylor remainder beyond the linear term is at most $d|g'(w)|/4$. If $r\ge s^{-1/n}$ and $\log s\ge C_2 n$ with $C_2$ sufficiently large, then
$$
 s^3d|g'(w)|\ge s^3 e^{-C_4 n}r^n\ge s^2 e^{-C_4 n}>4\pi.
$$
The nearest odd imaginary multiple of $\pi$ to $s^3g(w)$ is at distance at most $\pi$. Rouché against the linear term therefore gives a mark with $p=-1$ within distance $d$ of $w$.

Each such $t$ is consequently within $r e^{-C_3n}+r_a/2$ of the modulus of a covering center $a$, by $|a-w'|\le r_a/2$ for each covered mark $w'$. All participating centers have $r/3\le|a|\le2r$. Each can account for a length at most $C r\theta_a/n$. Indeed $ne^{-C_3n}\le1$ and $r_a\log(1/r_a)\le C r\ell(a)$ by $r_a\le|a|/8$. Covering length $r/4$ thus requires $\sum\theta_a\ge c n$ in this shell. Take shells $r=(R/32)8^{-j}\ge s^{-1/n}$ for nonnegative integers $j$. Their participating center ranges are disjoint and their number is at least $c\log s/n$ for $C_2$ large enough. Each center has $G_q(a)\ge c(1-q)$. This proves (6).

## 3. Physical test and comparisons

With NC316 (2), $b/m\to B$ and $s=2b$, $D$ is bounded below eventually by a positive constant times $B$. For sufficiently large fixed $B$, (1) implies $p(q)\ge .79$. On [SD311](drift311.md) and [UD311](unique311.md)'s geometric and propagation inputs this implies GA30.5 at the prescribed sufficiently large coefficient and $\|R_\beta^{j+k}u\|\le e^{-c k/b}\|R_\beta^j u\|$ on the full centered space of every larger periodic cube at the same coupling, all waits and increments. Here $R_\beta=T_\beta/\|T_\beta\|$. Alternatively use (1) at each large fixed side and coupling along any unbounded period sequence. Then $p\le 1/Z_b$ and $Z_b\ge1+\rho_s^b$ give $\rho_s\le e^{-4c_1(1-q)/(1+q)}$ by taking roots. In either route take stationary time first, then the spatial limit at fixed cutoff, then positive-delay centered Gram limits on a total match containing constants with strongly continuous time translations. Decrease the earlier delay to zero last. A hidden centered state is subject to the same estimate regardless of its initial weight.

For the NC316 two-state control $v=\tanh(z/(2A_0))$ at fixed $\beta=A_0\log m$, take $h<\pi A_0/2$ there. With ratio $v^4$, $y=v^{4b}$ satisfies $|y|<1$ and $p=(1+y^2)/(1+y)^2$. Both omitted values would require $|y|=1$ by the quadratic, and there are no poles, so common scalar zeros of arbitrary multiplicity cost zero. With ratio $v^4(5-4v)$ instead, $p\to1/2$ at one physical period, forcing failure of the cover condition for large fixed $B$ even at arbitrarily small positive stationary mass. These controls have no Wilson identification.

**A gapped control with split zeros.** In the disk variable directly let $q=t=1-1/m$, $n=4b$, $\epsilon=2^{-4n}$ and $H_0=1+4w^2$. Use the transfer
$$
 H_0P+(tw)^4(H_0-\epsilon)(I-P)
$$
with $P$ the projection onto the square root of any strictly positive two-point probability. It is positive definite and entrywise positive on $0<w<1$. At $q$ the physical energy of its excited level tends to $8$. For $b/m\to B>0$, its marks are **exactly $8b$ distinct points** for all sufficiently large $m$, with disjoint zeros of the two mixtures and no common scalar factor. Yet just two disks have cost $o(D)$.

Indeed, put $y=[(tw)^4(H_0-\epsilon)/H_0]^b$. A mark has $y^2+2(1-j)y+1=0$ for $j=1/2,1/3$, since all poles of $p=(1+y^2)/(1+y)^2$ are even. These four distinct unit roots give $4b$ distinct $b$-th roots $\gamma$. For each solve
$$
              ((tw)^4-\gamma)H_0=\epsilon(tw)^4.
$$
On the unit circle the modulus on the left is at least $3(1-t^4)$, larger than $\epsilon$ eventually. On each circle $|w\mp i/2|=2^{-2n}/16$ it is at least $c 2^{-2n}$ by the linear factors of $H_0$ and $|tw|<.6$. Rouché gives two roots in the disk, one simple root inside each small circle. None is a zero of $H_0$, hence the choices of $\gamma$ give distinct points. Each set fits in $d(w,\pm i/2)<2^{-2n}/4$. Taking $r_a=2^{-2n}$ gives $\theta_a=2+1/(2n)$, so $S=O(1-q)=o(D)$. In contrast the distinct point sum divided by $D$ tends to $12/5$, since each Green weight is $(3/5+o(1))(1-q)$. Thus for $c_0\le1$ the point test fails, while (1) with clusters passes for sufficiently large $B$. This is an analytic transfer control with a cutoff-dependent perturbation.

**Sources and decision.** Shuai Shao and Ke Shi, [ITCS 2026, §§3.1 and 4.1, Lemmas 8–10 and 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.114/LIPIcs.ITCS.2026.114.pdf#page=7), use omission of $0,1$ for holomorphic Ising edge deletion ratios with edge activity $>1$ and disk field, then normal families. Their [full version, §4.3.2 Lemma 25](https://arxiv.org/pdf/2509.06623#page=15) takes all edge activities at least one, changes one to a different value at least one, and takes every complex vertex field of modulus below one. The difference is a nonzero scalar times the edge-contracted partition with multiplied fields and parallel interactions. Lee–Yang then applies on both graphs. The separate division proof swaps two configurations away from the activated component. Neither their Lee–Yang exclusion nor the two-spin swap transfers to the Wilson integral. Here WT315 gives contact, the squared sewing controls poles, and the curvature argument above replaces a compact-set normal family bound as $q\to1$. Main and open PR searches for Wilson zero-free coupling, Fisher zeros Wilson gauge and dominant eigenvalue holomorphic spectral radius returned no matching argument. Test only the remaining region of the NC316 image for a cover of small total charge. If even close clusters have excessive cost, revert to the signed SW316 comparison or the real CT315 test. The obstruction (6) precludes demanding a bound uniform in the side before making the period large.
