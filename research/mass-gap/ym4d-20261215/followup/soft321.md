# SP321. No exact links in a full Wilson purity test

31 December 2026 UTC. Working deduction and [finite controls](soft321.py) after [GP321](tensor321.md) and [OP321](pin321.md). The precision of a **single noisy observation per link** can be reduced to order the number of links at the compact logarithmic tuning. This addresses whether the unobserved part could hide a slow state. The value of the resulting finite-precision test remains open.

## 1. Finite precision and the centered spectrum

Use the full isotropic Wilson SU(2) setting, periods, $\beta\ge2$, ordinary normalization, $R,W,Z_t,p_i,P,\pi$ and $h_*$ of OP321. On every one of the $N=3s^3$ spatial links take the Gaussian observation $h=qX+\sqrt q\,G$ at precision $q>0$, with independent standard four-vectors in $G$. Draw $X$ from the ordinary period-$t$ row marginal. The statistic $\Phi(h)$ of GP321 is a normalized log ratio using this one common field. Set $D=e^{\Phi(h)}$ and write $\mu$ for the observation law.

Take $C_0\ge1$ from [OM308 (2)](omit308.md), $J=N+\log t$, $A_0=6(8+\log C_0)$, $L=4A_0+1$ and
$$
 q\ge\max(\beta^2,2400\beta),\qquad
 U=800 L\beta J/q,\qquad
 b=\exp(432\beta^2 N/q-t\delta/2),\qquad \delta>0,
$$
$$
 a=2\delta(1+e^{U/2})^2+4\delta+4t^{-8}+t^{-6}+4N e^{-q/16}.
$$
Then **all of OP321 (1) and (7) hold** with these $a,b$ for this observation. In particular
$$
 \boxed{\quad P\le .79\quad\Longrightarrow\quad
 E_\mu\min(\Phi,4)\ \ge\ h_*-6(a+e^2b).\quad}                        \tag{1}
$$
At $s=2t,\ t/m\to B_*>0,\ \beta/\log m\to c\in(0,\infty)$ take
$$
 q=\max(\beta^2,2400\beta,1600L\beta J/\log t),\qquad
 \delta=(\log t)^3/t .                                               \tag{2}
$$
Here $U\le(\log t)/2$, $\beta^2 N/q=O((\log t)^2)$, and $a+b\to0$. Thus **one** upper limit below $h_*$ at (2) suffices. The same holds for the uncapped mean, which now requires the signed integral in GP321 (2) only up to $q$. This precision is $O_c(N)$, whereas a vanishing absolute error by GP321 (6) alone would use $q/(N\beta^2)\to\infty$. The comparison does not claim vanishing absolute error for the uncapped log. It passes a spectral test directly.

## 2. The common posterior and its fast levels

Use product Haar on rows. As reference for $h$ take the image of Haar under the Gaussian channel. Its likelihood given a row is
$$
 k_h(X)=\prod_e e^{h_e\cdot X_e}/I(h_e),\qquad
 I(z)=\int_{S^3}e^{z\cdot x}\,dx .
$$
Write $\mu(h)$ for the density relative to that reference. Replace the OP321 fiber integrals for $\sigma$ and $\mu$ by integrals against $k_h(X)dX$ on the **entire** row. In $D$ use two copies of that measure. Normalizers cancel to give exactly GP321's $e^\Phi$. Then $D\ge1$, $E_\mu\sigma=p$, and the squared identity of OP321 (3) is unchanged. The Gaussian randomness here is independent given the row, even under the stationary law used below. The same line minimization identity in OP321 (5) holds, now over functions of the observation, by integrating against the reference.

Call the field regular if $|h_e|\ge q/2$ everywhere. Failure costs at most $4Ne^{-q/16}$ given any row by the Gaussian bound of GP321 (5). On regular fields
$$
  \int k_h(X)W(X,X)\,dX
    \le e^{432\beta^2 N/q}\iint k_h(X)k_h(X')W(X,X')\,dX\,dX'
    \le e^{432\beta^2 N/q}\mu(h)\sqrt D.                            \tag{3}
