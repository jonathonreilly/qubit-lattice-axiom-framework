# VR297. A rare-vacuum test on unselected pairs with one common bit

30 December 2026 UTC. Working argument on [AP233 §§1–2](pins233.md), including the unselected limit of [MT200](match200.md) and the **all-family** buffered completion of [SH229](shell229.md). [Finite tests](rare297.py). The scope matters. Totality here admits sequences of arbitrarily concentrated unit readings of fixed physical support. The countable experiments of [HM273](match273.md) need not be total in that space.

At inverse spacing $m$, $\beta_m\asymp\log m$, take the actual ordinary Wilson SU(2) law with face action $\beta_m(1-\operatorname{Tr}U_p/2)$, probability Haar, stationary time with both spatial half weights, time links integrated and the Perron divisor on each finite cube, then the unselected spatial limit at fixed cutoff. Use the same symmetry, reflection, cone and reconstruction hypotheses as AP233. For $K\ge4$ an integer take the local radius $r=\lceil Km\rceil$ four-cube. Let $f$ be **any** real gauge-invariant local reading of finite positive variance there, $f'$ its spatial translate by $8rl$ along one axis, $l\ge2$ an integer. Write $\Pi$ for conditional expectation on joint translation invariants of the full field and
$$
 c=\frac{\operatorname{Cov}(f,f')}{\operatorname{Var} f},\qquad
 d(f)=\frac{\operatorname{Var}(\Pi f)}{\operatorname{Var} f},\qquad
 s_m(K)=\sup_f d(f).
$$
By the off-invariant spatial pair estimate in the proof of AP233 (1) applied directly to $f-Ef$, $|c-d(f)|\le C/l^2$. The gap between supports is at least $4rl$ and the normalized raw variance is one, with no amplitude factor.

## 1. An oriented count with bounded score

Draw two independent **unselected** fields. Put
$$
 A=f_1-f_2,\quad B=f'_1-f'_2,\quad W=A^2+B^2,\qquad
           S=2AB/W
$$
with zero score on $W=0$. Use weight $W/EW$, where $EW=4\operatorname{Var} f$. Then $|S|\le1$ and $E_W S=c$. This identity uses $E AB=2\operatorname{Cov}(f,f')$. It changes the measurement law only. It does not choose a Gibbs component for reconstruction.

For $k\ge1$ draw $k$ fresh pairs with that weight. In each, use an independent success of probability $(1+S)/2$, then complement all the outcomes together or none by one common fair bit. With $a=(1+c)/2$ the count polynomial is exactly
$$
       P_k(z)=\tfrac12[(1-a+az)^k+(a+(1-a)z)^k].                   \tag{1}
$$
Its zeros, counting multiplicity, lie on the unit circle. At $c=0$ all are $-1$. Otherwise put $\zeta^k=-1$. The zeros are
$$
       z=\frac{\zeta(1+c)-(1-c)}{(1+c)-\zeta(1-c)} .
$$
Indeed the two linear factors have no common zero. Their ratio equals $\zeta$, and on $z=e^{i\theta}$ its argument $\phi$ satisfies $\tan(\phi/2)=c\tan(\theta/2)$. Thus the fraction $H_k$ in $|\theta|\le\pi/2$ equals $(2/\pi)\arctan|c|+O(1/k)$ uniformly, by counting the equally spaced angles. Hence
$$
 \left|\sup_f H_k-\tfrac2\pi\arctan s_m(K)\right|
                            \le C(l^{-2}+k^{-1}).                  \tag{2}
$$
There is a cheaper version. Already $P_2(-1)=c^2$, so $\big|\sup_f\sqrt{P_2(-1)}-s_m(K)\big|\le C/l^2$. The high moment, full grid of same-field translates and control of a finite pin prior are unnecessary for this unconditional-pair **identity**, unlike the finite pin comparison in [ZE296](zeros296.md). Optimizing over all $f$ remains a serious cost.

## 2. Limits, cost and false positives

Take the common free depth ultralimit of AP233 at each fixed $K$, with any $l_m\to\infty$, then let $K$ grow. AP233 (3)–(4) identifies the limit of $s_m(K)$ as zero for every $K$ if the vacuum is simple and at least $1-O(K^{-2})$ if there is an extra invariant. Indeed the compression $Q$ there has centered norm $s_m(K)$. A near-maximizing sequence with positive limiting projection is itself admitted in this completion. Conversely translating and averaging one generator of positive invariant weight inside the large box preserves that weight while the nonstatic residual costs $O(K^{-2})$. The squared two-sample statistic therefore separates these cases, and for any $k_m\to\infty$ the limiting supremal arc fractions tend respectively to zero and $1/2$. The supremum **precedes** the depth limit. No exchange of the infinite-volume and depth limits is made.

For a local frozen bit with prior $p_m\downarrow0$, $c=1$ even though its unnormalized variance tends to zero. Independent spatial bits at the two positions give $c=0$. If one complements independently per trial, the polynomial has only the zero $-1$ in both cases. With $|f|\le H$ a draw from the weighted measure by accepting with probability $W/(8H^2)$ costs $2H^2/\operatorname{Var}f$ independent pairs on average. For an indicator use $W/2$ and pay $1/(2p(1-p))$. Truncations suffice for the supremum at each fixed cutoff by second norm continuity. There is no uniform cost for general rare directions. Reusing a pair instead of drawing fresh pairs changes $P_2(-1)$ into a second moment of the score.

Compare Larry Goldstein and Gesine Reinert, [Lemma 2.1(6), pp. 4–5](https://arxiv.org/pdf/math/0510619#page=4), tilting two independent copies of a centered variable with finite positive variance by their squared difference before uniform interpolation. Here the weight is the equal mixture of two such tilts at different locations, without interpolation. The common-label issue is as in [the separate source tests](sources297.md). No arithmetic or probability theorem from those readings is required for (1).

**Decision.** Retire high degree for this actual-law test. Seek a strict deficit below one for the two-trial supremum uniform at large $K$ after the spatial and depth limits. Challenge the deficit on rare events, even where fixed bounded experiments agree. A simple massless law still passes the vacuum test, so physical loss is a separate task. No such Wilson deficit, interacting total match, vacuum uniqueness, physical edge, independent review or formal verification has been obtained.
