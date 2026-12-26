# Exterior fluctuations after the period signs and all moment cancellations

26 December 2026 UTC. Working mathematics on the supplied four-dimensional isotropic Wilson SU(2) model with probability Haar, plaquette cost $x(1-\operatorname{Tr}U_p/2)$, both spatial halves and temporal links integrated. No empirical input or framework premise. Use the [exact face cover](jets204b.md) and [TS204b §1](telescope204b.md). The physical endpoint uses the full transfer divided by its own Perron value. This note concerns sampling the **summed** integrand. Its mean remains unknown.

## 1. An extensive fluctuation, pointwise in the coupling

On the even torus of sides $s,s,s,t\ge 6$, put $V=s^3$, $M=Vt$. A selected link $e$ is the only selected link on each of its six faces. Its six unit staples have sum of length $a_e$ and are functions of the unselected links $Y$. Set $l=\log\phi$, $\phi(w)=\int_{S^3} e^{w u_0}du$, $\ell(x)=\sum_e l(xa_e)$. Under the actual exterior marginal $d\nu_x\propto e^{\ell(x)}dY$ write
$$
 X=\ell'(x),\qquad D=\ell(y)-\ell(x).
$$
For all $y>x\ge x_0$ with $x_0$ absolute,
$$
         \operatorname{Var}X\ge cM/x^2,\qquad
         \operatorname{Var}D\ge cM(y-x)^2/x^2 .                       \tag{1}
$$
In fact both lower bounds come from conditional variances given all raw links except a fixed separated list of unselected links. This needs neither the pressure asymptotics nor the score input of [VP204b](variance204b.md).

**Proof.** Each unselected link $j$ occurs in six different stars, once in each, since two distinct links share at most one face. Choose $\ge c M$ such $j$ with disjoint lists of stars by bounded incidence. Given all other links **including the selected links**, the chosen links are independent, because no two share a face. Each statistic in (1) is a constant plus a sum of one-link functions in this conditioning. In particular, this reasoning studies random variables with the correct exterior law by using its raw Wilson completion.

For one chosen $j$, write its raw link as $U$ and its conditional density as proportional to $e^{x H\cdot U}$ on $S^3$. Each of the six neighboring stars has
$$
                a_e(U)=|A_e+O_e U|
$$
with $O_e$ orthogonal, from multiplication and possibly inversion of a quaternion, and $A_e$ a sum of five unit vectors. With probability at least $1/2$ over the conditioning variables, $|H|\ge 5$ and each $A_e$ is within a small fixed $\epsilon$ of $5O_e u_*$, where $u_*=H/|H|$.

To see this, first require that all 36 plaquette deficits of the six stars are at most $\epsilon_0$. Each unit vector of a star is then within $\sqrt{2\epsilon_0}$ of its actual selected link, in the coordinates that express the half trace as a dot product. Likewise the six vectors summing to $H$ are close to $U$. Thus $u_*$ is close to $U$ and the claimed condition holds for sufficiently small $\epsilon_0$. This condition depends only on the frozen links. The 36-face event has probability tending to one uniformly in size. For example, restricting *every* raw link to a ball of radius $1/\sqrt x$ at the identity gives a partition function with the action constants included at least $e^{-CM\log(2x)}$ for $x\ge1$, by Haar ball volume and the triangle inequality. Nonnegative relative entropy gives expected total deficit at most $CM\log(2x)/x$. Even with unequal periods, each face orientation is a translation orbit of size $M$. Markov's inequality and a union bound suffice.

