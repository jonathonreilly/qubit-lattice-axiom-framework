# PS259. Three temporal cuts for the ordinary antipode comparison

29 December 2026 UTC. Use [SW259 (1)–(4)](sweep259.md)'s ordinary isotropic four-dimensional Wilson SU(2), coupling $b$, probability Haar, spatial side $s\ge4$ and even $h\ge4$. This is an alternative sampling experiment with modified ensembles. It eliminates evaluation of the marginalized kernels in that comparison. It does not give efficient generation of the ensembles. [Checks](seam259.py).

## 1. An extensive fluctuation despite exact cancellation of the bulk

Use four runs of $h$ time layers each, labeled $1,2,3,4$. Each last layer retains its own outgoing time links. Close the runs with successor permutations
$$
             P=(1)(234),\qquad Q=(12)(34).
$$
For example run 3 feeds 4 in both. On the **same variables** use $S_P,S_Q$, the sums of $1-\operatorname{Tr}U_p/2$ using those successors. Put
$$
 Y=b(S_P-S_Q),\qquad
 F(z)=\log\int e^{-bS_P+zY},\qquad 0\le z\le1 .
$$
Only three terminal layers change their temporal faces. No magnetic term changes. Integrating all temporal links and splitting spatial weights across transfers therefore gives
$$
 F(1)-F(0)=\log p_h,\qquad
 F'(z)=E_z Y,\quad F''(z)=\operatorname{Var}_z Y,\qquad |Y|\le B=18bs^3 .
$$
The endpoint cycles are ordinary integrals of periods $h,3h$ and $2h,2h$, respectively. The ordinary Perron powers are identical. The interpolated law need not have either gauge symmetry.

In fact, uniformly in these periods and sides,
$$
             \int_0^1 \operatorname{Var}_z Y\,dz
              =18bs^3[1+O(\log(1+b)/b)]\qquad(b\to\infty).           \tag{1}
$$
Under either endpoint law a changed temporal face using the **other** wiring has mean half trace zero. At the starting vertex of the wrongly supplied spatial link apply the central gauge flip in that endpoint geometry. It changes that link's sign, touching neither the supplying time links nor the original lower spatial link, since their true incoming row differs from the wrongly supplied one. For the correct wiring the mean half trace, averaged over a temporal layer, is $1-O(\log(1+b)/b)$. Indeed on each ordinary component of volume $V$ the ball estimate of [MP259 §1](price259.md) gives $E_b S=-f'(b)\le-f(b)/b\le C V\log(1+b)/b$ by convexity. Use nonnegativity and translation invariance of temporal layers there. Thus $F'(0)$ is $-9bs^3$ up to this relative error and $F'(1)$ is $+9bs^3$ to the same accuracy. Subtraction proves (1).

## 2. Price of independent draws

Divide $[0,1]$ into $n$ equal intervals. Independently choose one uniform point per interval and draw one exact independent normalized interpolated field at that point. The mean $L$ of the resulting $Y$ readings satisfies
$$
 E L=\log p_h,\qquad
 \frac{F'(1)-F'(0)}n\le \operatorname{Var} L
 \le\frac{2B}n+\frac{B^2}{n^2}.                                      \tag{2}
$$
The conditional variance contributes the left side exactly. The remaining variance is bounded by the sum of squared increments of $F'$ divided by $4n^2$ using its monotonicity. Their sum before squaring is at most $2B$. For $0<\delta\le1$ take $n=\max(1,\lceil16B/\delta^2\rceil)$, obtaining failure probability below $1/4$ for additive log error $\delta$ by Chebyshev. The median of an odd number at least $8\log(J/\zeta)$ of independent batches suffices for $J$ prescribed comparisons and total failure probability $\zeta$ by Hoeffding. Freeze a data-selected mesh before fresh validation. Equation (1) forces order $bs^3/\delta^2$ draws for this particular estimator at mean-square error $\delta^2$ for large $b$. Other estimators are not bounded below here.

The same cuts on $r$ independent systems multiply $p_h$ to its $r$th power and multiply the integrated variance by $r$. To estimate the total logarithm at fixed accuracy one can use (2) with $rB$. Sharing the field across runs destroys that variance formula. A sign with energy tending to zero still defeats a single reading by SW259 §4. The coupling or period sweep remains necessary for this argument.

**Decision.** For SW259 (4) the unresolved bound at a mesh endpoint is
$$
       \int_0^1 [E_zY+E_{1-z}Y]\,dz > 2\log(8/9)+4\eta .
$$
This is sufficient with $q\ge e^{-\eta}$ on the mesh. Seek signed cancellation at the true tuning. Neither the endpoint gauge cancellation nor a small relative error in (1) controls this order-one integral. The test looks at a common change in geometry before taking expectations. [TS112](tensor112.md) uses two matched ends and a different exchange. [Source record](sources259.md). Same-family calculation without independent or formal verification.
