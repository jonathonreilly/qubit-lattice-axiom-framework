# FT291. A finite Wilson transfer preserving relative loss and heat

30 December 2026 UTC. Working proof for the actual model in [LC291](labels291.md). [Finite checks](finite291.py). Same-family review only. The space for this approximation is finite dimensional globally. It remains exponentially large in volume.

## 1. Estimates

Take stationary time, periodic spatial cube of side $s\ge4$, $V=s^3$, $n=3V$, $x=\beta n$, $\beta\ge1$. On invariant row functions against product Haar use the isotropic four-dimensional Wilson SU(2) transfer
$$
 T=M K M,\qquad M(X)=\exp\left(\tfrac\beta2\sum_{p\ {\rm spatial}}\operatorname{Tr}(X_p)/2\right),\quad
 K(X,Y)=\int \exp\left(\beta\sum_e X_e\cdot(gY)_e\right)dg .
$$
Here $g$ is the full vertex gauge and the dot is the unit quaternion inner product. Constants from the face action cancel in $R=T/\|T\|$. Keep the positive unit vacuum $\Omega$. Set
$$
 B=\left[\frac{2I_1(z)}z\right]^{V-1},\qquad z=\frac{\beta n}{V-1},
 \qquad g_0=B^{-1}\ge e^{-x},\qquad p=3 e^{-11x}.
$$
In each of the three factors replace $e^a$ by
$$
               e^{-b}\sum_{j=0}^{\lceil 12x\rceil}(a+b)^j/j!,
 \qquad b=x/2\ \text{for }M,\qquad b=x\ \text{inside }K.             \tag{1}
$$
Normalize the resulting transfer by its own largest eigenvalue to get $R'$. There is no Perron vector or spectral parameter in the entries before normalization.

