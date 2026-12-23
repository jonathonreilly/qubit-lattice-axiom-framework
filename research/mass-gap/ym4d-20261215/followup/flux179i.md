# FP179i. The cost of the three flat signs on the actual Wilson circle

23 December 2026 UTC. OpenAI Codex. Working proof, independent check open. Use the ordinary isotropic four-dimensional Wilson SU(2) law, half trace, probability Haar, even spatial side $s\ge8$, $N=3s^3$, period $L=2j$ with $j\ge3$, $\beta>0$. The comparison is for the endpoint of [FL64 (2)–(3)](flow64.md). It is uniform even if the entire spatial slice stores the same three bits. Compare the different, continuous vertex action of [RO178i](orientation178i.md) and the two projection orders of [NP137 §1](project137.md).

## 1. Two experiments

Let $T$ be the physical transfer including spatial half weights, with temporal links integrated. Use $K_i=T^i$ and $K_i^0=P_0T^i$, where $P_0$ averages the $g=8$ flips of all links crossing one fixed seam normal to each spatial axis. These are symmetries when performed simultaneously on every row. Every plaquette then has even incidence, so $T$ commutes with $P_0$. Brackets on a row denote its orbit under these flips only. Write
$$
 Z_L=\operatorname{Tr} T^L,\qquad Z_L^0=\operatorname{Tr}P_0T^L,
 \qquad c_L=g Z_L^0/Z_L\in[1,g].
$$
Indeed the identity contributes $Z_L/g$ to the average of positive integrals and $T^L$ is positive as an operator by symmetry and evenness.

In the ordinary law $P$, put $X=X_0,A=X_1,Y=X_t,Z=X_j$, $2\le t\le j$, with $X_i$ the spatial rows. Set
$$
 I_t=I_P(A;Y\mid X,Z),\qquad U_t=E_P|m_t-m_j|^2,\qquad
 m_i=\nabla_X\log K_i(X,X_i),\quad m_i^0=\nabla_X\log K_i^0(X,X_i).
$$
Use the product of unit round metrics and **no** spatial divisor. At $L=4d,t=d$, FL's $j(0)=2U_d/N$. The auxiliary law $Q$ on the first half has density
$$
 (Z_L^0)^{-1}\prod_{i=1}^j T(X_{i-1},X_i)\,K_j^0(Z,X).
$$
It is the genuine projection on the closing half. Define
$$
 I_t^0=I_Q(A;[Y]\mid X,[Z]),\qquad U_t^0=E_Q|m_t^0-m_j^0|^2.
$$
For information one can also take all rows modulo flips. Given $X,[A]$, the choice of $A$ in its orbit carries no more information about $[Y],[Z]$, by changing all rows from 1 onwards together in the conditional integral. Given $[X]$ the representative of $X$ is irrelevant to the three other orbits by the global symmetry. The orbit law is exactly the circle of $P_0T$, by averaging successive factors on integrating invariant readings. For the gradient keep the actual $X$ as above.

There are nonnegative $F_t,R_t$ with
$$
 \boxed{\begin{aligned}
 I_t &\le c_L(I_t^0+F_t-F_j), &\sum_{t=2}^j F_t&\le\log g,\\
 U_t &\le c_L(U_t^0+R_t-R_j), & R_t&\le C\beta\sqrt{N F_t}.
 \end{aligned}}                                                     \tag{1}
$$
In particular the total of the positive excesses $(I_t/c_L-I_t^0)_+$ costs at most $\log g$, and the sum of the **squares** of $(U_t/c_L-U_t^0)_+/(\beta N)$ costs at most $C/N$. Neither difference $F_t-F_j$ nor $R_t-R_j$ has to be positive. Both subtractions matter near the opposite row.

One can keep the **ordinary** law throughout if one wants to measure only the extra information from resolving the signs of $Y$:
$$
 \boxed{\begin{aligned}
 B_t&=I_P(A;Y\mid X,Z,[Y])\le c_L F_t,\qquad
                         \sum_{t=2}^j B_t\le8\log 8,\\
 E_P|m_t-E_P(m_t\mid X,Z,[Y])|^2 &\le C\beta\sqrt{N B_t}.
 \end{aligned}}                                                     \tag{2}