In geodesic normal coordinates $v$ about $u_*$, the ideal length is $\sqrt{26+10\cos |v|}$, with Hessian $-5I/6$ at zero. On the above condition each length therefore has Hessian bounded above by $-cI$ on a fixed ball and is at least four there, by uniform smoothness and sufficiently small $\epsilon$. Also $a\mapsto a l'(ra)$ converges in $C^2([4,6])$ to $a\mapsto a$ as $r\to\infty$. Indeed for $w\ge1$ the tilted variable $w(1-u_0)$ has uniformly bounded first three moments by its density proportional to $e^{-z}\sqrt{z(2-z/w)}$ on $(0,2w)$. Thus $1-l'(w)=O(w^{-1})$, $l''(w)=O(w^{-2})$ and $l'''(w)=O(w^{-3})$ by the cumulant formulas. The one-link parts of $X$ and $D/(y-x)$ consequently have Hessian $\le -cI$ on that ball, the latter by averaging over $r\in[x,y]$.

In $w=\sqrt x\,v$ coordinates the conditional density dominates a fixed multiple of Lebesgue measure on $|w|\le 2$ for large $x$. This follows from the sphere volume element and $1-\cos\theta\asymp\theta^2$ on $[0,\pi]$, using $5\le|H|\le6$. For either function $f$ in these coordinates and $|w|\le1/2$,
$$
    2f(w)-f(w+d)-f(w-d)\ge c/x
$$
for a fixed unit vector $d$. Subtract any constant from all three values, square and integrate. Cauchy and the density bound give conditional variance at least $c'/x^2$. Sum over the chosen links and average the good conditions separately. This proves (1).

## 2. The price of independent copies for the full coefficient

For $x,y$ as in (1), fix $t=B,2B$ and let $\nu$ denote the corresponding exterior law. Let $Q\ge1$, $p=Q+1$. For a probability law $P$ on this exterior let
$$
   T(P)=[z^Q]\frac{E_P X e^{zD}}{E_P e^{zD}}.
$$
Consider any square-integrable statistic $S$ of $n$ independent samples, allowing independent auxiliary randomness. Require the same rule to have mean $T(P)$ under $P^{\otimes n}$ for all $P=(1+u f)\nu$, for every bounded centered real $f$ and sufficiently small real $u$. This holds for the independent moment products of TS204b and any unbiased symmetrization of them. It also suffices to allow just mask-preserving translation and gauge invariant $f$. Then $n\ge p$ and on the **unperturbed Wilson law**
$$
   \operatorname{Var} S\ \ge   \frac{(\operatorname{Var} X)(\operatorname{Var} D)^Q[1+(p-1)\rho^2]}
             {p\binom np}.                                      \tag{2}
$$
Here $\rho=\operatorname{Corr}(X,D)$. For a statistic of $n_1,n_2$ independent draws at the two periods with mean $(2T(P_1)-T(P_2))/V$ on independent perturbations, add the two right sides with weights $4/V^2,1/V^2$ respectively.

**Proof.** Write $X_c,D_c$ for the centered variables and $H$ for the symmetrization of $X_c\otimes D_c^{\otimes Q}$, the average over the $p$ choices of the distinguished slot. In the reciprocal expansion the only term of degree $p$ in $u$ is from $(-1)^Q(E_P X)(E_P D)^Q$. Its coefficient is $(-1)^Q\langle H,f^{\otimes p}\rangle$. From the sample law the same coefficient is the inner product of $S$ with $\sum_{|I|=p}f^{\otimes p}(Y_I)$. Take all real linear combinations of $X_c,D_c$ for $f$. Equating the coefficients of the two scalars to degrees one and $Q$ gives
$$
 E[S W_p]=(-1)^Q\|H\|^2,\qquad W_p=\sum_{|I|=p} H(Y_I).
$$
Here $\|H\|^2=(\operatorname{Var}X)(\operatorname{Var}D)^Q(1+(p-1)\rho^2)/p$ by distinguishing equal and different slots in the two factors. This forces $n\ge p$. The summands are mutually orthogonal by centering in every slot and independence, giving (2) by Cauchy. For the two-period version use both orthogonal normalized sums. No variance upper on the remaining projections is assumed.

Take $s=mL$, $B\sim C_*m\log L$ even, $Q=\lfloor\alpha B/m\rfloor$, $\alpha,C_*>0$, $x\in[\beta/2,3\beta/4]$, $y\in[7\beta/8,\beta]$ at each sufficiently large fixed cutoff $m$ with $\beta\asymp\log m$. For either period alone the contribution to the variance of the signed statistic is at least
$$
          \frac1{V^2 x^2}\left(\frac{c p VB}{n}\right)^p           \tag{3}
$$
by (1), $y-x\ge x/6$ and $\binom np\le(en/p)^p$. For $n\le V^{1-\epsilon}$ at either period, fixed $\epsilon>0$, this grows at least as $\exp(c_{m,\epsilon,\alpha,C_*} B^2)$. Even bounded variance forces $n\gtrsim_{m,\alpha,C_*} p VB$ at each period. The order of limits here is space first. These assertions apply to a randomly selected point of this interval with the same conditional unbiasedness and uniform draw caps via total variance.

**Scope and decision.** This removes the possibility that summing all moment compositions and both periods before sampling automatically controls the independent-copy second moment. Even independent bounded two-state inputs with extensive variances satisfy (2). There is no inference about a spectral gap from that cost. Biased or Wilson-specific estimators, coupling different samples or different periods, analytic integrations and estimates on the signed *mean* are outside (2). The bound gives no fixed-confidence lower without additional tail information. Work on cancellations analytically before sampling. In particular test finite signed changes of the physical time coupling without the joint perturbation hypothesis. The signed interior estimate [204b (1)](sources204b.md) itself remains open.

For comparison, see [U-statistics, Theorem 9.4](https://ani.stat.fsu.edu/~debdeep/ustat.pdf#page=3), the conditioning and Jensen argument for symmetrizing an unbiased statistic. The polynomial coefficient proof above requires only local perturbations and already allows nonsymmetric rules. [Finite diagnostics](sample205b.py) check the projection against exact tabulation, including a deliberately reused draw. No independent review or formal verification.
