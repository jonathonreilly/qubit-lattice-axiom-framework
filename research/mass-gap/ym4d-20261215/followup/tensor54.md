# TN54. A conditional transfer on a spatial tree and a test after arbitrarily long waits

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-tensor54. Exploratory argument on [6c99a4d5](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6c99a4d5118861822a0bf7469c99fa92b0541c31), using [HS51 §1](static51.md), [EL45 §1](external45.md), [FC52 §2](forest52.md) and [TN53](tensor53.md). No empirical or framework premise. No independent or formal verification.

On a spanning tree each link can be reduced from a unit quaternion to its real part in the crossing. The integrated one-end weights still couple the links. One upper on delayed covariances for this reduced kernel would imply a physical gap, including simplicity, on a matched completion. That upper remains open.

## 1. One fixed conditional kernel

Use isotropic four-dimensional pure Wilson SU(2), half trace, probability Haar, even periodic spatial side $n\ge4$, $N=3n^3$, $\beta\ge2$. At each cutoff take stationary time first. Write $P$ for the raw transfer $M(x)e^{\beta x\cdot y}M(y)$ divided by its own top eigenvalue and conjugated by its positive normalized Perron function $\phi$. Here $M^2$ is the spatial Wilson weight. Take $\pi=\phi^2 dx$, $h=M\phi$ and all vertex-gauge-invariant functions. In temporal gauge the stationary pair has law
$$
 q(dx,dy)\propto h(x)h(y)e^{\beta x\cdot y}dx\,dy.
$$
The raw $P$ preserves this function space by common gauge symmetry. Its restriction gives the projected transfer there. In particular a real bounded centered invariant prediction $v$ has one-step return $B(v)=\langle v,Pv\rangle_\pi$.

Draw $V=\sqrt\beta(X+Y)+G$ for standard independent Gaussian $G$ in $4N$ coordinates on this very pair. The likelihood cancels the crossing, so conditional on $V$ the ends are iid with density proportional to $h(x)e^{\sqrt\beta V\cdot x}$. For **any** observation $Z$ drawn from $V$ alone, let $\mu_z$ be the conditional law of $X$ and $L_z$ the transition from $X$ to $Y$ in the conditional pair. This is a positive self-adjoint Markov contraction on $L^2(\mu_z)$ by the iid mixture. All normalization is by the conditional row integral. In particular $L_z$ need not preserve the original symmetries.

Take a spatial forest $F$, even a full spanning tree. Retain only $V_e/|V_e|$ for $e\in F$. Simultaneous vertex gauges rotate the labels transitively, by solving along each rooted tree. The measures and the joint experiment are equivariant, so the labels have product Haar law independent of every jointly invariant reading of $(X,Y)$, including the pair $(v(X),v(Y))$. In fact the conditional pair at every orientation is obtained from that at identity by a common gauge. These versions follow by the continuous, positive densities after polar integration. We can thus use **one deterministic kernel** at identity for all invariant readings. Its pair density against product Haar is proportional to
$$
 h(x)h(y)\exp\left(\beta\sum_{e\notin F} x_e\cdot y_e\right)
 \prod_{e\in F} H(\operatorname{Re} x_e+\operatorname{Re} y_e),
 \qquad H(u)=\int_0^\infty r^3e^{-r^2/2+\sqrt\beta r u}\,dr .       \tag{1}
$$
Indeed the omitted Gaussian readings integrate back to the old crossing, while on $F$ the polar Jacobian remains. Write $p(x)=(x_{F^c},(\operatorname{Re}x_e)_{e\in F})$. Push $h(x)dx$ forward by $p$ for the one-end measure. Use the displayed crossing on that space with its actual row normalization and pair marginal $\bar\mu$, giving $\bar L$. Put $\bar v=E_h[v\mid p]$ using normalized $h\,dx$. Conditional on both reduced ends, the lost coordinates are independent between the two ends with these very one-end laws. Thus for each $k\ge1$
$$
 \langle v,L_{\bf1}^k v\rangle_{\mu_{\bf1}}
   =\langle\bar v,\bar L^k\bar v\rangle_{\bar\mu}.
