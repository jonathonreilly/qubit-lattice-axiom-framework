# LD279. A relative bound from a longer Wilson circle

29 December 2026 UTC. Finite working argument on [RP278 §2](reciprocal278.md) with [CR279](critic279.md) as an adverse control. [Checks](longer279.py). [Sources](sources279.md). Same-family work. No empirical or arithmetic premise.

## 1. A comparison valid at any depth

Use ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar and $\beta(1-\operatorname{Tr}U_p/2)$ once per positive square, $0<\beta<\infty$. On a periodic spatial cube take both spatial half weights and integrate the temporal links. Write $\rho=\|T\|$, $R=T/\rho$, $I_j=\operatorname{Tr}T^j$, $Z_j=I_j/\rho^j$, $G_j=\log Z_j$, with even $j\ge4$. The target is always $G_j$.

Take a longer integer period $L>j$. Use row pairs on it at positive integer distances $a_i$ with $\sum_i a_i=j/2$. Consecutive pairs from one true path work, as do fresh conditional draws from the preceding row starting at the period-$L$ marginal. In fact any coupling with the prescribed pair laws works. We also allow the mixed row and full Gaussian display marks and lengths of RP278, using its projected mixed kernels with the same nonzero singular labels. For a pair $x,y$ write
$$
 A_i=R^{a_i},\quad L_i=R^{L-a_i},\quad
 g(x)^2=R^L(x,x),\quad \ell_i=L_i(x,y)/(g(x)g(y)).
$$
Use the corresponding operators on the two spaces for mixed marks. A superscript raw restores $\rho$ to the power of the length on kernels and $\rho^{L/2}$ on $g$. Put
$$
 X=\log I_j+2\sum_i\log \ell_i^{\rm raw}
   =G_j+2\sum_i\log\ell_i .
$$
For every integer $j\le b\le L-\max_i a_i$,
$$
 \boxed{\begin{aligned}
  0&\le E X-G_j\le D_b,\\
  E(X-G_j)_+,\ E(G_j-X)_+&\le D_b
       :=\frac{j}{L-b}(G_b-G_L).
 \end{aligned}}                                                       \tag{1}
$$
The same bounds hold on replacing $X$ by its conditional expectation under this coupling given any record. They need not hold inside each stratum.

**Proof.** Each pair has density $A_iL_i/Z_L$, with marginal $g^2/Z_L$ relative to Haar or the display Gaussian. Hence
$E\ell_i^{-1}=\langle g,A_i g\rangle/Z_L\le1$, using the corresponding vectors at both ends. Jensen gives $E\log\ell_i\ge0$. Write $g_c$ for the diagonal square root at length $c$. The common singular expansion and Cauchy give
$$
 0<L_i(x,y)\le g_{L-a_i}(x)g_{L-a_i}(y),\qquad
 g_{L-a_i}\ge g_L.
$$
For nonintegral diagonal powers this uses the nonnegative spectrum by functional calculus only. No positive fractional-step path is assumed. Thus
$$
 E(\log\ell_i)_-\le E(\log\ell_i)_+
 \le \frac12\sum_{v=x,y}E\log\frac{g_{L-a_i}(v)^2}{g_L(v)^2}
 \le G_{L-a_i}-G_L\le\frac{a_i}{L-b}(G_b-G_L).                       \tag{2}
$$
The penultimate step integrates the ratio before taking the log. The last uses log convexity of the power sum. This charges the length even for an arbitrarily dependent list. Raw factors cancel since $\ell_i^{\rm raw}=\rho^{-a_i}\ell_i$. Sum, then apply conditional Jensen. In particular (2) gives the per-edge upper $O((a_i/j)s^{3-p}\log(1+\beta))$ at $s=2j$, $L=4j$, $b=j$ on [SH170i §4](heat170i.md), with $p>0.215$. That upper alone is far too large.

For rows repeat the same sampled pair at distance one $j/2$ times. With $P_L(y\mid x)$ the one-neighbor density on the true circle and $p_j$ the joint density of all $j$ rows,
$$
   X=\log I_j+j\log\frac{\sqrt{P_L(y\mid x)P_L(x\mid y)}}{T(x,y)}
     =\log\frac{[P_L(y\mid x)P_L(x\mid y)]^{j/2}}
                     {p_j(x,y,x,y,\ldots,x,y)}.                       \tag{3}
$$
Indeed $P_L(y\mid x)=T(x,y)(T^{L-1})(x,y)/(T^L)(x,x)$. Use the canonical continuous densities, including on the alternating diagonal, where the numerator of the Gibbs density is $T(x,y)^j$. This diagonal evaluation does not follow from sampling a null event. Conditioning on both neighbors would give a different formula.

## 2. A fixed quantile suffices

Set $L=4j$. Then
$$
             \boxed{\Pr\{X\le1/10\}\ \ge\ 23/50
                           \quad\Longrightarrow\quad Z_j<10/9.}       \tag{4}
$$
Put $g_*=\log(10/9)>.105$. If $G_j\ge4g_*$, (1) at $b=j$ bounds that probability by $G_j/[3(G_j-.1)]<4/9$. On $[g_*,4g_*]$ take $b=3j$ and use
$G_{3j}\le(Z_j-1)^3$ by cubing the sum of all excited weights. The convex function $(e^x-1)^3$ lies strictly below $(23/50)(x-.1)$ at both endpoints, hence throughout the interval. Apply (1) to the negative part. Conversely $G_j\le1/20$ gives failure probability at most $(e^{.05}-1)^3/.05<.003$ by the positive part.

