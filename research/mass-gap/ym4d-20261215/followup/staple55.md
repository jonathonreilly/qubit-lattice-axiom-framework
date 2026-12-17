# ST55. A two-copy one-link bound and a Wilson obstruction to that method

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-pincrit55. Same-family working argument. [Input and searches](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md) and [OF55 §§3,5](outside55.md). No empirical or framework premise, independent check, formal verification or priority claim.

## 1. Scope

Take isotropic four-dimensional pure Wilson SU(2) with probability Haar and exponent $\beta$ times the sum of half traces. Use the ordinary periodic spatial cube $n\ge4$, positive symmetric gauge-averaged transfer, stride $j\ge1$ and the bridge angle between the middle and its two neighbors conditional on both exterior rows as in [OF55 §1](outside55.md). At every
$$
 0<\beta<50/243,\qquad
 \frac{27\beta}{50}\big(6+\cosh\alpha+2\cosh(\alpha/2)\big)=1,\quad \alpha>0,
$$
one has, for all endpoints,
$$
              c^2\le \frac1{2\cosh^2(j\alpha)}.                       \tag{1}
$$
Consequently [OF55 (1)](outside55.md) gives the full stationary rate at least $\alpha$ in lattice units. With [PB55](pinned55.md), taking $j$ fixed and $m$ arbitrarily large at this same coupling gives rates approaching $\alpha$ on the translation-invariant volume-first law, since the polynomial prefactor costs $O(\log m)$ in the seed exponent. These uses read the respective transfer and limit proofs. No estimate at diverging $\beta$ follows.

## 2. Two copies in a field

Let $U$ on unit quaternions have density proportional to $\exp(h\cdot U)$ against probability Haar. For any real function $f$ of chord Lipschitz constant one and unit vector $v$,
$$
      |\partial_v E_h f|=|\operatorname{Cov}_h(v\cdot U,f)|\le 27/100.   \tag{2}
$$
Take an independent copy $V$ and write $(U+V)/2=R q$, $(U-V)/2=D$. Under the Haar pair, $q$ is uniform on $S^3$ independent of $R^2\sim\operatorname{Beta}(3/2,3/2)$ by rotation and the semicircle density of $U\cdot V=2R^2-1$. Conditional on $R,q$, $D$ is uniform of radius $\sqrt{1-R^2}$ in $q^\perp$. Tilting both copies multiplies the density by $e^{2rR e\cdot q}$ before normalization, $h=r e$, $r\ge0$, $|e|=1$.

The covariance is the tilted expectation of $(v\cdot D)(f(U)-f(V))$. Conditional on $R,q$, reflect $D$ across the plane normal to the projected direction $P_{q^\perp}v$ in $q^\perp$. For its unit direction $w$, the change of $f(U)-f(V)$ costs at most $4|w\cdot D|$. Averaging with the reflection bounds the absolute conditional expectation by
$$
            B=\tfrac23(1-R^2)|P_{q^\perp}v|
$$
using $E[(w\cdot D)^2\mid R,q]=(1-R^2)/3$. A zero projection gives zero directly. The Haar average of $B$ is $b_0=8/(9\pi)$ by the semicircle density. For an untilted pair a better bound on the actual covariance is $1/4$, reflecting $U$ alone across $v^\perp$ and using $E(v\cdot U)^2=1/4$.

Reserve weight $e^{-2r}$ of the Haar pair in the unnormalized tilt. Bound the remaining nonnegative weight by integrating $B$. Expand the exponential against $B$ and against one. The odd terms vanish. For the $2k$-th power write $a_k=E_0[(2rR e\cdot q)^{2k}]/(2k)!$ and let $b_k$ be the mean of $B$ weighted by $R^{2k}(e\cdot q)^{2k}$. Then $a_0=1$, $a_1=r^2/4$, and
$$
 b_k=\frac1{k+3}
 \frac{E_0[(e\cdot q)^{2k}|P_{q^\perp}v|]}{E_0[(e\cdot q)^{2k}]}
$$
by the beta integral. For $k\ge2$ this is at most $1/5$. For $k=1$ Cauchy gives $b_1\le\sqrt{5/6}/4<0.229$, since
$E_0[(e\cdot q)^2(v\cdot q)^2]=(1+2(e\cdot v)^2)/24$ by rotation and the semicircle fourth moment $1/8$.

Thus the covariance times $\sum a_k$ in absolute value is at most
$$
  \tfrac14+(b_0-\tfrac14)(1-e^{-2r})+0.229\,r^2/4
                           +\tfrac15\sum_{k\ge2}a_k .
$$
Use $b_0<0.283$ and $e^{-2r}\ge0.223(5/2-2r)$ by the tangent at $3/4$ when the line is positive and positivity elsewhere. The elementary bound $e^{-3/2}>0.223$ follows by odd Taylor truncation through degree nine. The margin to $0.27\sum a_k$ is at least
$$
         0.0053975-0.014718r+0.01025r^2>0
$$
by the negative discriminant. This proves (2).

## 3. Through every crossing

Keep the temporal links of the actual Wilson slab. Each conditional field is a sum of staples of length $\beta$, at most six, each an isometric function of any one of its other three links times $\beta$. By (2) a change at $f$ costs $W_{ef}=(27\beta/100)$ times the number of shared plaquettes with $e\ne f$ in individual chord Lipschitz seminorms. Set $W_{ee}=0$. The maximal row sum is at most $18(27\beta/100)<1$.