$$
Indeed $L_{\bf1}$ is the composition of conditional expectation, $\bar L$ and pullback. At $k=1$ the answer equals $B(v)$, and $\bar v$ is centered. Equalities to the unconditioned powers at higher $k$ are unnecessary and generally unjustified. The reduction removes two intrinsic angular variables on each tree link. It does not factor $h$.

## 2. A geometric number of conditional redraws

For $0<\rho<1$ define
$$
 r(x)=\frac{(1-\rho)x}{1-\rho x},\qquad
 g(x)=\frac{x(1-x)}{1-\rho x}=\frac{x-r(x)}{\rho}.
$$
At fixed $z$, $r(L_z)$ propagates a geometric number $K\ge1$ of steps with $\Pr(K=k)=(1-\rho)\rho^{k-1}$. Write $d_z=r(L_z)v-r(P)v$. Then
$$
 \boxed{\quad\langle v,g(P)v\rangle_\pi
   =E\langle v,g(L_Z)v\rangle_{\mu_Z}
     +\frac{E\langle d_Z,(I-\rho L_Z)d_Z\rangle_{\mu_Z}}{1-\rho}.\quad}    \tag{2}
$$
To prove this, minimize over $u$ the quadratic
$$
 \langle u,(I-\rho L_z)u\rangle_{\mu_z}
     -2(1-\rho)\langle u,L_zv\rangle_{\mu_z}.
$$
The minimizer is $r(L_z)v$, the minimum $-(1-\rho)\langle r(L_z)v,L_zv\rangle_{\mu_z}$. With $u$ independent of $z$ the averaged form is the same quadratic with $(P,\pi)$, by the true pair marginals. Subtract the minima and use $r(x)=(1-\rho)x+\rho xr(x)$, then $g=(x-r)/\rho$. All minimizers are bounded by $\|v\|_\infty$. This proves (2) without a common density floor or commutation. In (1) the first term is just $\langle\bar v,g(\bar L)\bar v\rangle_{\bar\mu}$.

In particular **holding** a common observation through the walk can only increase the averaged geometrically delayed return over the true one. A large retained coefficient at the conditional level can overestimate the true slow signal. One can recover part of the difference in (2) without sampling $r(P)$. For nested observations $Z_i$ between $Z_0$ constant and $Z_m=V$ (or the full record including $V$), apply (2) conditionally between successive levels. The terminal kernel projects onto constants. For any starting index $1\le j\le m$ we obtain
$$
 \sum_{i=j}^{m-1} E\left| E\left[(v-r(L_{Z_i})v)(X)\mid Z_{i+1}\right]\right|^2
 \ \le\ E\langle v,g(L_{Z_j})v\rangle_{\mu_{Z_j}}
 \ \le\ \langle v,g(P)v\rangle_\pi.                                 \tag{3}
$$
Indeed $(I-\rho L)/(1-\rho)\ge I$ and the new conditional mean of $r(L_{Z_{i+1}})v$ equals the new conditional mean of $v$. Each old mean of the difference is zero. The increments use one actual nested experiment. Copying a label gives zero.

**Continuous version.** Take $W=\sqrt\beta(X+Y)$ and $Z_s=sW+B_s^{\rm noise}$, $0\le s\le1$, with $B_1^{\rm noise}=G$. The bridge below any precision is independent given its endpoint, and the whole path is generated from $V$. Here
$$
 q_{s,z}(x,y)\propto h(x)h(y)e^{\sqrt\beta z\cdot(x+y)+(1-s)\beta x\cdot y}.
$$
With $b_s(f)=\operatorname{Cov}(f(X),W\mid Z_s)$ evaluated at the indicated conditional law,
$$
 \int_0^1 E|b_s(v-r(L_{Z_s})v)|^2 ds\le\langle v,g(P)v\rangle_\pi,
 \qquad \int_0^1 E|b_s(v)|^2 ds=B(v).                              \tag{4}