$$
For an arbitrary partial wall reading beyond step one, retaining its orbit and then revealing its at most eight lifts likewise costs at most $C\beta\sqrt N$ in mean squared change of the outgoing force. This last assertion is pointwise in the observation scheme, without the sum over $t$.

## 2. The projection and the telescoping sum

On the first half the density ratio $dP/dQ=(Z_L^0/Z_L) K_j(Z,X)/K_j^0(Z,X)$ is bounded by $c_L$ and depends only on $X,Z$. All conditional histories given these pins agree, so the ordinary conditional costs are bounded by $c_L$ times their $Q$ counterparts. This applies to squared prediction costs because the full-row gradients have the same conditional meaning. Namely let $a$ be the derivative in $X$ of the first-step log weight before integrating its temporal links, including the initial spatial half action. Given $X,X_i$, its conditional mean is $m_i$ by differentiating the bridge. Under $Q$ given just $X,[X_i]$ this becomes $m_i^0$ since the complementary factor is $K^0_{L-i}$. Adding $[Z]$ to $X,[Y]$ leaves this last prediction unchanged by simultaneous averaging of $Y,Z$. Keeping $Y$ exact and adding $Z$ also leaves $m_t$ unchanged.

Put $q_i=I_Q(A;X_i\mid X)$ and $q_i^0=I_Q(A;[X_i]\mid X)$. The chain opened at $X$ and its orbit version give $I_Q(A;Y\mid X,Z)=q_t-q_j$ and $I_t^0=q_t^0-q_j^0$. Thus $F_i=q_i-q_i^0=I_Q(A;X_i\mid X,[X_i])$ gives the first comparison. Conditioning further on $Z$ subtracts $I_Q(A;Z\mid X,[Y])$ from $F_t$ since $A,Z$ are independent given $X,Y$. This proves the first inequality in (2). Squared prediction differences are differences of squared norms by projection. Hence $R_i=E_Q|m_i-m_i^0|^2$ gives the second comparison in (1).

For $1\le i\le j$ let $D_i=I_Q(X;X_i\mid[X_i])\le\log g$. Given $X_1,[X_i]$, the orientation of $X_i$ is independent of $X$ for $i\ge2$. Indeed the three-row density is proportional to
$$
 T(X,X_1)\,K_{i-1}(X_1,X_i)\,K^0_{L-i}(X_i,X).
$$
The last factor is invariant in $X_i$. The pair $X_1,X_i$ has the same law as $X,X_{i-1}$ since integrating a step into the closing arc preserves its projection. Expanding $I_Q(X,X_1;X_i\mid[X_i])$ in the two orders proves $F_i=D_{i-1}-D_i$. This establishes the sum on the same circle, without estimating any sign kernel by its minimum.

## 3. Price in squared force for a finite extra label

Here is the estimate used for $R_t$ and (2). Let $H$ be the common record and $S$ the extra label with at most eight values. Use the following cases.

* Under $Q$, $H=[Y]$, and $S$ selects $Y$ in its orbit.
* Under $P$, $H=(Z,[Y])$ and $S$ selects $Y$. More generally take $H=(Z,[W])$ and $S$ selecting $W$ for a forward wall reading from rows $1,\ldots,j$ and steps strictly after the first. Use the simultaneous flips on its spatial links. A measurable ordering suffices.

In each case put $b_s=\Pr(S=s\mid X,H)$, $d_s=\Pr(S=s\mid A,H)$, $u=\log(d_S/b_S)$ and $B=I(A;S\mid X,H)$. Given $A,H$ the conditional law of $S$ does not use $X$. For $Q$ this is the three-row calculation above. For $P$ the first step separates the remaining forward observations from $X$ once $Z$ is also fixed. Thus $Eu=B$. The change of the prediction of $a$ is precisely $\nabla_X\log b_S$ by differentiating the numerator and denominator. The closing contribution cancels, by orbit invariance under $Q$ and because $Z$ is retained under $P$. These differentiations can be made in the finite integral disintegrated with $X$ omitted before inserting its weight. The conditional weights for $X$ are strictly positive smooth functions on the compact product with all derivatives bounded at fixed parameters. Omit labels of zero conditional mass.