This asks for a lower probability at fixed tolerance, with no upper on exceptional values. Moreover $E|X-G_j|\le 2(Z_j-1)^3$. In general $L=rj$ with integer $r\ge2$, $b=(r-1)j$ gives power $r-1$. Replacing the target $I_j$ by $I_L^{j/L}$ would see only $G_L/r$ in place of $G_j$, suppressing arbitrarily large multiplicities of fast directions. A static multiplicity $q$ alone would contribute $(\log q)/r$.

For the fresh path law $\mu_L$, at $0<t\le1$,
$$
  \exp[-t(G_j+D_b)/2]\le E_{\mu_L}\exp(-tX/2)\le Z_j^{-t/2}.          \tag{5}
$$
Jensen gives the lower. At $t=1$ the factors $\ell_i$ cancel against the fresh transition densities, leaving $Z_j^{-1/2}\langle g,R^{j/2}g\rangle/Z_L$ for row endpoints, and the analogous contraction for mixed endpoints. Use concavity for smaller powers. For example at $L=2j$, $b=j$, the mean at $t=1/2$ lies between $Z_j^{-1/2}$ and $Z_j^{-1/4}$, independent of the depth. The second moment is at most one. Both growing products of CR279 now have mean tending to one. The upper proof of (5) does not apply to the repeated pair in (3).

## 3. How much longer is needed

No vanishing fractional enlargement $L/j\to1$ suffices uniformly over the positive bit class of CR279 for $Z_j\to1\Rightarrow E_{\mu_L}e^{-tX/2}\to1$ at growing depth, $0<t<1$ fixed. Take $j$ divisible by four and $k=j/4$ arcs of length two. Choose $H\to\infty$ with $H\le 2\log j$ and $(L/j-1)H\to0$, for instance the minimum of $2\log j$ and $(L/j-1)^{-1/2}$ with infinity allowed. Use ratio $d=e^{-H/L}$ and stationary rare probability $u=d^L=e^{-H}$. The small parameter in [CR279 (2)](critic279.md) is now $\delta=1-d^2\sim2H/L$. Its matrix expansion only used $u\to0$ and $\delta\to0$. Here $k\delta\sim H/2$, and the target prefactor has log $-(t/2)\log(1+d^j)=O(u)$ since $d^j/u\to1$. Hence the same per-bit log moment is $-(c_t/2+o(1))uH$ and the mean of $X$ is $(1-\log 2+o(1))uH$. Taking $\lfloor1/(u\sqrt H)\rfloor$ independent bits again drives the moment to zero and the mean to infinity while $Z_j^{\rm prod}\to1$, with $\log Z_2^{\rm prod}=O(j^2)$. This is a failure for positive transfers, without a Wilson locality claim.

Independent copies of a whole system add $X$ and $G_j$ under the product experiment. The reused pair in (3) is one trial. For independent trials Chebyshev gives absolute accuracy $\epsilon$ with failure probability $\zeta$ using $\lceil1/(4\epsilon^2\zeta)\rceil$ indicator reads for (4) or $\lceil1/(\epsilon^2\zeta)\rceil$ fresh reads for (5) at $t=1/2$, each fresh read requiring all the transitions. These are sampling bounds conditional on exact laws and normalized evaluations. Error $\delta$ in each edge log repeated as in (3) can cost $j\delta$. Sampling from an approximate density or estimating the denominator by an unbiased random value has no such guarantee here.

## 4. Physical consequence and decision

At $j=M$, spatial side $2M$, sufficiently large fixed $M/m\to A_0$ on [UV235](outside235.md), take even $M$, with $8\mid M$ when using [CW277 (2)](crit277.md). On [OR263 (1)](orbit263.md), (4) implies $\|R_l^n v\|\le e^{-cn/M}\|v\|$ for every side $l\ge2M$ and the entire Perron complement, including every normalized survivor of an arbitrarily long wait. At each mesh take the stationary spatial limit with each cylinder's own normalization, then $n=\lfloor mT\rfloor$ in the mesh limit on a total translated Gram match including the constant. The conditional bound $e^{-cT/A_0}$ gives a simple vacuum on that match. At the [GA30](activation30.md#limits-and-discrimination) logarithmic period, (1) with $L=4j$ likewise permits a median upper of order physical side to power $\delta+o(1)$ in place of the log heat upper with $\delta<1$, since $\Pr(X\le G_j/4)\le4/9$ for $G_j>0$. That argument alone leaves a static space.

A second unit gives $Z_j\ge2$. A hidden bit of ratio $e^{-1/m^2}$ gives a factor tending to two at fixed aspect for any positive stationary mass. Both fail (4). For the even scalar comparison in [CR278 §3](critic278.md), remove the spatial zero mode and include the sign projection in the positive kernels. The six shells have total one-particle weight above $.475$, so degree two alone contributes more than $.475^2/2>1/9$ in the mesh limit. The massive scalar there passes (4) at sufficiently large fixed aspect by the converse above. Gaussian kernels and their two-sign averages are positive with finite diagonal powers and integrable log ratios at finite cutoff. The positive Wilson lower in CW277 excludes demanding a vanishing mean at fixed aspect.

**Decision.** Use (3)–(4) on an actual adjacent row pair before attempting longer histories. Retain the partition and the single-neighbor likelihood together to accuracy $O(1/j)$ per step. The two-sided bound removes the accumulated rare-state cost of CR279 even at microscopic resolution. The required Wilson probability lower, nontrivial total interacting match, unselected simplicity, positive physical edge and the problem for general compact simple groups remain open.