$$
For the first bound one may include $j=0$ in (3). Freeze the function at the left endpoint of each interval. The conditional mean increment then has expected square equal to the integral over that interval of the expected squared conditional covariance, by [EL45 §1](external45.md) or the following calculation. Differentiate the ratio of likelihood integrals with weight $\exp(z\cdot W-s|W|^2/2)$ in $z$. Its gradient is that covariance. The ratio along the observation path is a bounded martingale with this diffusion coefficient since the innovation has unit quadratic variation. The square identity gives the claimed integral, also with a bounded function chosen from the earlier observation. At fixed cutoff, the kernels are continuous in $(s,z)$ in uniform row total variation locally by the displayed density and compactness. The geometric series gives the same continuity for $r(L_{s,z})v$ in supremum norm. Bounded convergence along continuous paths proves the first inequality. For $v$ itself, the terminal conditional mean has squared norm $B(v)$ by iid and the initial mean vanishes. This proves the equality. Formula (4) makes no estimate of a worst posterior eigenvector and pays no maximum over observation blocks.

## 3. Deleting whole crossings at a price independent of the wait and depth

The following second comparison exploits the Wilson radial law. Put $\ell(x)=(1-x)/(1-\rho x)=1-r(x)$. For any reversible pair $(A,B)$, with transition $T$ and first marginal $\nu$,
$$
 \langle v,\ell(T)v\rangle_\nu
   =\inf_u E\left[\frac{(u(A)-v(A))^2}{\rho}
             +\frac{(u(A)-u(B))^2}{2(1-\rho)}\right].               \tag{5}
$$
Complete the square, with minimizer $(1-\rho)(I-\rho T)^{-1}v$. Bounded $u$ suffice here. For invariant $v$, (2) also gives $\ell(P)[v]\ge\ell(L_{\bf1})[v]$, using square brackets for quadratic forms in each kernel's own marginal. Equivalently apply (5) before and after conditioning.

In (1) replace **every** tree factor, writing $a_0=\operatorname{Re} x_e$, $b_0=\operatorname{Re}y_e$, by
$$
 \frac{H(1+a_0)H(1+b_0)}{H(2)} .
$$
Normalize the resulting pair by its own total mass, and denote its transition by $T_F$. The crossing is now entirely on $F^c$. Indeed the new one-end weight on $F^c$ is the projection of
$h(x)\prod_{e\in F}H(1+\operatorname{Re}x_e)\,dx$
up to a constant. Positive powers have the same reduction as in §1 with conditional expectation in this changed measure. In particular for its full marginal $\nu_F$, $v_F=E_{\nu_F}[v\mid x_{F^c}]$ and its reduced operator $\bar T_F$, one must keep
$$
 \ell(T_F)[v]=\|v-v_F\|_{\nu_F}^2+\ell(\bar T_F)[v_F].
$$
The discarded directions have $\ell(0)=1$. This remains a positive transfer. Let $J_e$ be the log ratio of the old tree factor to its replacement, $J=\sum_F J_e$, $\alpha=E_{\bf1}e^{-J}$ under the conditional pair (1). Then
$$
 \boxed{\qquad \ell(P)[v]\ge\alpha\,\ell(T_F)[v],\qquad
        \alpha\ge \exp(-C |F|/\beta).\qquad}                       \tag{6}
$$
In particular $O(\beta)$ edges may be removed with a bounded multiplicative loss, even at geometric mean depth of order $1/a$ for lattice spacing $a$. There is no product of losses over the walk.

**Proof.** The second derivative of $\log H(u)$ is $\beta\operatorname{Var}(r)$ in the defining radial law. This variance is at most one. Integrate the derivative of $(r-Er)$ times the radial density on the half-line to get
$1=\operatorname{Var}(r)-3\operatorname{Cov}(r,1/r)$, and the covariance is nonpositive. Integrating the mixed derivative over $[a_0,1]\times[b_0,1]$ yields $0\le J_e\le\beta(1-a_0)(1-b_0)$. Consequently the unnormalized replacement is a submeasure. Apply (5) to its nonnegative costs and then take the infimum to obtain the first inequality.

For the price, under (1) the two real parts have the law of $X_e\cdot\theta_e,Y_e\cdot\theta_e$ on the original experiment, with $\theta_e=V_e/|V_e|$, by common gauge rotation. Almost surely
$$
 |X_e-\theta_e|\le 2|X_e-V_e/(2\sqrt\beta)|
            \le |X_e-Y_e|+|G_e|/\sqrt\beta