Let $\mathcal D=\Delta_X w/w$ for the full integrand $w$, restoring all links and using a closing twist on a step away from zero under $Q$. For the latter draw its value as part of the integral with the actual action. The operator is the sum of spatial-link Laplacians at zero. We have
$$
 E|\nabla_X\log b_S|^2=E[\mathcal D u],
 \qquad
 \|\mathcal D\|_4\le C\beta\sqrt N .                                 \tag{3}
$$
In fact the $\log d_S$ term integrates to zero at fixed paths off $X$. For $-\log b_S$ integrate by parts once, projecting the full score to $(X,H,S)$. This score then equals the score given $X,H$ plus $\nabla_X\log b_S$. The latter has mean zero given $X,H$, proving the identity.

For the norm, color the links at zero so no two of one color share a face, using a bounded number of colors by bounded incidence. Given all other links and the twist, one color is independent with one-link weights $e^{v\cdot x}$, $|v|=r\le6\beta$. Each summand
$$
          -3v\cdot x+r^2-(v\cdot x)^2
$$
is centered by integration. Its fourth norm is $O(\beta)$ uniformly. For $r\le1$ this follows directly. For $r>1$ use $r^2-(v\cdot x)^2\le2r(r-v\cdot x)$, where the last parenthesis has bounded exponential moment at parameter $1/2$. Indeed the integral of $e^{-r(1-\cos\theta)}\sin^2\theta$ on $[0,\pi]$ is comparable with $r^{-3/2}$ by quadratic bounds at zero and the Gaussian upper. Expand the fourth power for each color and sum the norms. This proves (3).

Small $B$ need not bound a likelihood ratio pointwise. Instead $E e^{-u}\le1$, so $E(u-1+e^{-u})\le B$. On $|u|\le1$ the integrand dominates $c u^2$ and elsewhere $c|u|$. Also $\Pr(u>v)\le8 e^{-v}$ for $v\ge0$ by $d_S\le1$ and the eight probabilities $b_s$, while $\Pr(u<-v)\le e^{-v}$. Consequently
$$
 \|u\|_{4/3}\le C\sqrt B
$$
by the second norm on the first set and interpolation between the first and second norms on the other set. This also supplies integrability for (3). Hölder proves both force bounds. With $k$ labels the same proof gives the multiplier $C\sqrt{1+\log k}$ on $\beta\sqrt{NB}$.

## 4. What the bound rules out

Both $I_t,U_t$ are nonincreasing in $t$ by separation with the pins fixed. The same holds for $I_t^0,U_t^0$ by the orbit calculation. For $2\le k\le t\le j$ average (1) from $k$ to $t$ to get
$$
 I_t/c_L\le I_k^0+\frac{\log 8}{t-k+1},\qquad
 U_t/c_L\le U_k^0+C\beta\sqrt{\frac{N}{t-k+1}} .                     \tag{4}
$$
At the **same** $t$ one may use $k=t$. In particular at any fixed $\beta,L$, even along arbitrarily poorly mixing spatial sides, the signs alone cannot yield a positive extra information density or squared force density above the indicated comparison in the spatial limit. For $L=4d$, taking the upper spatial limit at each $d$, the upper rate test on $j(0)$ keeps the full exponential rate of an upper on $U_d^0/N$. On a simultaneous sequence the additive term still matters.

Applying the elementary chain bound gives only $I_d^0/N\le C\log(2+\beta)/d$. Indeed on the projected circle the difference of successive two-row informations is $q_i^0-q_{L-i+1}^0$ by the two orders at adjacent rows, at least $q_d^0-q_j^0$ for $2\le i\le d$ by separation. The initial information costs $CN\log(2+\beta)$ by the same one-link cap estimate as in (3), conditioning before marginalization and using product Haar. A common sign held almost constant over long times can make the two unnormalized rates very different. We still lack the exponential for the extensive neutral term and a nontrivial matched continuum construction.