Both transfers are positive semidefinite. The ordinary one-step gap satisfies $1-\rho_1\ge g_0$. The primed bound is $g_0-2p$. In order, including multiplicities and padding the finite spectrum by zeros of the transfer, every excited one-step loss differs by at most $2p$ and hence relatively by at most $2pB$. For every nonzero $u\perp\Omega$ and every integer $k\ge1$,
$$
 \boxed{\quad
 \left|\frac{\|u\|^2-\|(R')^k u\|^2}{\|u\|^2-\|R^k u\|^2}-1\right|
                   \le 4pB .\quad}                                   \tag{2}
$$
Take in particular $u=R^w v$ after any wait $w\ge0$ with $v\perp\Omega$. Both sides use this same input, with no lower on its surviving weight. Normalizing two differently prepared vectors is a different operation. For all $k\ge1$,
$$
 \boxed{\quad|\operatorname{Tr}((R')^k)-\operatorname{Tr}(R^k)|
                         \le 24p B^2\le72e^{-9x}.\quad}               \tag{3}
$$

## 2. Proof

For fixed $X,Y$ each summand in the exponent of $K$ has zero mean by the central flip at one endpoint. Thus $K\ge1$ by Jensen. A uniform spanning tree of the spatial torus contains each edge with probability $(V-1)/n$ by transitivity. The exponent of $K$ is the tree average of $z\sum_{e\in{\rm tree}}X_e\cdot(gY)_e$. Jensen and successive integration of leaves give $K\le B$, since one leaf integral is $2I_1(z)/z$ by the Haar angle formula in [CR291 §2](critic291.md). Bounding the tree integrand also gives $B\le e^x$.

The Rayleigh quotient at $M$ is at least $\int M^2$. The diagonal integral of $T$ is at most $B\int M^2$. To see trace class and the diagonal identity directly, before gauge averaging expand the exponential as in (1) through all orders. The kernel $n+\sum X_e\cdot Y_e$ is a Gram kernel, and every nonnegative integer power is a finite Gram kernel. They commute with the gauge projection by common invariance. Each projected term is positive semidefinite, and after multiplying by $M$ on both sides their traces sum to the diagonal integral by uniform kernel convergence. Thus $\operatorname{Tr} R\le B$. The primed construction is positive semidefinite for the same reason.

The Perron transform has conditional density in $Y$ proportional to $K(X,Y)M(Y)\Omega(Y)$. It dominates $g_0$ times the fixed probability proportional to $M\Omega$. Subtract that common part. Oscillations of bounded real functions contract by $1-g_0$, and positive-level eigenfunctions of this transform are bounded by continuity and strict positivity on the compact space. This proves the gap lower. Strict positivity gives a simple top, for example by strict increase of the quadratic form on replacing a sign-changing real top eigenfunction by its absolute value.

Each discarded relative scalar tail in (1) is bounded by the upper tail of a Poisson variable of mean $2x$, at threshold $12x$. The exponential moment at $\log 6$ bounds this by $\exp[-(12\log 6-10)x]\le e^{-11x}$. Hence the unnormalized kernel difference lies pointwise between zero and $pT$. Its operator norm is at most $p\|T\|$ by taking absolute values in the bilinear form. This need not be a positive semidefinite difference. The new top lies between $(1-p)\|T\|$ and $\|T\|$. Therefore $\|R-R'\|\le2p$. Min-max proves the level claim. Also $\operatorname{Tr}R'\le B/(1-p)$ and the diagonal comparison gives (3) at $k=1$.

For (2), telescope with the true powers **first** on $u$ and bound the remaining primed powers by one. Then
$$
 \|(R^k-(R')^k)u\|\le 2p\,\frac{1-(1-g_0)^k}{g_0}\|u\|.
$$
Use $\|R^k u\|\le(1-g_0)^k\|u\|$ in the denominator of (2). No change of vacuum is required for this estimate. For (3) discard the equal top contributions. At every excited pair $a,b$ of ordered levels and $k\ge2$,
$$
 |a^k-b^k|\le 2p k (1-g_0/2)^{k-2}(a+b).
$$
Here $2p\le g_0/2$. The factor $k(1-g_0/2)^{k-2}\le 1+2/g_0$ by a geometric sum. Sum over the two traces. Since both heats are at least one, (3) bounds the absolute log heat error as well.

Write $d=\lceil12x\rceil$. The degree in either row from a spatial factor is at most $4d$ and from the crossing at most $d$. The vertex action is linear on every link. Harmonic decomposition on the unit three-sphere gives dimension $(j+1)^2$ at degree $j$, by subtracting the degree $j-2$ polynomial dimensions from degree $j$. Thus for $0<t<1$ the total dimension needed is at most
$$
             t^{-5d}\left[(1+t)/(1-t)^3\right]^n .
$$
Take $t=e^{-1/\beta}$ to get $(C\beta^3)^n$. Equivalently compute the matrix using monomials and their Haar Gram, deleting null directions. The common exponentials in (1) cancel. All integrands are then polynomials in real quaternion coordinates and $\beta$. Haar moments with an odd power vanish, and an even multi-index $2a$ has moment $\prod_{j=1}^4(1/2)_{a_j}/(2)_{\sum a_j}$ by radial integration of four standard normals, with rising factorials. No complexity or exact access to a limiting coupling is asserted.

## 3. A nonlinear sector excluded directly

There is also a one-step result that does not use the large matrix. Order the links with a spanning tree first. For every other link take the fundamental loop closed through the tree, and let $\theta$ be its class angle. For an integer $l\ge\lceil6\beta\rceil+4$ record **all** $\cos(l\theta)$. Let $\mathcal F$ be their joint sigma field and $P$ the stationary probability transform. Every centered $f$ measurable there, with no boundedness assumption, satisfies
$$
          \|Pf\|\le 4\sqrt n\,\delta_l\|f\|,\qquad
 \delta_l=32(l+1)2^{\lceil6\beta\rceil-l}.                            \tag{4}
$$
By duality the same upper applies to $\|E[Pu\mid\mathcal F]\|$ for centered unit $u$, including every normalized survivor after any wait. Thus at $l=\lceil6\beta+10\log_2 s\rceil+4$ on the UV235 tuning with $s\ge2M$ and $M/m\to A>0$, the projection tends uniformly to zero. This excludes arbitrary nonlinear combinations and normalized rare events on the indicated factors. They are not the entire gauge-invariant row.

Indeed in the monotone traversal of [LC291 §2](labels291.md) every newly generated link given the previous draws has a mixture of densities proportional to $e^{h\cdot y}$, $|h|\le6\beta$. Expose the remaining output links and the following row by $b=\mathrm{const}\,e^{-S}K_\beta b$ in [GS290 §2](gauge290.md). This gives four spatial staples and two temporal neighbors. Mixing over the forgotten links preserves the assertion. It also holds for LC291's modified draw since it first mixes the input link. The tree factors of each loop have already been fixed and multiplication or inversion preserves this family.

By [CR291 §§2,6](critic291.md), the expected spin character of degree $j$ on such a link has absolute value at most $(j+1)c_j(6\beta)$. The Bessel series gives $I_{a+1}(z)/I_a(z)\le z/(2(a+1))$, so $c_j(6\beta)\le 2^{\lceil6\beta\rceil-j}$ for $j\ge\lceil6\beta\rceil$. Use $2\cos(j\theta)=\chi_j-\chi_{j-2}$. Twice the sum of absolute cosine moments at $j=l,2l,\ldots$ is at most $\delta_l$ by the geometric series. The conditional folded density therefore differs from one by at most $\delta_l$ relative to the arcsine probability. The uniformly converging cosine expansion determines the law by polynomial density.

For $\delta_l<1$ each conditional squared Hellinger distance (squared norm of the difference of square roots) is at most $\delta_l^2$. Relative to product arcsine the affinity of the list conditional on any initial row is at least $(1-\delta_l^2/2)^n$ by successive integration. The squared distance is at most $n\delta_l^2$, also for the unconditional law by concavity of affinity. Thus the conditional and unconditional laws have distance at most $2\sqrt n\,\delta_l$. Factor their density difference as difference times sum of square roots, use Cauchy with $f$, and integrate the resulting second moments over the initial row. This gives (4). For larger $\delta_l$ contraction suffices. The same proof gives (4) for the **backward** modified prediction $D^*f$ at this order. Conditioning afterwards on the entire list of exterior-dependent labels is not allowed.

## 4. Decision and controls

The gauge tree bound still tends to zero too rapidly to give a physical lower. But (2) excludes an error of the order of even an exponentially small one-step gap and (3) removes the infinite harmonic tail from [GA30.5](activation30.md#limits-and-discrimination) at absolute error $o(1)$. The proof uses the volume budget for **total** degree. A trace error from just a small uniform operator error would not follow without the diagonal estimate. Main and open PR searches for Wilson Doeblin spanning tree, Wilson folded angle harmonic and Wilson Poisson plaquette degree yielded no matches.

A transfer with an independent two-level factor of ratio $e^{-1/m^2}$ changes log heat by at most $\log 2$ but has vanishing interval loss on the extra sign. The same comparison of relative losses must preserve that failure. The finite sign dispersion of LC291 §5 fails the GA30 upper as well at zero mass. At mass bounded below its interval loss stays positive. These are controls, not identifications with Wilson dynamics.

**Next.** On the explicit polynomial matrix at $s=2M$ and even $M$ with $M/m\to A$, seek the normalized heat at $M$ below $10/9$ with slack as in [OR263](orbit263.md). Keep a common gauge projection and divide by the actual top. Bound the low angular sector left by (4), including mixed products with the discarded angles. For an independent attack after [AV291 §5](altern291.md), let $C$ be any erased boundary with observation norm at most $h$. Conditional on all observations, symmetrize the pair by the simultaneous center flip on its interior. For every gauge-invariant real $u(D)$ and unit linear read $a\cdot D_C$, the covariance has absolute value at most
$$
       2\|u\|_\infty\sqrt{|C|}\tanh(h\sqrt{|C|}).
$$
Indeed conditional on a two-point flip orbit the mean of the odd read is its signed value times the hyperbolic tangent of the boundary tilt. The other factors agree. Pair with $u-E_t u$, which is constant on that orbit. This suppresses the exact sign mechanism at sufficiently small $h$. One still needs a bound summed over directions with ordinary tilts, surviving the limits in AV291 (6). No nontrivial total matched construction, unselected simple vacuum or physical edge is established.