$$
Indeed untie one link pair at a time. For all other links and temporal variables fixed, the two distinct ends of the slab have weights $e^{u\cdot x+v\cdot x'}$, $|u|,|v|\le6\beta$. No plaquette joins the two ends because $t/2\ge2$. The log price of tying the variables together is
$\log I(h_e+u+v)+\log I(h_e)-\log I(h_e+u)-\log I(h_e+v)$.
The Hessian of $\log I$ is covariance, of norm at most $3/|z|$ by the radial mean estimate in GP321 (5), bounding the mean squared distance to $z/|z|$. On the interpolation rectangle $|z|\ge q/4$. Integrating this Hessian proves (3), including after all other positive integrations. Thus the complementary posterior mass outside $Q=\{r_i\ge e^{-\delta}\}$ costs at most $b\sqrt D$ as in OP321 (4). No bound on the total multiplicity at fixed energy was used.

## 3. Conditional contraction under a regular field

Given $h$, the two stationary arms $Y,Z$ of OP321 have identical unary factors and joint kernel, up to scalars,
$$
 {\cal K}(y,z)=\exp F(\beta u(y)+\beta u(z)),\qquad
 F(c)=\log\int \exp((h+c)\cdot X-S(X))\,dX .
$$
Here $S$ is the full spatial Wilson action and $u(y),u(z)$ the arrays of transported unit temporal neighbors. The two middle Perron factors cancel in the stationary triple. The sole inserted likelihood there is $k_h(X)$, not its square.

For regular $h$ and fields $c,c'$ of length at most $2\beta$ at each link,
$$
 \|\nabla F(c)-\nabla F(c')\|_2 \le (200/q)\|c-c'\|_2 .              \tag{4}
$$
We give the coupling proof to specify its volume dependence. Conditional on all other links one link has density proportional to $e^{(h_e+v)\cdot x}$, $|v|\le6\beta$. For two such parameters $v,v'$ couple their common density by equality, transporting the remaining mass independently. Its expected chord cost is at most $\int|x-n_e||f_v-f_{v'}|\,dx$ with $n_e=h_e/|h_e|$ and normalized densities $f$. Differentiate on the segment. At every intermediate parameter the variance in a unit direction is at most $12/q$ as in (3). The second norm of $x-n_e$ is at most $\sqrt{12/q}+24\beta/q$ by the change of direction and the same estimate. Cauchy on the centered derivative yields cost at most $100|v-v'|/q$ as $q\ge\beta^2$.

Start with any coupling of the two Gibbs laws and update one uniformly chosen link in both, preserving the marginals. Let $d_e$ be the expected chord at link $e$. In the update $|v-v'|$ is bounded by $|c_e-c'_e|$ plus $\beta$ times the sum of the chords on the other links of the four incident spatial faces. The incidence matrix is symmetric with row sum 12. Thus
$$
 \|d_{\rm new}\|_2\le
 (1-1/N+1200\beta/(qN))\|d\|_2+100\|c-c'\|_2/(qN).
$$
Iterate and use that expectation differences are bounded by these costs, giving (4). This argument makes no assumption about mixing of the original low-field Wilson law.

Keep an arm if $\beta\sum_e |u_e(Y)-n_e|^2\le LJ$, and analogously for $Z$. On the kept square integrate (4) in the direction of the first difference of fields while changing the second. The absolute log cross ratio of $\mathcal K$ is bounded by
$$
             (200/q)\beta^2(2\sqrt{LJ/\beta})^2=U .                 \tag{5}
$$
Thus the product of conditional kept marginals is dominated by $e^U$ times the kept pair law as in OP321 §3. The line cost on these pairs is at most $2\delta(1+e^{U/2})^2$ after averaging. In particular no random-field acceptance probability occurs in a denominator of this estimate.

## 4. Rejected arms and the thermal conclusion

Use the slow vector $V(X)$ of OP321 §3 in the stationary law and sample the observation independently given $X$. On $\|G\|^2\le24J$ one has
$$
 \beta\|n-X\|^2\le 4\beta\|G\|^2/q\le96\beta J/q .
$$
The exceptional Gaussian probability is at most $4^N e^{-6J}\le t^{-6}$ by its exponential moment at $1/4$. It costs the same bound for the expected squared norm of $V$ by independence. Hence on regular fields outside this exception, an arm can fail only if the sum of actual temporal plaquette actions $\frac12\beta\|X-u(Y)\|^2$ exceeds $A_0 J$. Indeed use the squared triangle inequality with factor two and $192\beta/q\le1$.

For this temporal mark $F_0$, the one-step normalized operator $R_{F_0}$ is symmetric by time reflection. In the trace of its $2l$-th power the temporal plaquettes of all marks are distinct, even on consecutive steps. OM308 (2) on that torus gives
$$
 \operatorname{Tr}R_{F_0}^{2l}\le Z_{2l}
                 ( C_0^N e^{-A_0 J/6})^{2l},
 \qquad \|R_{F_0}\|\le t^{-8}.
$$
Take roots at fixed cutoff and side. As in OP321 (6), the marked paired expectation of $V(X),V(Y)$ is bounded above by this operator norm. Charging $\|V(X)\|^2$ on this event costs at most $2t^{-8}+2\delta$, since $E\|V(X)-V(Y)\|^2\le2\delta$. Sum for the two arms.

This bounds the regular-field part of $E_\mu(1-\tau-w)$ in OP321 (5) by $a-4N e^{-q/16}$. On irregular fields charge the entire $1-w$ by one, with $\mu$-probability at most $4N e^{-q/16}$. Apply OP321 §4 with (3) on the regular fields only, proving (1) and the asserted hinge and inverse estimates. These are uniform population bounds on the **whole** thermal list. They neither select observables with large overlap nor use a lower bound on the stationary mass of a sector.

## 5. Adverse tests, costs and decision

An abstract parity on $N$ signs with one-step persistence $\rho$ has GP321's exact response
$\Phi(h)=\log(1+c\prod_i\tanh^2 h_i)$, $c=2\rho^{t/2}/(1+\rho^t)$. Every fixed precision misses the parity as $N\to\infty$. At (2) the product tends to one in probability. With probability at least $1-2N e^{-q/8}$ all fields have magnitude at least $q/2$, so the deficit is at most $4N e^{-q}$. Thus a collapsing $\rho=e^{-1/m^2}$ fails the desired upper, and $\rho=e^{-1/m}$ passes at sufficiently large fixed $B_*$. A rare collapsing reset still has $P\to1/2$ irrespective of its stationary mass. The six lowest real nonzero massless oscillators have $P<.61$ at this aspect. Neither can pass a test satisfying (1) with vanishing error. The signs and oscillators are comparison models with no presumed Wilson conditional law.

Independent copies add the log before capping. Reusing one observed field in every copy changes the distribution of the capped total. The bounded score itself needs at most $\lceil4/(\eta\epsilon^2)\rceil$ independent ordinary row and observation pairs at accuracy $\epsilon$, failure probability $\eta$, if $\Phi$ is evaluated exactly. Given such a pair, the single and double partition factors in GP321 are required. For example let $H=\sum_e|h_e|$. Their raw integrands are in $[e^{-H},e^H]$ and $[e^{-2H},e^{2H}]$, respectively. For $0<\alpha<1/2$ use $\lceil2e^{8H}/(\zeta\alpha^2)\rceil$ fresh independent ordinary paths for each. Relative error $\alpha$ for both holds except with probability $\zeta$ by variance and a union bound. The log ratio then costs at most $6\alpha$ additive error, also after clamping to $[0,4]$. Allocate failure across the requested observations. This finite expectation at fixed parameters uses Gaussian tails but may be extremely expensive. The faster draw bound in GP321 for the **mean signed integral** does not directly price this nonlinear cap.

**Decision.** Test $E_\mu\min(\Phi,4)$ at (2) or, more strongly, the signed response integrated only to (2). The missing estimate is a strict upper below $h_*$ at one fixed physical aspect. The worst-case comparison (5) loses the sum of temporal actions over the whole spatial volume. To lower the required precision further, replace this cross ratio by a conditional variance comparison that exploits the directions of the differences. The parity forbids a fixed-precision argument without new dynamics. If the test passes, [SD311](drift311.md) and [UD311](unique311.md) on their stated inputs address all larger sides and all normalized survivors after arbitrary waits. Take stationary time first, then space at fixed cutoff, continuum on a total interacting match and positive delay to zero last. Neither the absolute margin nor that match or a simple unselected limiting vacuum has been obtained.

The specific common-field, two-placement and repeated-mark comparisons use the separate primary readings in [GP321 §5](tensor321.md) and [the prior record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round321.md). No arithmetic input or formal standing. The coupling above is a direct random-scan calculation on the high-field conditional specification. It gives no bound for the physical transfer by itself.