For detail let $D_I,D_S$ be the column vectors of these seminorms of a reading, on free links $I$ and fixed source links $S$. After averaging a uniform random one-link redraw on $I$, with $p=|I|$,
$$
 D_I'\le [I_{\rm id}-(I_{\rm id}-W_{II})^\top/p]D_I,\qquad
 D_S'\le D_S+W_{IS}^\top D_I/p .
$$
Indeed redrawing $e$ deletes dependence on its old value. Vary any other link first in the reading, then in the conditional field. The free seminorm sum decays geometrically. The oscillation at fixed boundaries therefore vanishes uniformly, and the preserved conditional mean identifies the limit. For a target reading initially independent of the source the final source vector is bounded by $[(I_{\rm id}-W_{II})^{-1}W_{IS}]^\top D_I$ with the initial $D_I$.

The row supersolutions of [OF55 §3](outside55.md) now apply with $27\beta/50$ in place of its $\beta$. On exponentials of temporal height with exponent $\pm\alpha$ the spatial multiplier is one and the temporal multiplier is no larger. For height $y$ from the middle, use $\cosh(\alpha y)/\cosh(j\alpha)$ between sources at $\pm j$. From a source at zero use $\sinh(\alpha(2j-|y|))/\sinh(2j\alpha)$ on each half. They bound the two summed seminorm factors by $1/\cosh(j\alpha)$ and $1/(2\cosh(j\alpha))$, respectively. The composed conditional expectation has smooth kernel on a compact space by the positive Wilson integrals. Each nonconstant eigenfunction with nonzero eigenvalue has finite positive summed seminorm. Taking its largest centered eigenvalue gives (1).

## 4. A separate variation bound

For comparison, the exact worst directional derivative of an event probability is $2/(3\pi)$. Indeed $X=v\cdot U$ has density $f(x)$ proportional to $e^{ax}\sinh(b\sqrt{1-x^2})/b$, where $a=h\cdot v$, $b=|h-av|$, with the continuous value at zero, by integration over the transverse two-sphere. Choose $g_c\propto e^{cx}\sqrt{1-x^2}$ with the same mean $m$ by strict monotonicity and the endpoint limits. Then $\log(f/g_c)$ is concave. In fact $\log(\sinh\sqrt u/\sqrt u)$ is increasing concave for $u\ge0$ by differentiation and $2\sinh^2 t\le t\sinh t\cosh t+t^2$ from the power series. Apply it to $b^2(1-x^2)$. Thus $f-g_c$ either vanishes or has signs $-,+,-$ by equality of mass and mean. Subtracting the chord through the two crossings from $(x-m)_+$ gives $E_f(X-m)_+\le E_{g_c}(X-m)_+$.

By symmetry take $c\ge0$. For $c>0$, the log ratio of $g_c(m+t)$ to $g_c(m-t)$ is concave in $0<t<1-m$ by differentiating twice, and vanishes at zero. The density difference, extended with zero outside the support, therefore has signs $+,-$ since its integral weighted by $t$ is zero. Hence $P_{g_c}(X>m)\ge1/2$ and $E_{g_c}(X-m)_+^2\le\operatorname{Var}_{g_c}(X)/2$. The derivative of $E_{g_c}(X-m)_+$ in $c$ is the last positive-part second moment minus $P_{g_c}(X>m)\operatorname{Var}_{g_c}(X)$, so the maximum occurs at zero. There it is $2/(3\pi)$, attained for the hemisphere event. Integrating event derivatives as in OF55 gives cost $4\beta/(3\pi)$ per shared plaquette and the smaller sufficient range $\beta<\pi/24$.

## 5. Large fields do not remove zero fields

At any free link the six three-link staple paths are edge disjoint on these slabs. Realize three $+1$ and three $-1$ products by central link choices, allowing the fixed rows to be chosen for this example. The field vanishes. Varying any of the eighteen other links separately along a unit-speed geodesic changes the field at speed $\beta$. For the chord-linear observable in that field direction the derivative is exactly $\beta/4$ by Haar covariance. The derivatives persist arbitrarily closely on positive-density neighborhoods. Thus a comparison using the worst individual chord influences and the unweighted maximal free row sum cannot give a strict contraction for $\beta\ge2/9$ once one star has all its neighbors free, as happens at $j\ge2$ in the intervals of §3.

Even arbitrary positive row weights encounter a barrier. Use any single nonnegative matrix of individual chord influences valid over all boundary rows, taking the supremum separately for each ordered pair of links. On the free links it dominates $\beta/4$ times the symmetric plaquette adjacency matrix by the construction above. The interval of length $2j$ has $(8j-3)n^3$ free links. Each of the $6n^3$ fixed tangential links has three free neighbors in its unique inward plaquette. The constant-vector Rayleigh quotient of the scaled adjacency matrix therefore equals
$$
             \frac{18\beta}{4}\left(1-\frac1{8j-3}\right).
$$
Any induced weighted maximum norm dominates this quotient by positivity and the spectral radius of the symmetric lower matrix. Strict contraction is impossible for this method for every $j$ when $\beta\ge5/18$, and for all large $j$ when $\beta>2/9$. This obstruction leaves open the actual gauge-invariant bridge angle, cancellations between links and methods paying for atypical configurations.

[Replay](staple55.py) with `flock /tmp/ym55lock python3 -B staple55.py`. The computation tests the discriminant, tilted projections, field cancellation and the sharp local derivative. Numerical tests on single links do not certify a slab estimate.