$$
and likewise for $Y_e$. Use [H17.3](heat17.md) for the fourth moment of the temporal face, $E|X_e-Y_e|^4\le C\beta^{-2}$. At fixed side and coupling the periodic temporal face bound passes to infinite time by Perron convergence. In temporal gauge the projected transition has the same expectation of this face with the adjacent crossing left raw and the seam elsewhere. Equivalently the other arc converges to the invariant Perron projector. Since $1-X_e\cdot\theta_e=|X_e-\theta_e|^2/2$, Cauchy gives $E_{\bf1}J_e\le C/\beta$. Sum and use Jensen. No independence of the tree links was used. For $|F|=o(\beta)$ the two normalized pairs even differ by $o(1)$ in total variation because the original is a mixture with weight $\alpha$ on the replacement.

**Sharp order of the paid deletion.** In fact for an absolute $c>0$ and every bounded invariant $v$ (tensorcrit54),
$$
 \alpha\le e^{-c|F|/\beta},\qquad
 \alpha\,\ell(T_F)[v]\le e^{-c|F|/\beta}\ell(P)[v].                   \tag{6a}
$$
Condition on the initial pair $X,Y$. The directions $\theta_e$ are now independent. Each has density against probability Haar bounded by $C\beta^{3/2}$, by integrating $r^3 e^{-(r-|m|)^2/2}$ for shift length $|m|\le2\sqrt\beta$. Choose an absolute $\delta\in(0,1)$ small. The two caps of chord radius $\delta/\sqrt\beta$ about $X_e,Y_e$ have total probability at most $1/2$ by the three-dimensional cap volume. Outside, each deficit is at least $\delta^2/(2\beta)$. Restrict the rectangle for $J_e$ to $[1-\delta^2/(2\beta),1]^2$. Throughout it the radial variance is bounded below by a positive constant. Indeed at radial location $m'=\sqrt\beta u\ge\sqrt\beta$ the density is proportional to $r^3e^{-(r-m')^2/2}$ with integral at most $C(m')^3$. Both $[m',m'+1/4]$ and $[m'+1,m'+5/4]$ have positive absolute mass. Thus $J_e\ge c'/\beta$ on the cap complement. Independence conditional on the pair gives
$$
 E_G\!\left[e^{-J(X\cdot\theta,Y\cdot\theta)}\mid X,Y\right]
     \le e^{-c|F|/\beta},
$$
with the dots taken per link. For any nonnegative jointly invariant cost the law after rotating to identity gives the same weighted expectation in (1). Use the constant cost and then the cost of (5) with the **original** minimizer for $P$, which is invariant since $P$ commutes with vertex gauges. The infimum for $T_F$ can only decrease the second value. This proves (6a). In particular the uncorrected test using the right side of (6) cannot succeed for any nonzero matched reading when $|F|/\beta\to\infty$. This obstruction is specific to paying for just the indicated submeasure.

**Retaining the other terms.** The difference between a radial crossing and its rank-one replacement is a positive semidefinite kernel by orthogonal projection of $r\mapsto e^{\sqrt\beta ra_0}$ off the vector for $a_0=1$ in the radial integral. It is also entrywise nonnegative by $J_e\ge0$. Expand the product in (1), selecting this difference on a subset $S\subseteq F$ and the replacement elsewhere. The one-end weights and the off-tree crossing preserve both positivities. Ignore terms of mass zero. The result is a probability mixture of reversible positive conditional transfers $T_S$ with weights $\omega_S$ on normalized pairs. By (5),
$$
 \ell(P)[v]\ge\sum_S\omega_S\ell(T_S)[v],
 \qquad \sum_S\omega_S |S|\le C|F|/\beta .                          \tag{6b}
$$
Indeed sample (1) first and select each link independently given that pair with probability $1-e^{-J_e}\le J_e$. Thus at fixed $K>0$ dropping all terms with $|S|>K|F|/\beta$ discards mass at most $C/K$. In the quadratic estimate with $|v|\le M$ this loses at most $CM^2/K$ since $0\le\ell\le1$. This is an **absolute** bound, inadequate by itself at large waits or tiny overlaps. A chosen subset is held fixed within its test. Reweighting after every step changes the experiment. Empty $S$ alone is exactly (6). No sampling or mixing bound for $T_S$ follows.

**Alternatively keep the actual Gaussian on $F$.** With $Z=V_F$, (2) holds with all crossings on $F$ deleted from the conditional kernel, now with random unary fields $\sqrt\beta V_e$. For every invariant reading $A=A(X,Y)$,
$$
 I(A;V_F)\le C|F|/\beta
$$
in nats. The directions are ancillary even jointly with the radii and $A$, by the same forest rotations. Given the pair, compare each radius to the norm of a standard four-dimensional Gaussian shifted by length $2\sqrt\beta$. Rotate the conditional shift to the same axis before taking norms. Data processing on the Gaussian KL cost bounds the average divergence from the product reference by
$\frac\beta2\sum_{e\in F} E(2-|X_e+Y_e|)^2\le C|F|/\beta$
using $2-|X_e+Y_e|=|X_e-Y_e|^2/(2+|X_e+Y_e|)$ and the same fourth moment. Subtracting the marginal divergence and projecting proves the claim. Neither this information bound nor the total variation estimate controls every relative return as waits grow.

The conditional one-end weights in these reductions contain the original Perron function. Using a lower-dimensional Wilson vacuum in its place would change the experiment. At logarithmic running the estimate on $\alpha$ alone is expensive for a spanning tree. Keeping (1) instead removes just the angular coordinates with no such loss.

## 4. The surviving signal

Assume a matched stationary construction on a single specified schedule $a\downarrow0$, $na\to\infty$, or with refinement first and then increasing physical side. Suppose the reconstruction has a nonnegative self-adjoint $H_{\rm phys}$, a distinguished constant and a total family in its orthogonal complement with bounded real centered invariant cutoff predictions $f_a$. Complexification is harmless. Require convergence of squared norms and all positive-time Gram returns of these predictions to those of their corresponding vectors $f$, including rounded times tending to the indicated fixed physical times. Include the constant in the reconstruction as an invariant. A positive initial buffer may be included in the predictions if that family is still total. Fix $\tau>0$, set $1-\rho=a/\tau$ for small $a$ and put $v=P^{\lfloor w/a\rfloor}f_a$.

A sufficient **open test** is one $0<d<1$ such that for every such $f$ at a sequence of fixed waits $w\to\infty$ (allowed to depend on $f$), some quantity $Q$ below satisfies
$$
               \limsup (Q-d B(v))\ge0.                              \tag{7}
$$
Take the cutoff and volume limits in the stipulated order for each wait, before increasing the wait. The following choices all satisfy $Q\le\ell(P)[v]$.

* $Q=(B(v)-\langle\bar v,r(\bar L)\bar v\rangle_{\bar\mu})/\rho$ for (1), or $E g(L_Z)[v]$ for any observation in §1, by (2) and $g(x)=x\ell(x)$. Thus (7) asks for a strict upper relative to the actual one-step return on what remains predictable after the conditional walk.
* The sum in (3), the **first** integral in (4), the mixture (6b), or $Q=\alpha\,\ell(T_F)[v]$ in (6). In this last choice keep the denominator on the original law. An arbitrarily low ratio to that norm after changing measures cannot be ignored.

Indeed $B(v)\to\|e^{-wH_{\rm phys}}f\|^2$. On the spectral measure of $v$ for $P$, putting $x=e^{-aE}$ gives $\ell(x)\to\tau E/(1+\tau E)$. For a direct justification push the spectral measure by $x\mapsto x^{1/a}\in[0,1]$. All fixed nonnegative integer moments converge by matching and monotonicity between rounded times, hence so do continuous tests by polynomial approximation. The displayed multipliers in this variable converge uniformly by monotonicity in the variable and continuity of the limit, with value one at zero. Consequently (7) yields
$$
 \int e^{-2wE}\frac{\tau E}{1+\tau E}\,d\nu_f(E)
     \ge d\int e^{-2wE}\,d\nu_f(E)
$$
for the physical spectral measure. For nonzero $f$, the exponentially reweighted probability concentrates at the infimum of its support, by comparing any tail to a smaller interval of positive mass. Thus each support lies above or at $E_*=d/(\tau(1-d))$. By totality this holds on the **whole** complement and rules out an additional invariant there. Every wait $u\ge0$ and increment $T>0$ then give norm ratio at most $e^{-T E_*}$ whenever the denominator is positive. No heat growth or estimate at a growing physical time was used. This does not prove (7), construct a matching or establish nontriviality.

## 5. Costs and attempts to break the test

For $E g(L_Z)[v]$ draw the actual pair with $Z$, then continue from $X$ for $K$ steps of $L_Z$, independent of $Y$ given $X,Z$. Use $v(X)(v(Y)-v(X_K))/\rho$. The same formula works at the deterministic orientation in (1). For (6) draw directly on (1), use $e^{-J}v(X)(v(X)-v(X_K))$ with fresh $T_F$ transitions from $X$. This pays $\alpha$ only once. Assuming exact draws and bounded $|v|\le M$, at $\rho\ge1/2$ the absolute values are at most $4M^2$. For additive tolerance $\epsilon$ and failure probability $\delta$, $\lceil16M^4/(\delta\epsilon^2)\rceil$ independent full trials suffice by Chebyshev. Mean transition count per walk is $\tau/a$. For a squared conditional mean in (3), draw two independent endpoints from the finer conditional marginal, then independent walks at the **same coarser label**, multiplying the two differences. Summing $p$ such terms by choosing a uniform term costs an additional factor $p^2$ in the sufficient trial count. Repeated copies of the same endpoint would add conditional variance. Independent whole experiments tensorize their posterior laws, and for additive centered readings the returns add by independence and stationarity, including when sharing the independent geometric length. Reusing a measurement gives no new information. These counts exclude evaluation of $v$, the Perron weight and the cost of exact sampling. Relative tolerance at large waits can be much more expensive.

**Gaussian control.** Use the independent standardized modes of [DS52 §5](discrimination52.md) with correlations $x=e^{-aE_a}$ and Gaussian crossing $x/(1-x^2)$ in place of $\beta$ per coordinate. At precision $s$ the posterior correlation is
$y_s=x(1-s)/(1+sx)$
by subtracting $s x(1+x)/(1-x+2sx)$ from both variance and covariance. For any $v$, the score component in this mode for $r(L_{Z_s})v$ is exactly $r(y_s)$ times the original component. Indeed the centered coordinate is a conditional eigenfunction, and projection of $W$ onto $X$ is affine separately in each mode. These identities also hold for unbounded square-integrable mode tests by Gaussian regression and approximation, or directly by the Hermite expansion. If all $E_a\ge c>0$, then $1-r(y_s)\ge c\tau/(1+c\tau)$ by $e^{aE_a}-1\ge ac$. Hence (4) passes (7) for all readings at all waits with the square of this constant. For a single normalized linear mode the inequality in (4) is **sharp**. Its score after subtraction is
$$
 \frac{\sqrt{x(1-x^2)}}{1-\rho x+(1+\rho)sx},
$$
by direct conditional covariance. Its integrated square equals $x(1-x)/(1-\rho x)$. A collapsing mode fails. Even a single-precision use of (2) passes in the massive case at $s=a/\tau$ for sufficiently small mesh. The squared prediction from $Z_s$ in each first Hermite coordinate is $h=sx(1+x)/(1-x+2sx)$, with $h/x\le 1-c'$ uniformly for some $c'>0$ by the energy floor. The ratio is increasing in $x$ at $s<1$. Products of Hermite degrees give products of these powers by Gaussian conditional expectation. Thus $E|E[v\mid Z_s]|^2\le(1-c')B(v)$ for centered $v$, and $\ell(L_{Z_s})$ on its centered space has lower bound $c\tau/(1+c\tau)$ since its Hermite eigenvalues before applying $\ell$ are products of powers of $y_s$. This proves the claim for $E g(L_{Z_s})[v]$. By contrast at any **fixed** $s>0$ even the massive linear mode with fixed limiting energy has $h/x\to1$, so that test fails. A common observation can cost the entire signal.

**Hidden state.** For a stationary fair sign with $P=xI+(1-x)\Pi_{\rm const}$, $x=e^{-aE}$, use crossing $\beta=\operatorname{arctanh}x$. If $E\to0$, then $\ell(x)\to0$ and every lower test fails for the centered sign. For fixed $E>0$, a fixed positive precision in (4)'s experiment reveals the sign with error tending to zero since the pair agrees with probability $(1+x)/2$ and $\beta\to\infty$. Hence the single-precision $E g(L_{Z_s})[v]$ again vanishes because $g$ annihilates the conditional constants. At any fixed small weight $b>0$ on a slow energy $E<1$, the squared ratio after increment $T$ for the return $(1-b)e^{-2u}+be^{-2uE}$ tends to $e^{-2TE}$ as $u\to\infty$. In a family with $E$ arbitrarily small or an extra static bit this defeats every common strict ratio. A vector whose norm disappears before taking late waits need not belong to the completion.

## 6. Sources and replay

See the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round54.md) and [previous source record](sources53.md). A further default-branch search for Wilson posterior conditional covariance returned no files. The open-PR search included [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114). Its stated outstanding construction and conditional history estimates supply no input here. Targeted searches on Gibbs covariance, localization and operator Jensen led to the following comparisons.

* Jun S. Liu, Wing Hung Wong and Augustine Kong, [Biometrika 81 (1994), 32–33, (9)–(10) and Theorem 3.2](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/GibbsSampling/LiuWongKongBiometrika1994.pdf#page=7), express stationary data-augmentation returns by iterated conditional projections. The two endpoints must be drawn according to the same conditional experiment. Here a separate observation is fixed for an entire walk.
* Frank Hansen and Gert K. Pedersen, [Theorem 2.1 and its proof](https://arxiv.org/pdf/math/0204049#page=6), compare operator convex functions before and after compression. Edward G. Effros, [Theorem 2.2 and proof](https://arxiv.org/pdf/0802.0006#page=3), uses square roots of the weights normalized by the combined weight in the matrix perspective for positive commuting pairs. Equation (2) instead derives its remainder by one quadratic minimization with the changing marginal explicit.

The [OpenAI reading record](reading-openai.md) and [TN53 §6](tensor53.md) are supplemented by the following proof passages from the original LaTeX at d8a83e95. They motivate tests for joint conditioning, displacement costs and copies. No arithmetic result or claimed zeta conclusion is used.

* [Euclidean, ew.tex 251–282][eu]. For a finite signed annihilating measure the one-sided triangle difference quotient isolates a **closed** hemisphere. Gaussian smoothing of absolute values recovers every even moment there. Oddness and the support constraint kill its interior. Such tests need a separating family. In (7) the required totality concerns the actual matched vectors.
* [Arithmetic, main.tex 2615–2704 and 2727–2763][ar]. The acceleration statement assumes a modular $k$-flat and excludes a modular $(k+1)$-flat. Shared instructions still count all copies. In the bounded computation verifier, sorting by address and chronological access, checking initial values and carrying forward writes with fixed padding make each accepting run contribute once with its sign. A duplicate trace would change a signed contraction. The copied-endpoint control below similarly changes a conditional square.
* [Adelic, main.tex 16492–16535][ad]. Harnack control and quadratic tails are used to transfer the common displacement to the conditional harmonic law. The swap equality uses calibrated vertices and matched size. For the rectangles the same squared offset is subtracted on both sides before the $H=J^3$ limit. In (2) the two minimizations use the same stationary marginals only after averaging. In (6) the mass of the comparison law must still be paid.
* [Simultaneous, main.tex 11974–12033][si]. With the stated share bounds, admissible intervals and constant input heights on each interval, monotonicity reduces the product test to pairing order $s$ with $j+1-s$. The cheaper capped contribution is filled first in each pair. This optimizes the **sufficient** product condition. Here summing (3) pays each new level once and retains only a lower bound.
* [Dedekind application, main.tex 11346–11425][de]. The unique representative per residue and $\alpha\mid\gamma$ recover the pad. Failure of profile domination would force the second summand small, so confinement, the Lipschitz bound and the two cell errors contradict displacement at least $v_0$. The window then cancels using one designated pad. The Wilson comparison has no exact vanishing window. It uses a nonnegative submeasure and keeps its normalization.

[Diagnostic](tensor54.py). Run `python3 -B tensor54.py`. Exact rational mixtures verify the remainder in (2), the nested conditional square, a wrong copied endpoint and a discrete radial deletion. Gaussian quadrature and radial checks are floating diagnostics without error certification. No Wilson simulation. The next target is (7) for (1) or (6b), retaining the actual one-end weight. In particular the residual scalar coordinates on a tree can still jointly encode a slow state.

[eu]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L251-L282
[ar]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2615-L2763
[ad]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16492-L16535
[si]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L11974-L12033
[de]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11346-L11425
